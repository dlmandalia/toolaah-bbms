use super::*;
use reqwest::blocking::Client;
use reqwest::header::{COOKIE, SET_COOKIE};
use std::process::{Child, Stdio};
use std::time::Instant;

const ORCA: &str = "d286d79e-05e3-4ab7-9c42-44a162008782";
const BOT: &str = "cmxk27vaa0vxojeo3milhll59";
// The local web service proxies both auth and thread RPCs.
const API: &str = "http://127.0.0.1:5173";
pub fn output(mut cmd: Command, input: Option<&str>, timeout: u64) -> R<String> {
    let mut child = cmd
        .stdin(Stdio::piped())
        .stdout(Stdio::piped())
        .stderr(Stdio::piped())
        .spawn()?;
    let stdin = child.stdin.take().unwrap();
    let data = input.unwrap_or("").as_bytes().to_owned();
    let writer = thread::spawn(move || {
        let mut stdin = stdin;
        stdin.write_all(&data)
    });
    fn drain(mut pipe: impl Read + Send + 'static) -> thread::JoinHandle<std::io::Result<Vec<u8>>> {
        thread::spawn(move || {
            let mut buf = Vec::new();
            pipe.by_ref().take(16 << 20).read_to_end(&mut buf)?;
            Ok(buf)
        })
    }
    let out = drain(child.stdout.take().unwrap());
    let err = drain(child.stderr.take().unwrap());
    fn wait(child: &mut Child, timeout: u64) -> R<std::process::ExitStatus> {
        let start = Instant::now();
        loop {
            if let Some(s) = child.try_wait()? {
                return Ok(s);
            }
            if start.elapsed() > Duration::from_secs(timeout) {
                let _ = child.kill();
                let _ = child.wait();
                return Err("native command timed out".into());
            }
            pause(50);
        }
    }
    let status = wait(&mut child, timeout)?;
    let stdout = String::from_utf8_lossy(&out.join().map_err(|_| "stdout reader stopped")??)
        .trim()
        .to_owned();
    let stderr =
        String::from_utf8_lossy(&err.join().map_err(|_| "stderr reader stopped")??).to_lowercase();
    if !status.success() {
        if [
            "rate limit",
            "rate_limit",
            "per hour",
            "requests/hour",
            "requests in the last hour",
            "too many requests",
        ]
        .iter()
        .any(|s| stderr.contains(s) || stdout.to_lowercase().contains(s))
        {
            return Err("native hourly request limit".into());
        }
        return Err(format!("native command exited {status}").into());
    }
    writer.join().map_err(|_| "stdin writer stopped")??;
    Ok(stdout)
}
fn programs() -> R<PathBuf> {
    Ok(PathBuf::from(env::var_os("LOCALAPPDATA").ok_or("LOCALAPPDATA missing")?).join("Programs"))
}
fn orca(args: &[&str]) -> R<V> {
    let mut c = Command::new(programs()?.join("orca/resources/bin/orca.exe"));
    c.args(args);
    Ok(serde_json::from_str(&output(c, None, 48)?)?)
}
fn openbot(args: &[&str], data: Option<&str>) -> R<V> {
    let mut c = Command::new("node");
    c.arg(programs()?.join("OpenBot/resources/cli/openbot-cli.mjs"))
        .args(args);
    Ok(serde_json::from_str(&output(c, data, 48)?)?)
}

