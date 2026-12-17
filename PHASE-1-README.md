# Toolaah - BBMS

**Phase 1 · Sales Booking** receives messages in a dedicated WhatsApp group, applies the Rust booking rules, and calls one selected AI platform when a message needs interpretation. PostgreSQL stores the verified sale. The Google Sheet mirrors it, and the bot sends its named confirmation back through whatsmeow. Delivery is a later phase.

## Install

1. [Download the Windows x64 release](https://github.com/dlmandalia/toolaah-bbms/releases/tag/phase-1-sales-v1.0.0). Use the named installer ZIP in Assets. The release also provides its SHA-256 checksum.
2. [Install Orca, OpenBot or Rakazo](PLATFORMS.md). All three have Linux deployment options. This BBMS release uses Windows x64 with WSL 2 Ubuntu and Docker.
3. [Install and configure BBMS](START-HERE.md). Set up your authorized Google Sheet and sales party aliases.
4. [Link the dedicated WhatsApp number](WHATSAPP.md) and run a booking and MCX-fixing test in the private acceptance group.
5. If Codex is already on the server, [paste the installation prompt](CODEX-INSTALL-PROMPT.md) into Codex from the extracted folder.

[Platform remote access and ports](PLATFORMS.md#ports-for-this-release) · [Verification and remaining acceptance checks](VERIFICATION.md)

The Windows kit contains separate launchers for Orca, OpenBot and Rakazo, plus role briefs for Sales Booking, Modifier, File Processing and the support agents. The ZIP uses a blank ledger and a synthetic party alias for the first smoke test.
