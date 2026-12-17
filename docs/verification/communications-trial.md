# Toolah Communications trial

All three Windows and Linux packages are in the packages directory. These are local trial builds. GitHub production still points to v0.2.0.

On a fresh install provide the writable Sheet URL and the dedicated WhatsApp bot number, including country code. Scan the QR from that same phone.

```text
python install.py up --sheet-url "YOUR_WRITABLE_SHEET_URL" --bot-number "+COUNTRY_CODE_AND_NUMBER"
```

The installer records the bot number and Sheet URL in server.json. Keep the same runtime for an upgrade. If replacing the phone, update the number and pair the intended phone in an appropriate runtime. To change Sheets for an existing ledger, use the migration instructions. The Communications Settings board handles communications/policy.json only.

Messages from direct chats and groups are considered by default. Setup can start with empty Booking parties and Delivery access tabs. Register business parties and authorize operators before writing trades or allocating stock. The native board can set booking operator numbers and Guha delivery scope without putting those choices into the install wizard. The policy can mute groups, block numbers and filter literal terms in incoming or outgoing text. It does not infer whether an unfamiliar message is malicious.

Connector tests, installer config tests and archive checksums passed on all editions. All three native boards were provisioned. Okra and OpenBot read the assigned trial policy and saved an approved single-field change while preserving all other fields. Both editions rejected a mismatched bot number against an existing linked session. Rakazo provisioned its board. It reported that the host tool could not access the policy, and the retry after opening the desktop app did not return. The Rakazo host needs to give its board access to the communications directory to complete the native edit verification. Administrators can already edit the same policy file directly. A full live WhatsApp rules trial for these new packages is pending.