#[cfg(windows)]
fn decrypt(hex: &str) -> R<String> {
    use std::ffi::c_void;
    #[repr(C)]
    struct Blob {
        size: u32,
        data: *mut u8,
    }
    #[link(name = "crypt32")]
    unsafe extern "system" {
        fn CryptUnprotectData(
            input: *const Blob,
            descr: *mut *mut u16,
            entropy: *const Blob,
            res: *mut c_void,
            prompt: *mut c_void,
            flags: u32,
            out: *mut Blob,
        ) -> i32;
    }
    #[link(name = "kernel32")]
    unsafe extern "system" {
        fn LocalFree(mem: *mut c_void) -> *mut c_void;
    }
    let mut bytes = hex
        .trim()
        .as_bytes()
        .chunks(2)
        .map(|x| Ok(u8::from_str_radix(std::str::from_utf8(x)?, 16)?))
        .collect::<R<Vec<_>>>()?;
    let input = Blob {
        size: bytes.len().try_into()?,
        data: bytes.as_mut_ptr(),
    };
    let mut out = Blob {
        size: 0,
        data: std::ptr::null_mut(),
    };
    let null = std::ptr::null_mut;
    // DPAPI owns the returned allocation until LocalFree.
    if unsafe {
        CryptUnprotectData(
            &input,
            null(),
            std::ptr::null(),
            std::ptr::null_mut(),
            std::ptr::null_mut(),
            1,
            &mut out,
        )
    } == 0
    {
        return Err("Rakazo login unavailable for this Windows account".into());
    }
    let b = unsafe { std::slice::from_raw_parts_mut(out.data, out.size as usize) };
    let mut words = b
        .chunks_exact(2)
        .map(|s| u16::from_le_bytes([s[0], s[1]]))
        .collect::<Vec<_>>();
    b.fill(0);
    unsafe { LocalFree(out.data.cast()) };
    let result = String::from_utf16(&words);
    words.fill(0);
    Ok(result?)
}
#[cfg(not(windows))]
fn decrypt(_: &str) -> R<String> {
    Err("Rakazo DPAPI login requires Windows".into())
}

#[derive(Clone)]
struct Session {
    client: Client,
    cookie: String,
}
static RAKAZO_SESSION: std::sync::Mutex<Option<Session>> = std::sync::Mutex::new(None);
#[derive(Debug)]
pub struct Throttled(pub u64);
impl std::fmt::Display for Throttled {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "Rakazo rate limit; retry after {} seconds", self.0)
    }
}
impl std::error::Error for Throttled {}
fn retry_window(headers: &reqwest::header::HeaderMap) -> u64 {
    ["retry-after", "x-retry-after"]
        .iter()
        .filter_map(|h| {
            let s = headers.get(*h)?.to_str().ok()?;
            s.parse::<u64>().ok().or_else(|| {
                chrono::DateTime::parse_from_rfc2822(s)
                    .ok()
                    .map(|t| (t.timestamp() - epoch().as_secs() as i64).max(1) as u64)
            })
        })
        .max()
        .unwrap_or(60)
        .saturating_add(1)
}
#[cfg(test)]
mod retry_tests {
    use super::*;
    #[test]
    fn respects_rakazo_credential_window() {
        let mut h = reqwest::header::HeaderMap::new();
        h.insert("x-retry-after", "412".parse().unwrap());
        assert_eq!(retry_window(&h), 413);
        h.insert("retry-after", "30".parse().unwrap());
        assert_eq!(retry_window(&h), 413);
    }
}
fn checked(resp: reqwest::blocking::Response) -> R<reqwest::blocking::Response> {
    if resp.status().as_u16() == 429 {
        let wait = retry_window(resp.headers());
        return Err(Throttled(wait.max(1)).into());
    }
    Ok(resp.error_for_status()?)
}
impl Session {
    fn login() -> R<Self> {
        let mut cache = RAKAZO_SESSION
            .lock()
            .map_err(|_| "session cache unavailable")?;
        if let Some(s) = cache.clone() {
            return Ok(s);
        }
        let session = Self::fresh()?;
        *cache = Some(session.clone());
        Ok(session)
    }
    fn fresh() -> R<Self> {
        let f = PathBuf::from(env::var_os("LOCALAPPDATA").ok_or("LOCALAPPDATA missing")?)
            .join("BullionOpenBot/rakazo-local-login.xml");
        let bytes = fs::read(f)?;
        let doc = if bytes.starts_with(&[255, 254]) {
            String::from_utf16(
                &bytes[2..]
                    .chunks_exact(2)
                    .map(|c| u16::from_le_bytes([c[0], c[1]]))
                    .collect::<Vec<_>>(),
            )?
        } else {
            String::from_utf8(bytes)?
        };
        let doc = roxmltree::Document::parse(doc.trim_start_matches('\u{feff}'))?;
        let field = |name| {
            doc.descendants()
                .find(|n| n.attribute("N") == Some(name))
                .and_then(|n| n.text())
                .ok_or("missing login field")
        };
        let body = json!({"email":field("UserName")?,"password":decrypt(field("Password")?)?});
        let client = Client::builder()
            .no_proxy()
            .redirect(reqwest::redirect::Policy::none())
            .timeout(Duration::from_secs(20))
            .build()?;
        let resp = checked(
            client
                .post(format!("{API}/api/auth/sign-in/email"))
                .header("Origin", "http://127.0.0.1:5173")
                .json(&body)
                .send()?,
        )?;
        let cookie = resp
            .headers()
            .get_all(SET_COOKIE)
            .iter()
            .filter_map(|v| v.to_str().ok()?.split(';').next())
            .collect::<Vec<_>>()
            .join("; ");
        check(!cookie.is_empty(), "Rakazo login returned no session")?;
        Ok(Self { client, cookie })
    }
    fn rpc(&self, op: &str, body: V) -> R<V> {
        let response = self
            .client
            .post(format!("{API}/rpc/threads/{op}"))
            .header("Origin", "http://127.0.0.1:5173")
            .header(COOKIE, &self.cookie)
            .json(&json!({"json":body}))
            .send()?;
        if response.status().as_u16() == 401 {
            let mut cache = RAKAZO_SESSION
                .lock()
                .map_err(|_| "session cache unavailable")?;
            if cache.as_ref().is_some_and(|s| s.cookie == self.cookie) {
                *cache = None;
            }
        }
        Ok(checked(response)?.json()?)
    }
}
pub fn rotate(name: &str) -> R<String> {
    match name {
        "Orca" => {
            let response = orca(&[
                "agent",
                "launch",
                "--agent",
                "codex",
                "--worktree",
                "folder:5c868802-2f9e-4125-9960-692cdb8bf55d",
                "--surface",
                "chat",
                "--json",
            ])?;
            Ok(nonempty(&response["result"]["outcome"]["sessionId"])?.to_owned())
        }
        "OpenBot" => {
            let response = openbot(&["agent", "new-chat", "Sugriva", "--json"], None)?;
            check(
                response["cleared"] == true,
                "OpenBot did not release the old chat",
            )?;
            Ok(String::new())
        }
        _ => Err("This platform has no verified non-destructive rotation".into()),
    }
}

