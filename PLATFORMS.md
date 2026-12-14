# Install the AI platform

Choose one native AI platform for this installation. All three can run on Linux independently. The current Toolaah - BBMS installer and its platform adapters are packaged for Windows x64, so use the Windows-side setup below when running both together.

| Platform | Windows host | Linux host | Access from another machine |
| --- | --- | --- | --- |
| Orca | Windows desktop package | Linux desktop package or headless Orca server | Use private Orca pairing over an existing VPN or SSH. Keep the Orca service port off the public internet. [Orca remote server guide](https://orca.dev/docs/remote-servers) |
| OpenBot | Windows desktop package | AppImage or upstream self-hosted Linux server | Use OpenBot's Remote host setup. Its Docker mode connects outbound for remote access. The BBMS CLI talks to the local scripts endpoint on loopback. [OpenBot hosted server](https://github.com/nightly-labs/openbot/blob/main/docs/self-hosted-server.md) · [Docker and network setup](https://github.com/nightly-labs/openbot/blob/main/docs/docker.md) · [Local scripts](https://github.com/nightly-labs/openbot/blob/main/docs/automation.md) |
| Rakazo | Ubuntu under WSL 2 with Docker | Linux Docker Compose | The web UI binds to loopback port `5173` by default. Use a private tunnel for administration. For an intentional public installation, configure the vendor's HTTPS reverse proxy and public origins. [Rakazo self-hosting](https://github.com/elie222/rakazo/blob/v0.26.0/docs/self-host.md) |

## Orca

1. Install the Windows x64 package and open Orca in the same Windows account as the BBMS launcher. The upstream downloads also provide Linux and headless options. [Orca releases](https://github.com/stablyai/orca/releases).
2. In Orca, add a workspace and start a Codex chat with [the Sales Booking brief](bots/Sales-Booking.md). Send a harmless message to confirm that the agent can answer.
3. Locate `resources\bin\orca.exe` under the Orca installation. From PowerShell, set `$orca` to its full path. Run the following commands. Copy the Booking session ID into `orca.booking` and the folder workspace ID into `orca.workspace` in `server.json`. Set `orca.cli` to the full executable path. Use JSON escaping for backslashes.

```powershell
& $orca worktree list --json
& $orca agent list --json
```

For operator access from another machine, follow Orca's private pairing instructions. A headless Linux Orca installation is a platform option. The current Windows BBMS package uses the local Windows CLI and requires destination acceptance for any remote topology. [Orca remote server guide](https://orca.dev/docs/remote-servers).

## OpenBot

1. Install `OpenBot-0.88.0-x64.exe` from the release assets and open it under the BBMS Windows account. Have `node` available on PATH. Use the upstream self-hosted guide if installing OpenBot alone on Linux. [OpenBot 0.88.0 release](https://github.com/nightly-labs/openbot/releases/tag/v0.88.0) · [OpenBot Linux server setup](https://github.com/nightly-labs/openbot/blob/main/docs/self-hosted-server.md).
2. Connect the model account and create a Booking agent, for example `Sugriva`, with [the Sales Booking brief](bots/Sales-Booking.md). Enable **Local scripts** for that agent and any optional specialist that BBMS should call.
3. Set `openbot.booking` to the exact agent name and `openbot.cli` to the full path of `resources\cli\openbot-cli.mjs`. Set `$cli` to that same path for this local verification. [OpenBot local scripts guide](https://github.com/nightly-labs/openbot/blob/main/docs/automation.md).

```powershell
node $cli list --json
```

Use the platform's Remote host feature for off-server access. Keep the local scripts endpoint on loopback. [OpenBot hosted server](https://github.com/nightly-labs/openbot/blob/main/docs/self-hosted-server.md).

## Rakazo

1. Install Rakazo v0.26.0 in a dedicated directory inside Ubuntu under WSL 2. Use the vendor's Docker image installation procedure from that release. Run Docker from the same Ubuntu distribution used by the BBMS launcher and keep the default local web address. [Rakazo 0.26.0 self-hosting and Docker setup](https://github.com/elie222/rakazo/blob/v0.26.0/docs/self-host.md#published-images-no-checkout).
2. On the BBMS Windows host, open `http://127.0.0.1:5173`. Create or sign in to the Rakazo account, connect its model in Settings, and create a bot with [the Sales Booking brief](bots/Sales-Booking.md). Confirm that it answers a test message in Rakazo. Put the bot ID in `rakazo.booking` in `server.json`.
3. After running `Phase1.ps1 -Action Template`, save the Rakazo account credential on the Windows host while signed in as the BBMS Windows user.

```powershell
Get-Credential | Export-Clixml -LiteralPath "$env:LOCALAPPDATA\BullionPhase1\rakazo-login.xml"
Test-NetConnection -ComputerName 127.0.0.1 -Port 5173 -InformationLevel Quiet
```

If an operator already has authorized SSH access to the host that serves Rakazo on loopback, run this from the operator's computer and open `http://127.0.0.1:15173` there. Replace the sample user and host.

```shell
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:15173:127.0.0.1:5173 operator@server
```

The SSH tunnel uses the host's existing SSH access. For a deliberately public Rakazo site, use the upstream HTTPS reverse proxy instructions and retain the local web endpoint required by BBMS. [Rakazo reverse proxy and origin settings](https://github.com/elie222/rakazo/blob/v0.26.0/docs/self-host.md).

## Ports for this release

The BBMS launcher expects WhatsApp and Google access outbound and the selected AI platform available locally. PostgreSQL stays inside Docker with no published port. The installer makes no firewall changes. Use the platform's documented private-access path above if staff need to open its UI remotely.
