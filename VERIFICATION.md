# Phase 1 release verification

The Windows build passed the offline Go transport integration suite and the packaged adapter-to-Rust booking smoke test. On a separate local PostgreSQL container, the installer created both ledger tables and successfully reapplied the schema. A synthetic open-MCX sale passed via the compiled Rust worker in each of the Orca, OpenBot and Rakazo configurations. For each one, the writer and verifier reconciled the PostgreSQL event and a sales balance row using a simulated Google Sheets connector.

The destination server, real WhatsApp pairing and reply delivery, live Google Sheet access and native AI fallback still require the acceptance steps in START-HERE.md. Existing WhatsApp credentials and ledger records are outside this distribution.
