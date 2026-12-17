# Contacts revision — nickname and multiple legal companies

SCR-21 now uses a nickname → legal company → contact details hierarchy on every device. This revision supersedes the previous Contacts screenshot/anatomy in the original screen atlas and specification.

Each sage nickname header has a real users icon, expand/collapse chevron, nickname label, company count and Add company action. The first group is expanded by default. Legal companies are nested inline with identity reference, customer/supplier relationship and contact notes. Desktop uses two-column detail definitions; phone stacks the details without horizontal scrolling. Search matches nickname, legal name and identity reference and expands matching groups.

Add company prefills its nickname. The form accepts an existing nickname or a new nickname. Save merges nickname matching case-insensitively, rejects duplicate company names/identity references, expands the saved group, clears search and resets the company-specific fields. Companies retain independent legal identities and relationship accounts. Session-only demo behavior remains unchanged.

Evidence: evidence/contacts-nickname-phone.png. Browser verification: PRITAM count changed from2 to3 and the new company appeared inline after Save company. Reload restored illustrative fixtures. Phone390px: document390px, no horizontal overflow.

Phone revision: every legal company requires a WhatsApp / trade confirmation phone, including international country code. The same number can be used by multiple companies; never apply a uniqueness constraint to the phone or merge company identities. Normalized plus-country-code7–15digits is required to save. Confirmations retain legal-company and trade-reference context. The specification and atlas have now been regenerated with this hierarchy and phone field. Actual WhatsApp sending remains unconnected. Latest evidence is final-phone-SCR-21.png, final-ipad-SCR-21.png and final-laptop-SCR-21.png.
