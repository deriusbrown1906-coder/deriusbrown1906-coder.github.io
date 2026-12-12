# DP Brown AI

Personal site and projects, live at [dpbrownai.com](https://dpbrownai.com).

## Projects

### Commercial Signed-to-Start Readiness & Handoff Tracker
[Live demo](https://dpbrownai.com/commercial-readiness-tracker/) · code in [`/commercial-readiness-tracker`](./commercial-readiness-tracker)

**The problem:** a signed commercial contract earns nothing until the first service visit happens. Deals stall on small, fixable things (a missing insurance certificate, no gate code, a branch that never booked the visit) and nobody notices until the start date has slipped.

**What it does:**
- Scores every signed account from four readiness checks: inspection, COI / compliance, site access and pest zones, branch dispatch.
- Calculates status automatically: *Ready for Dispatch*, *Start Date At Risk* or *Missing Site Info*.
- Opens a drawer per account to tick off checks, flag blockers, add site notes and generate a copy-ready branch dispatch packet.
- Updates revenue-pending, ready-rate, days-since-signed and at-risk KPIs, plus per-branch cards, as data changes.
- Imports a spreadsheet to add or update accounts in bulk, with a formatted Excel template to download.
- Generates an executive / board brief with a 60-second talk track from the live data.

**How it works:**
- Single HTML file, vanilla JavaScript, no build step.
- One array of account objects is the source of truth, and every view re-renders from it.
- Readiness % = completed checks ÷ 4. Status is derived from readiness, flagged blockers, days to the start date and days since signed.
- Uploads are read in the browser with [SheetJS](https://sheetjs.com/). Accounts are matched by name (update) or added (new), and invalid rows are skipped with a reason.
