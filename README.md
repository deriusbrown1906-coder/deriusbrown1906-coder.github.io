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

### Field Sales Funnel Command Center
[Live demo](https://dpbrownai.com/sales-funnel-command-center/) · code in [`/sales-funnel-command-center`](./sales-funnel-command-center)

**The problem:** a field sales team loses deals at the handoffs: incomplete site drawings stall estimating, slow quotes let prospects go cold, and large-loss jobs wait on equipment and vendors.

**What it does:**
- Shows a stage-by-stage funnel with conversion, drop-off and leaked dollars, filterable by location, rep, opportunity type, quote turnaround, status and lead campaign.
- Compares 5 field reps and 14 locations, and opens a detail drawer per opportunity.
- Tracks large-loss equipment and vendor readiness by location, and lead qualification quality by campaign.
- Simulates quote SLA, packet completeness and follow-up changes to project recovered revenue and hours saved.
- Ranks bottlenecks by dollars leaked and generates a board / exec brief.

**How it works:** single HTML file, vanilla JavaScript, no build step. All figures come from seeded sample data, not real customer records.

### Multi-Channel SLA, Fulfillment & Response Desk
[Live demo](https://dpbrownai.com/SLA-Response-Desk/) · code in [`/SLA-Response-Desk`](./SLA-Response-Desk)

**The problem:** orders and messages arrive from the website, TikTok DMs, Instagram DMs and Etsy, each with its own inbox and deadline. Late shipments and slow replies go unseen, customers get answered twice (once by us, once by a Pirate Ship tracking email), and popular items sell out before anyone notices.

**What it does:**
- Counts down each order's dispatch deadline and flags On Track, At Risk and Breached.
- Lists messages that need a real reply and hides tracking questions Pirate Ship already answered.
- Flags SKUs to reorder from sales velocity, lead time and a safety buffer.
- Models monthly Pirate Ship shipping spend (USPS and UPS).
- Simulates SLA and automation impact and generates a one-minute board and executive brief.

All customer information is adjusted for privacy; data is demo data.
