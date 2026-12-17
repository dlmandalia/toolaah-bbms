# Guha allocation workbook trial

Ten versions of the same real 170-bar packing list test whether the input format changes the extracted records or the resulting allocation workbook. The formats are CSV, TSV, JSON, XML, HTML, fixed-width text, searchable PDF, PNG with OCR, Excel, and a ZIP with two manifest files.

Each run independently reads the fixture, verifies 170 unique bar IDs and 5,331.1510 kg, then reconstructs the historical assignments using the ten client packing lists. It rewrites the bar number, actual weight and booking reference inputs in a copy of the supplied allocation workbook. The 16-tab layout, formula definitions, styles and print settings are preserved. The Summary matches the underlying stock by client. A separate small two-bar search exercises selection against a 60 kg target. The full lot uses the historical assignment as the expected result and does not test the optimality of a new multi-client allocation.

The original lot packing list, final workbook, and ten client PDFs agree on all 170 bar IDs and weights. Silver Delivery contains 166 of those exact ID and weight pairs. Four IDs are absent from the checked Sheet. The separately supplied 955.6807 kg lot contains 32 bars. Its original and stamped PDFs agree on every bar and weight, and all 32 matched Silver Delivery.

Each test was read back in a temporary PostgreSQL table inside a transaction that was rolled back. The Sheet was checked read-only. The installed WhatsApp listener did not automatically process these ZIP messages. The files were downloaded from Test Delivery, and parsing, allocation workbook replay and verification ran locally. No operational entries or WhatsApp messages were sent.
