# Connect the dedicated WhatsApp number

1. Run `Install.cmd` from the extracted Windows kit. Prepare a private acceptance group containing the dedicated bot account and the owner account.
2. Run `Enroll-WhatsApp.cmd`. On the **bot phone**, open WhatsApp **Linked Devices → Link a Device** and scan the QR printed by the console. [WhatsApp Linked Devices guide](https://faq.whatsapp.com/1317564962315842).
3. Once the console shows the enrollment challenge, send the exact printed phrase from the **owner phone** in that group. This records the group and the owner's sender identity. Start the launcher for your selected platform.
4. From the owner phone, send `Demo Metals ki 2 peti silver premium -1100 MCX khula rakho pakki.` while the example alias is configured. Check for a named reply, two peti with MCX pending, and a matching booking in the trial Google Sheet and PostgreSQL. Send a linked MCX fixing and run `.\Phase1.ps1 -Action Verify`.
5. Keep `allowGroupMembers` set to `false` during owner-only acceptance. For a production group with authorized staff, enroll an isolated production profile and enable group members after sign-off. Keep a single listener for the number during cutover.

If a linked session is still valid, a normal restart reuses its locally saved session. If the phone has removed the link, stop the worker and pair a fresh isolated profile under the approved cutover procedure. Treat the QR, enrollment challenge and local session files as credentials. The platform's own WhatsApp integration is separate from this flow. The BBMS worker uses the packaged whatsmeow adapter.
