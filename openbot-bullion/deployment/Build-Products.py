"""Stage three standalone BBMS repositories with no pilot state or credentials.

NOTE: this output is the shared beta/trial baseline. The production Toolah-Okra,
Toolah-OpenBot and Toolah-Rakazo checkouts are hand-maintained and have diverged
(production-operator gate, dedicated-number installer, no WhatsApp Modifier path).
Do not copy staged output over them. Stage only into a new empty directory."""
import argparse
import json
import re
import shutil
from pathlib import Path


DEPLOYMENT = Path(__file__).resolve().parent
SOURCE = DEPLOYMENT.parent
PRODUCTS = {"Toolah-Okra": "Orca", "Toolah-OpenBot": "OpenBot", "Toolah-Rakazo": "Rakazo"}
SYNTHETIC = {
    "aarav":"maple", "anant":"cedar", "bala jetha":"beryl trading", "brothers":"partners",
    "chintamani":"clearwater", "grow more":"green valley", "sons":"merchants", "rajkot":"harbor",
    "jjpl":"demo alloy", "moon star":"silver sky", "nakoda":"northstar", "om bullion":"oak bullion",
    "agra":"granite bay", "parekh":"prairie", "raju":"roy", "ramesh":"ryan", "rajuramesh":"royryan",
    "rushabh":"riverstone", "manekchock":"market square", "manekchowk":"market square",
    "shyam":"sycamore", "suvidhi":"summit", "usha":"sunrise", "viraj":"vista", "vraj":"vista",
}
PARTY_WORDS = re.compile(r"\b(?:" + "|".join(map(re.escape, sorted(SYNTHETIC, key=len, reverse=True))) + r")\b", re.I)


def fictional(text):
    def substitute(match):
        original = match[0]
        name = SYNTHETIC[original.lower()]
        return name.upper() if original.isupper() else name.title() if original.istitle() else name.capitalize() if original[0].isupper() else name
    return PARTY_WORDS.sub(substitute, text)


def edit(path, old, new):
    body = path.read_text(encoding="utf-8")
    if old not in body:
        raise RuntimeError(f"Review release transform in {path.name}: {old[:110]}")
    path.write_text(body.replace(old, new), encoding="utf-8")


def pg_transform(path, start, end, command, module):
    body = path.read_text(encoding="utf-8")
    a = body.index(start)
    b = body.index(end, a)
    path.write_text(module + body[:a] + command + body[b:], encoding="utf-8")


