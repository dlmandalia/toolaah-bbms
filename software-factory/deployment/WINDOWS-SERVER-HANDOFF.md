# Windows Server 2019 installation and operational acceptance

This is an implementation requirement for the developer, not a claim that installation scripts or production software already exist. The user owns a dedicated Windows Server2019 VPS. No Linux host, managed database, cloud object store, email account or external backup account is required.

## Required delivery

Supply tested Windows-native install, update, backup, restore and admin-reset procedures/scripts with the actual application. Record exact dependency versions and Windows2019 compatibility verified at implementation kickoff, plus licenses. The developer chooses suitable maintained libraries within the agreed architecture; do not send ordinary library choices back to the user.

Use a documented installation root such as C:/BBDM with app/, config/, data/files/, logs/, backups/ and tools/. Keep app/config/data/backup paths out of the public web root. Install web/API and document worker as automatically started supervised Windows services; use a PostgreSQL service for authoritative state. Configure HTTPS ingress and certificate renewal with the supplied domain, and private local service/database ports. Implementation chooses and documents the Windows-compatible service wrapper/reverse proxy. Retain generic API access and responsive web access through the same HTTPS domain.

## Deployment inputs, not new business questions

- VPS administrative connection supplied privately during deployment; never store it in this ZIP or logs.
- Final domain and DNS access supplied later. Domain remains configurable. Use localhost/test hostname for implementation acceptance; do not claim live-domain deployment until DNS/TLS is verified.
- Administrator chooses a new initial password locally at installation. Create no public signup or default production credentials. Administrator creates dealer accounts and resets their passwords.
- Each own issuing company's legal details/logo, numbering starting values and manual opening records are operator setup data. Empty initial workspace is valid.
- Exact private Windows storage/backup paths, database credentials and backup encryption/recovery key are generated or supplied during installation and protected with filesystem ACLs.

## Administrator credential file and reset

The requested server-held admin file contains an adaptive salted password hash and necessary hash metadata, never a readable password. Store outside the public app tree, readable/writable only by the service identity and authorized server administrator. The authenticated admin can change the password inside the app. A local reset utility run by the server administrator safely sets a new hash without email, atomically updates the active credential record/file, and invalidates existing admin sessions. Reconcile any database/file cache so neither a stale credential nor two separate passwords stays valid. Do not expose a remote unauthenticated reset endpoint. Dealer credentials are also hashed; reset changes must invalidate their previous sessions as specified by the technical contract.

## Same-VPS backups and recovery

User chose same-VPS backups only and seven-day retention. Encrypt backups and protect encryption material separately from public application files, with a documented local recovery procedure. This offers no off-server disaster recovery: total VPS/disk loss is an explicitly accepted limitation, not a satisfied RPO/RTO scenario.

For recoverable failures retaining backup storage, design database point-in-time capture and coordinated file snapshots/manifests to target a maximum15minutes lost state and4hours restore time. A daily dump alone cannot satisfy the15minute target. Use a complete PostgreSQL base/WAL chain or an equivalently demonstrated method, plus private document/source files, configuration versions, checksums, receipt/idempotency/audit state and durable document jobs. Never place recoverable plaintext credentials in logs or the handoff.

Seven-day cleanup must retain the base backup and dependent log segments necessary to recover the advertised window; do not delete a needed chain merely because one file is older. Record last successful backup, retained window, disk usage, failures and the recoverability limitation in administrator status. Backup failure cannot display success. Keep ordinary business workflow flexible; an operational backup alert is separate from a payment block.

Perform an isolated restore on the Windows target or equivalent Windows2019 test instance. Verify representative bookings, offsets, carried-credit source applications, private documents/checksums, users/keys and no duplicate receipts after replay. Resume/reconcile pending jobs. Record measured recovery point and duration; do not mark target achieved without evidence. No live transactions are authorized during the drill.

## Developer completion evidence

Deliver exact installation/configuration/run commands, service names, ports and filesystem permissions; first-admin setup and local-reset demonstration; user creation/password reset; API-key expiry/revocation; HTTPS and renewal verification; restart/update recovery; local backup/restore evidence; and completed scenario results. UI build success, prototype screenshots and this runbook are not substitutes for those results.