pub fn submit(name: &str, prompt: &str, tag: &str) -> R<String> {
    submit_in(name, prompt, tag, "")
}

pub fn submit_in(name: &str, prompt: &str, tag: &str, session: &str) -> R<String> {
    submit_to(name, prompt, tag, session, "Sugriva", BOT)
}

pub fn submit_to(
    name: &str,
    prompt: &str,
    tag: &str,
    session: &str,
    openbot_agent: &str,
    rakazo_bot: &str,
) -> R<String> {
    let v = match name {
        "Orca" => orca(&[
            "agent",
            "send",
            if session.is_empty() { ORCA } else { session },
            prompt,
            "--json",
        ])?["result"]["receipt"]["requestId"]
            .clone(),
        "OpenBot" => openbot(
            &["run", openbot_agent, "-", "--id", tag, "--json"],
            Some(prompt),
        )?["deliveryId"]
            .clone(),
        "Rakazo" => Session::login()?.rpc(
            "send",
            json!({"botId":rakazo_bot,"clientNonce":tag,"text":prompt}),
        )?["json"]["runId"]
            .clone(),
        _ => return Err("unknown platform".into()),
    };
    let receipt = nonempty(&v)?;
    if name == "Orca" && !session.is_empty() {
        return Ok(format!("{session}/{receipt}"));
    }
    Ok(receipt.to_owned())
}
#[derive(Debug)]
pub struct FailedRun;
impl std::fmt::Display for FailedRun {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str("platform reported a failed run")
    }
}
impl std::error::Error for FailedRun {}
fn rakazo_failure(receipt: &str) -> R<Option<bool>> {
    if !receipt.bytes().all(|b| b.is_ascii_alphanumeric()) {
        return Err("invalid Rakazo receipt".into());
    }
    let mut cmd = Command::new("wsl");
    cmd.args([
        "-d",
        "Ubuntu",
        "--exec",
        "docker",
        "exec",
        "-i",
        "rakazo-postgres-1",
        "sh",
        "-c",
        r#"exec psql -XAt -U "$POSTGRES_USER" -d "$POSTGRES_DB""#,
    ]);
    let status = output(
        cmd,
        Some(&format!(
            "SELECT CASE WHEN status='failed' AND lower(coalesce(error::text,'')) LIKE '%overloaded%' THEN 'overloaded' ELSE status::text END FROM runs WHERE id='{receipt}';"
        )),
        8,
    )?;
    Ok(match status.as_str() {
        "overloaded" => Some(true),
        "failed" | "cancelled" => Some(false),
        _ => None,
    })
}
#[derive(Debug)]
pub struct Overloaded;
impl std::fmt::Display for Overloaded {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str("Rakazo model provider overloaded")
    }
}
impl std::error::Error for Overloaded {}
fn check_run(receipt: &str) -> R<()> {
    match rakazo_failure(receipt).ok().flatten() {
        Some(true) => Err(Overloaded.into()),
        Some(false) => Err(FailedRun.into()),
        None => Ok(()),
    }
}
pub fn receive(name: &str, receipt: &str, tag: &str) -> R<String> {
    receive_from(name, receipt, tag, "Sugriva", BOT)
}

