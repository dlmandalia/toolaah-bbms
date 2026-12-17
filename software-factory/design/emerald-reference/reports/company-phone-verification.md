# Company WhatsApp phone verification

- Each legal company displays its own required phone field in Contacts.
- International-format normalization accepts +91 98765 43210 as <INTERNATIONAL_PHONE> and rejects a local-only number.
- Shared-number save was exercised in the browser: a new PRITAM legal company accepted the same number already assigned to two other companies.
- Phone is not a unique key; legal name/reference duplicate checks remain separate.
- Phone, iPad and laptop Contacts captures refreshed; no horizontal page overflow at390,834,1440CSSpx.
- All14 automated tests passed. Production build succeeded.
- No WhatsApp message was sent. Format validation does not establish ownership or WhatsApp availability.
