# Bullion booking comparison

Tested December 12, 2026 on Dipen's Windows machine. One run submits a silver sale, repeats its source ID, then submits an unknown customer. Expected receipts are demo_booked, duplicate and review. A correct ledger contains one booked sale and one review event.

| Route | Completed samples | Median elapsed | Measurement |
|---|---:|---:|---|
| Direct Rust through the PowerShell test | 10 | 2.35 s | From script invocation through all three receipts, including snapshot and process startup. Individual samples ranged from 0.28 to 6.27 seconds. |
| Orca 1.4.306, Codex structured chat, GPT-6-Luna Low | 3 timed follow-ups | 10.71 s | Orca CLI send through completed turn. Individual samples were 10.74, 10.71 and 9.50 seconds. Checked each SQLite file independently. |
| OpenBot 0.88.0, Sugriva | 10 earlier completed turns | 18.08 s | OpenBot stored turn start to completion. Confirmed each referenced ledger held one booking and one review. These earlier runs used rule version 1. |
| Rakazo 0.26.0 | 0 | Pending | Self-hosted locally. Six roles and their group verified. No completed end-to-end Rakazo booking turn. |

Orca used rule version 2. The examples exercise rules common to both versions. Different timing boundaries, rule versions, histories and machine load limit cross-app comparisons. All times are for a full three-input local demo. Live WhatsApp receipt and Google Sheets write times remain unmeasured.

## Try Orca

Open Orca and choose the Bullion-Bot-Trial project, then its Codex chat. Ask it to run the following command once and report the three receipts and ledger filename.

```powershell
./bin/Test-Sugriva.ps1
```

OpenBot's Sugriva accepts the same request with `./imported/Test-Sugriva.ps1`. Each run gets a fresh demo ledger. Orca chat used the existing ChatGPT subscription. Terminal mode requested a separate hook review. Orca also reported that terminals running inside the server process may end on a server restart.

## Rakazo setup status

The local service runs in Ubuntu/WSL under ~/rakazo-bullion. Windows reached the web app at http://127.0.0.1:5173 and the API on loopback port 3100. The Bullion Business group contains Hanuman, Sumantra, Sugriva, Guha, Shabari and Nala with the OpenBot trial instructions and daily check-ins disabled.

Use **Open local Rakazo.cmd** in this folder. The launcher opens the local sign-in and can copy the generated local password for 60 seconds. The password is stored under Windows user encryption outside OneDrive. Select Continue with email. To use the ChatGPT subscription, open Settings → Models → OpenAI Codex → Sign in with ChatGPT in the local app.

WSL restarted on December 12. Rakazo's database, API, worker and supervisor reported healthy, and the separately hosted PostgreSQL database accepted connections. The local launcher keeps a WSL session open while testing. The app image is pinned to the installed v0.26.0 release.

Sugriva's own workspace now contains the Linux Rust executable and Test-Sugriva.py. Running the test as the ordinary Rakazo user in its Docker computer produced demo_booked, duplicate and review. The test read SQLite back and verified one booking and one review in sugriva-smoke-450254b2-7a4d-451c-962b-c855146b61d0.db. For the chat test ask Sugriva, “In my bot workspace, run python3 Test-Sugriva.py once and report the three receipts and the verified ledger filename.” The sandbox test excludes model and chat latency. ChatGPT sign-in and a timed chat run remain pending.

[Orca project](https://github.com/stablyai/orca) · [Rakazo release](https://github.com/elie222/rakazo/releases/tag/v0.26.0) · [Rakazo self-host instructions](https://github.com/elie222/rakazo/blob/v0.26.0/docs/self-host.md)

## Native Orca Bots

All six Bullion roles were created in Orca Bots using signed-in Codex. Sugriva completed the three-input synthetic test from its bot Home chat. A separate SQLite read confirmed one silver sale and one unknown-party review. The Orca timing above was measured in the project chat. This native bot run verified behavior only.