def stage(root, slug, platform):
    repo = root / slug
    repo.mkdir()
    engine = repo / "engine"
    for path in ("src", "tests"):
        shutil.copytree(SOURCE / "engine" / path, engine / path)
    for path in ("Cargo.toml", "Cargo.lock"):
        shutil.copy2(SOURCE / "engine" / path, engine / path)
    transport = repo / "transport"
    transport.mkdir()
    for item in (SOURCE / "transport").iterdir():
        if item.suffix == ".go" or item.name in ("go.mod", "go.sum"):
            shutil.copy2(item, transport / item.name)
    shutil.copy2(DEPLOYMENT / "kit/schema.sql", repo / "schema.sql")
    shutil.copytree(DEPLOYMENT / "products", repo, dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("postgres.rs", "__pycache__"))
    shutil.copy2(DEPLOYMENT / "kit/bots/Sales-Booking.md", repo / "Booking.md")
    spec = DEPLOYMENT / "platforms" / slug.replace("-", " ") / "guha"
    shutil.copy2(spec / "SKILL.md", repo / "Guha.md")
    (repo / "platform.txt").write_text(platform + "\n", encoding="ascii")

    src = engine / "src"
    native = src / "bin/native"
    modifier = src / "bin/router/modifier.rs"
    shutil.copy2(DEPLOYMENT / "products/modifier/router.rs", modifier)
    controls = src / "bin/router/controls.rs"
    edit(controls, "use super::*;\n", 'use super::*;\n#[path = "modifier.rs"]\nmod modifier;\n')
    edit(controls, "pub fn role_request(root: &Path, event: &Value) -> Result<Option<Value>> {\n",
         "pub fn role_request(root: &Path, event: &Value) -> Result<Option<Value>> {\n"
         "    if let Some(response) = modifier::request(root, event)? { return Ok(Some(response)); }\n")
    shutil.copy2(DEPLOYMENT / "products/postgres.rs", src / "postgres.rs")
    pg_transform(src / "book.rs", '    let mut c = if cfg!', '    for (k, v) in params',
                 '    let mut c = postgres::command();\n', '#[path = "postgres.rs"]\nmod postgres;\n')
    pg_transform(src / "bin/bullion-sinks.rs", '    let mut cmd;', '        .stdin(Stdio::piped())',
                 '    let mut child = postgres::command()\n', '#[path = "../postgres.rs"]\nmod postgres;\n')
    pg_transform(src / "bin/router/sequential.rs", '    let mut pg = Vec::new();', '    Ok(serde_json::from_str(&command',
                 '    let args = postgres::args();\n', '#[path = "../../postgres.rs"]\nmod postgres;\n')
    alloc = src / "bin/allocation/whatsapp_trial.rs"
    pg_transform(alloc, '    let mut command = Command::new("docker");', '    for (name, value) in vars',
                 '    let mut command = postgres::command();\n', '#[path = "../../postgres.rs"]\nmod postgres;\n')
    edit(alloc, 'const PLATFORMS: [&str; 3] = ["Orca", "OpenBot", "Rakazo"];',
         f'const PLATFORMS: [&str; 1] = ["{platform}"];')
    edit(alloc, '    process::{Command, Stdio},', '    process::Stdio,')
    edit(alloc, 'serde_json::from_slice(&fs::read(path)?)?',
         'serde_json::from_str(fs::read_to_string(path)?.trim_start_matches(\'\\u{feff}\'))?')

    adapter = native / "platform.rs"
    content = adapter.read_text(encoding="utf-8")
    content = re.sub(r'const (ORCA|BOT): &str = "[^"]+";\n', '', content)
    adapter.write_text(content, encoding="utf-8")
    edit(adapter, 'programs()?.join("orca/resources/bin/orca.exe")', 'program("BULLION_ORCA_CLI", "orca/resources/bin/orca.exe")?')
    edit(adapter, 'programs()?.join("OpenBot/resources/cli/openbot-cli.mjs")', 'program("BULLION_OPENBOT_CLI", "OpenBot/resources/cli/openbot-cli.mjs")?')
    edit(adapter, 'fn orca(args:', '''fn setting(key: &str) -> String {
    env::var(key).unwrap_or_default()
}
fn program(key: &str, default: &str) -> R<PathBuf> {
    if let Some(path) = env::var_os(key) { return Ok(path.into()); }
    if default.starts_with("orca/") && !cfg!(windows) { return Ok("orca-ide".into()); }
    Ok(programs()?.join(default))
}
fn orca(args:''')
    edit(adapter, '"folder:5c868802-2f9e-4125-9960-692cdb8bf55d"', '&setting("BULLION_ORCA_WORKSPACE")')
    edit(adapter, '"Sugriva"', '&setting("BULLION_OPENBOT_AGENT")')
    edit(adapter, ', BOT)', ', &setting("BULLION_RAKAZO_BOT"))')
    edit(adapter, '    let v = match name {', '    let selected_orca = setting("BULLION_ORCA_SESSION");\n    let v = match name {')
    edit(adapter, 'if session.is_empty() { ORCA } else { session }', 'if session.is_empty() { &selected_orca } else { session }')
    edit(adapter, 'let (session, receipt) = receipt.split_once(\'/\').unwrap_or((ORCA, receipt));',
         'let default_session = setting("BULLION_ORCA_SESSION");\n            let (session, receipt) = receipt.split_once(\'/\').unwrap_or((&default_session, receipt));')
    a = '        let f = PathBuf::from(env::var_os("LOCALAPPDATA")'
    b = '        let client = Client::builder()'
    body = adapter.read_text(encoding="utf-8")
    i = body.index(a, body.index('    fn fresh()'))
    j = body.index(b, i)
    adapter.write_text(body[:i] + '''        let f = PathBuf::from(env::var_os("BULLION_RAKAZO_LOGIN").ok_or("Set BULLION_RAKAZO_LOGIN")?);
        let body: V = serde_json::from_slice(&fs::read(f)?)?;
        check(body["email"].is_string() && body["password"].is_string(), "Invalid Rakazo login JSON")?;
''' + body[j:], encoding="utf-8")
    body = adapter.read_text(encoding="utf-8")
    i = body.index('#[cfg(windows)]\nfn decrypt')
    j = body.index('#[derive(Clone)]\nstruct Session', i)
    adapter.write_text(body[:i] + body[j:], encoding="utf-8")

    aliases = json.loads((src / "party_forms.json").read_text(encoding="utf-8"))
    (src / "party_forms.json").write_text('{"demo metals":"Demo Metals"}\n', encoding="utf-8")
    (src / "bin/measure/sales_expected.json").write_text("[]\n", encoding="utf-8")
    (src / "test_party_forms.json").write_text(json.dumps({fictional(k):fictional(v) for k,v in aliases.items()}, indent=2)+"\n", encoding="utf-8")
    for file, default in [(src / "dictionary.rs", "party_forms.json"), (native / "fast.rs", "../../party_forms.json"), (native / "rules.rs", "../../party_forms.json"), (src / "bin/allocation/planner.rs", "../../party_forms.json")]:
        tests = default.replace("party_forms.json", "test_party_forms.json")
        edit(file, f'serde_json::from_str(include_str!("{default}"))',
             f'''serde_json::from_str(&std::env::var_os("BULLION_PARTY_FORMS")
            .map(|path| std::fs::read_to_string(path).expect("could not read party dictionary"))
            .unwrap_or_else(|| if cfg!(test) {{ include_str!("{tests}") }} else {{ include_str!("{default}") }}.to_owned()))''')

    sinks = src / "bin/bullion-sinks.rs"
    edit(sinks, 'm.len() == 3', '!m.is_empty()')
    edit(sinks, '["OpenBot", "Orca", "Rakazo"].iter().all(|p| ids[p]\n                .as_str()',
         'ids.as_object().is_some_and(|m| m.iter().all(|(p, value)| ["OpenBot", "Orca", "Rakazo"].contains(&p.as_str()) && value.as_str()')
    edit(sinks, '.is_some_and(|id| seen.insert(id))),', '.is_some_and(|id| seen.insert(id)))),')
    edit(sinks, 'configure three distinct spreadsheets', 'configure a distinct spreadsheet for each enabled platform')
    projection = src / "bin/sinks/projection.rs"
    edit(projection, 'let id = field(&ids, p)?;', 'let Some(id) = ids[p].as_str() else { continue };')
    edit(projection, 'let id = ids[p].as_str().unwrap();', 'let Some(id) = ids[p].as_str() else { continue };')

    main = transport / "main.go"
    edit(main, '"regexp"', '"regexp"') if '"regexp"' in main.read_text(encoding="utf-8") else None
    edit(main, '"path/filepath"', '"path/filepath"\n\t"runtime"')
    edit(main, 'filepath.Join(local, "BullionOpenBot", "shadow")', f'filepath.Join(local, "{slug}", "whatsapp")')
    edit(main, 'engine := flag.String("engine", filepath.Join(filepath.Dir(exe), "bullion-demo.exe"), "Rust executable")',
         'suffix := ""\n\tif runtime.GOOS == "windows" { suffix = ".exe" }\n\tengine := flag.String("engine", filepath.Join(filepath.Dir(exe), "bullion-demo" + suffix), "Rust executable")')
    edit(main, 'flag.Parse()\n\tdir', 'flag.Parse()\n\tif *dedicated || !filepath.IsAbs(*stateDir) { return fmt.Errorf("scope the listener to an approved group and absolute state directory") }\n\tdir')
    guha = transport / "guha.go"
    edit(guha, '"path/filepath"', '"path/filepath"\n\t"runtime"')
    edit(guha, 'strings.TrimSpace(string(linux))', 'strings.TrimSpace(string(linux))')
    edit(guha, 'if e.Media {\n\t\tconversion', 'if e.Media && runtime.GOOS == "windows" {\n\t\tconversion')
    # Use the native allocation executable on both hosts. The Windows Rust PDF
    # reader invokes Poppler/Tesseract through WSL itself.
    body = guha.read_text(encoding="utf-8")
    i = body.index('\tif e.Media && runtime.GOOS')
    j = body.index('\tcmd.Stdin', i)
    body = body[:i] + '''\tif e.Media { payload["pdf"] = e.TrialPDF }
\tbody, _ := json.Marshal(payload)
\tcmd := exec.CommandContext(ctx, g.LinuxBinary, "whatsapp-trial", g.LinuxConfig)
''' + body[j:]
    body = body.replace('\n\t"runtime"', '').replace('!strings.HasPrefix(config.LinuxBinary, "/") || !strings.HasPrefix(config.LinuxConfig, "/")', '!filepath.IsAbs(config.LinuxBinary) || !filepath.IsAbs(config.LinuxConfig)')
    guha.write_text(body, encoding="utf-8")
    edit(guha, "\t\tif replies[p] == \"\" {\n\t\t\treturn fmt.Errorf(\"missing %s trial reply\", p)\n\t\t}", f'''\t\tif p != "{platform}" {{
            if err := os.WriteFile(filepath.Join(folder, p+".withdrawn"), nil, 0600); err != nil {{ return err }}
            continue
        }}
\t\tif replies[p] == "" {{ return fmt.Errorf("missing %s trial reply", p) }}''')

    for item in repo.rglob("*"):
        if item.is_file() and item.suffix in (".rs", ".go", ".md", ".json", ".py"):
            if item.suffix in (".rs", ".go", ".md"):
                raw = item.read_text(encoding="utf-8")
                redacted = fictional(raw)
                if redacted != raw:
                    item.write_text(redacted, encoding="utf-8")
            if re.search(r"(?i)(users[/\\]+dipen|/home/dipen|120363\d{10}|ghp_[a-z0-9]{30}|gho_[a-z0-9]{30}|sk-proj-[a-z0-9_-]{20})", item.read_text(encoding="utf-8")):
                raise RuntimeError(f"Pilot identity or credential marker in {item}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    # This script stages the shared beta/trial baseline. It does not reproduce the
    # hand-maintained production editions and must never be pointed at a checkout.
    output = args.output.resolve()
    for folder in (output, *output.parents):
        if (folder / ".git").exists() or (folder / "platform.txt").is_file():
            raise SystemExit(f"Refusing to stage into {folder}: it is a Git checkout or a product edition. Use a new empty directory.")
    if output.exists() and any(output.iterdir()):
        raise SystemExit(f"Refusing to stage into non-empty {output}. Use a new empty directory.")
    args.output.mkdir(parents=True, exist_ok=True)
    for name, platform in PRODUCTS.items():
        stage(args.output, name, platform)