pub fn receive_from(
    name: &str,
    receipt: &str,
    tag: &str,
    openbot_agent: &str,
    rakazo_bot: &str,
) -> R<String> {
    match name {
        "Orca" => {
            let (session, receipt) = receipt.split_once('/').unwrap_or((ORCA, receipt));
            let wait = orca(&["agent", "wait", receipt, "--timeout", "40", "--json"])?;
            let r = orca(&["agent", "read", session, "--limit", "10", "--json"])?;
            let entries = r["result"]["entries"].as_array();
            if wait["result"]["status"] == "done" && wait["result"]["requestId"] == receipt {
                if let Some(pair) = entries.and_then(|es| {
                    es.windows(2).rev().find(|pair| {
                        pair[0]["role"] == "user"
                            && s(&pair[0]["text"]).contains(tag)
                            && pair[1]["role"] == "assistant"
                    })
                }) {
                    if !s(&pair[1]["text"]).contains(tag) {
                        return Err(FailedRun.into());
                    }
                }
            }
            let reply = r["result"]["entries"]
                .as_array()
                .into_iter()
                .flatten()
                .rev()
                .find(|e| e["role"] == "assistant" && s(&e["text"]).contains(tag))
                .ok_or("Orca answer pending")?;
            Ok(nonempty(&reply["text"])?.into())
        }
        "OpenBot" => {
            for _ in 0..35 {
                let r = openbot(&["status", openbot_agent, receipt, "--json"], None)?;
                match s(&r["status"]) {
                    "completed" => return Ok(nonempty(&r["answer"])?.into()),
                    "failed" | "cancelled" => return Err(FailedRun.into()),
                    _ => pause(800),
                }
            }
            Err("OpenBot answer pending".into())
        }
        "Rakazo" => {
            check_run(receipt)?;
            let session = Session::login()?;
            for poll in 0..45 {
                let r = session.rpc("messages", json!({"botId":rakazo_bot}))?;
                if let Some(m) = r["json"]["messages"]
                    .as_array()
                    .into_iter()
                    .flatten()
                    .rev()
                    .find(|m| m["runId"] == receipt && m["role"] == "bot")
                {
                    let reply = m["blocks"]
                        .as_array()
                        .into_iter()
                        .flatten()
                        .filter(|b| b["kind"] == "text")
                        .filter_map(|b| b["text"].as_str())
                        .collect::<Vec<_>>()
                        .join("\n");
                    if !reply.trim().is_empty() {
                        return Ok(reply);
                    }
                }
                if poll % 8 == 0 {
                    check_run(receipt)?;
                }
                pause(600)
            }
            Err("Rakazo answer pending".into())
        }
        _ => Err("unknown platform".into()),
    }
}
