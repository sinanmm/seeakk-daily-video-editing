# SEEAKK · Lead Performance Dynamics Platform deck (updated 2026-12-23)

Source: the user's Canva export `LEAD_PERFORMANCE_DYNAMICs_PLATFORM.pdf` (6 pages, 1440×810 pt).

Changes:
- Removed original page 3 ("SEEAKK philosophy around three layers") and page 6 (funnel illustration).
- Kept original pages 1, 2, 4, 5 untouched (copied as-is from the PDF).
- Added 4 pages in the deck's theme (Glacial Indifference titles/body, Barlow Semi Condensed labels, panel green #79B657,
  accent #5aa227, navy #061d82) with the deck's own logo copied from the original page 3 at the same position:
  5. Mandatory follow-up: no lead without a next step
  6. Smart lead automation: no lead waits (Meta lead import, auto-assign, auto follow-up, auto-reassign)
  7. SEEAKK AI assistant: ask, or just say it (answers, voice actions, activity reports)
  8. WhatsApp API integration: every lead chat in SEEAKK (chats on lead page, send, auto welcome, templates, one inbox)
- Mock screens on pages 7-8 are labelled "Illustrative example"; page 5 notes "Follow-up rules work as configured for each team."

Rebuild: `source/pages.html` → `node source/topdf.cjs pages.html new_pages.pdf` → merge with PyMuPDF (pages 1,2,4,5 + new pages,
logo clip Rect(1100,5,1430,100) from original page 3). Fonts: Glacial Indifference and Barlow Semi Condensed (SIL OFL, via @fontsource).
