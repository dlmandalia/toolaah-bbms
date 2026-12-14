# Toolaah - BBMS · Phase 1 sales on Windows x64

Phase 1 takes sales messages from one approved WhatsApp group, tries the Rust booking rules, and calls the selected native AI agent when a message needs interpretation. The Rust worker validates the result, writes to PostgreSQL and the selected Google Sheet, and sends the confirmation through whatsmeow. Delivery operations and purchase writes are out of scope. Open MCX positions, fixing and booking reports are part of the sales workflow.

The ZIP contains the Windows executables plus launchers for Orca, OpenBot and Rakazo. The three launchers use the same Rust build with their own native AI targets. Pick one platform per installation. Rakazo is the example configuration. The platform login, model access, Google account authorization and phone pairing take place on the server. Run all workers under the same dedicated Windows account.

[Platform installation and remote access](PLATFORMS.md) · [WhatsApp pairing and acceptance](WHATSAPP.md)

## Install

1. Extract the entire ZIP to a stable local folder, for example `C:\Bullion\Phase1`. Keep the `bin` folder beside the launcher. Run the commands below from the extracted folder in Windows PowerShell.
2. Install WSL 2 with a distribution named `Ubuntu` and Docker Engine inside that distribution. Confirm `wsl.exe -d Ubuntu --exec docker info` works under the account that will run the bots. This package is built for Windows x64. Plan for a Windows session when the chosen platform requires one. [Microsoft Windows Server WSL setup](https://learn.microsoft.com/en-us/windows/wsl/install-on-server) · [Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/).
3. Install and sign in to Codex under the same Windows account, connect Google Drive and confirm Codex can open the intended empty Sheet with edit access. The packaged writer uses `codex app-server` and the Google Drive connector. Put the executable path in `codex` if it is unavailable on PATH.
4. Install **one** native platform and create its Sales Booking agent using `bots/Sales-Booking.md`. [Orca project](https://github.com/stablyai/orca) · [OpenBot release used in the pilot](https://github.com/nightly-labs/openbot/releases/tag/v0.88.0) · [Rakazo 0.26.0 self-host guide](https://github.com/elie222/rakazo/blob/v0.26.0/docs/self-host.md).
5. Run the following commands. `Template` creates examples in `%LOCALAPPDATA%\BullionPhase1`. Fill out `server.json` and supply your reviewed sales party aliases in `party-forms.json`. The Sheet ID is the part of the Google Sheets URL between `/d/` and the following slash. Use a fresh Sheet for acceptance. The ZIP carries no existing customer aliases or bookings.

```powershell
.\Phase1.ps1 -Action Smoke
.\Phase1.ps1 -Action Template
notepad "$env:LOCALAPPDATA\BullionPhase1\server.json"
notepad "$env:LOCALAPPDATA\BullionPhase1\party-forms.json"
```

| Platform | Set in server.json |
| --- | --- |
| Orca | Absolute bundled Orca CLI path, workspace ID prefixed with `folder:`, and the Booking session UUID. Keep Orca available in the same Windows account. |
| OpenBot | Absolute path to `openbot-cli.mjs`, Node.js on PATH, and the exact Booking agent name. Allow local scripts for that agent if the platform requires it. |
| Rakazo | Booking bot ID and local Rakazo web service at `127.0.0.1:5173`. Configure a functioning model in the native bot first. |

For Rakazo, create the credential **on the destination server** with the bot's existing Rakazo account. PowerShell encrypts the password for the current Windows user on that machine.

```powershell
Get-Credential | Export-Clixml -LiteralPath "$env:LOCALAPPDATA\BullionPhase1\rakazo-login.xml"
```

6. Check dependencies and initialize PostgreSQL. The installer creates a local PostgreSQL 16 Docker container and a persistent named volume. No PostgreSQL port is published. It refuses to take over a same-name database from a different installation.

```powershell
.\Phase1.ps1 -Action Check
.\Install.cmd
```

7. Enroll a private WhatsApp acceptance group. Add the dedicated bot number and the owner. Use the **bot phone** to link the QR under WhatsApp Linked Devices. Send the exact challenge printed in the console from the **owner phone** in that group. Run only one WhatsApp worker for that number during cutover so the existing worker and server do not both reply.

```powershell
.\Enroll-WhatsApp.cmd
.\Start-Rakazo.cmd
```

Use `Start-Orca.cmd` or `Start-OpenBot.cmd` if that is the configured platform. The launcher stays open and supervises the workers. Ctrl+C stops them. Logs are under `%LOCALAPPDATA%\BullionPhase1\runtime`. An optional Windows Task Scheduler task can run the same launcher under the same logged-on Windows account once the interactive test passes. Set the task working directory to the extracted folder, configure restart on failure and disable parallel instances. Test a server reboot and fresh message before relying on unattended operation. Sign-in-dependent platforms may need that account's desktop session.

## Acceptance and cutover

- Start with the owner-only default. Send a clear synthetic premium sale such as `Demo Metals ki 2 peti silver premium -1100 MCX khula rakho pakki.` Expect a named WhatsApp confirmation with MCX pending. Reconcile party, quantity, premium, pending MCX and the booking reference in PostgreSQL and the Sheet.
- Quote or clearly refer to the original booking and fix MCX. Verify that the original balance is updated, the audit remains linked, and no second sale was created.
- Send a sale with an ambiguous party or rate. Confirm that the native AI asks one clear question on WhatsApp. Answer it naturally and verify the final booking. Send an MCX pending question and check it against the stored ledger.
- Run `.\Phase1.ps1 -Action Verify` after the successful reply to check the Sheet against PostgreSQL and confirm that a sale event was stored. Record the named confirmations and timing from WhatsApp.
- Before opening access to other users, agree on the sales group and import or reconcile its opening balances. A fresh PostgreSQL volume starts empty. Use an isolated acceptance installation first, then a separate `-Root`, `pgContainer` and approved Sheet for production. Change `allowGroupMembers` to `true` only when everyone in the enrolled sales group is authorized to submit orders. This expands intake inside that group only. Run the same acceptance steps at cutover.
- Back up the PostgreSQL volume or a database dump, the runtime data and the restricted server configuration under your normal backup controls. To roll back the listener, stop the launcher and reconcile the last confirmed bookings before transferring the number back to the prior worker.

## Optional specialists

Create these as separate agents under the selected platform using their files in `bots`. Put their exact agent names (OpenBot), session UUIDs (Orca) or bot IDs (Rakazo) in the `modifier` and `files` fields, then restart the launcher.

- `Modifier: …` is an owner-only format preview and change-assessment path. Deployment changes are a separate reviewed action.
- A captionless PDF from the owner routes to File Processing when configured. The worker hands booking evidence to Sales Booking for review. Go to Settings for the relevant server account and put Poppler `pdftotext` on Windows PATH. For scanned pages install Poppler and Tesseract inside Ubuntu. OCR and PDF review are optional. Verify a scanned PDF on the server before using it. Confirm the sale in WhatsApp text after reviewing the extracted terms.
- Hanuman, Nala, Shabari and Sumantra have optional support briefs for native-app operator conversations. The installer starts the booking worker, Sheet writer, WhatsApp transport and configured specialists.
- `CODEX-INSTALL-PROMPT.md` contains the instructions to paste into Codex on the server.
