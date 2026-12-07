# VeraTracks office Reports (mockups)

Static mockups. Example data only (Northgate Fire & Security). Nothing is built, hosted or sent. Every screen has an **Example data** badge.
Source in `src/`. Rebuild: `cd src && python3 screens.py && python3 shoot.py && python3 board.py`. `shoot.py` also runs the checks and writes `src/check.json`.

Read-only research on office repo `teejaymurone89/veratracks-v2`, `main` at **5bf61a6f** (Dec 6, 9:14 AM PT). Styling is copied from `settings-redesign-mockups/src/` (navy sidebar, white top bar, #24394B primary, real dark palette, Lucide icons). That folder was not changed.

## Screens (36 PNGs plus the board)
| File | What |
|---|---|
| 00-overview-board | All screens on one board (top of each) |
| 00a-reports-home | Home: Favorites row, Profitability feature card, Business, then operational groups, date range, Schedule email |
| 00b-reports-home-date-range | Same, global date range open (presets, calendar, start and end) |
| 00c-schedule-email-modal | Schedule email modal (opened from Cash and AR): recipients, how often, day and time, dates, CSV and/or PDF |
| R01a to R01e | Profitability: overview, service rate check, upsell, commission planner, drill-down |
| R02a to R02d | Technician performance and profitability: overview, time and cost vs average, one-tech drill-down, overview in dark mode |
| B01 to B10 | Business: owner dashboard, revenue trend and forecast, recurring revenue, customer profitability, cash and AR, backlog, pipeline forecast, revenue and profit per tech, labor and overtime, retention |
| O01 to O09 | Operational: timesheets, tech utilization (export menu open), open tickets by age, inspections due, first-time fix and callbacks, open deficiencies, timesheet exceptions, travel time and miles, time edits audit |
| D01 | Reports home in dark mode |
| P01 to P04 | iPad portrait 1024 by 1366: home, Profitability overview, Owner dashboard, Technician performance overview |

Desktop is 1280 at 2x, iPad 1024 by 1366 at 2x.

## What exists today versus what is new (main 5bf61a6f)
There is **no Reports page today**. The sidebar group Reports has one child, Timesheets (`resources/js/lib/portal-nav.ts`, `MENU`). Four reports exist only as JSON that feeds the dashboard Reports strip (`resources/js/pages/dashboard.tsx` `ReportsStrip`).

| Report | Status | Where it is today |
|---|---|---|
| Timesheets (O01) | **Exists** | `/time` page, tabs Today, Timesheets, Approvals, Edit requests (flag), Miles (flag). `TimesheetController`; CSV `GET api/time/timesheets/export` (days or entries, 10,000 row cap). Sidebar Reports > Timesheets |
| Tech utilization (O02) | **Exists, extended** | `GET api/reports/tech-utilization` (`app/Dashboard/Reports/TechUtilization.php`): available, booked, worked, utilization %. New: billable and non-billable split (data already in timesheet totals) |
| Open tickets by age (O03) | **Exists, extended** | `GET api/reports/ticket-aging` (`TicketAging.php`): counts for 0-7, 8-14, 15-30, 31+. New: the ticket list |
| Inspections due and overdue (O04) | **Exists, extended** | `GET api/reports/inspections-due` (`InspectionsDue.php`): plans in window or overdue, fee. New: by-site table and chart |
| Monitoring MRR | **Exists, folded into B03** | `GET api/reports/mrr` (`MrrReport.php`): sum of live agreement rates |
| Miles (O08) | **Exists as a tab, extended** | Time page Miles tab, `api/time/miles/*`, `tech_trips` (flag `time.miles.enabled`) |
| Edit requests (O09) | **Partly exists** | Time page Edit requests tab; `time_entries.edited*` columns. Audit report is new |
| Everything else | **New** | Profitability (R01a-e), Technician performance (R02a-d), B01, B02, B04 to B10, O05, O06, O07 |

Also found, not reports: Admin activity log CSV (`api/activity/export`), CSV import/export per Settings section, Compatibility export. No PDF export and no scheduled email exist for any report.

All four API reports and the old Timesheets entry are kept. Merges (as asked): job profitability goes into **Profitability**; AR aging and unbilled work go into **Cash and AR**; MRR, agreements renewing 30/60/90 and churn go into **Recurring revenue**; quote pipeline and win rate go into **Sales pipeline forecast**.

Sidebar (decided): Reports becomes one link to the home (it is a group with one child today). Timesheets moves to a tile and a Favorite.

## How the Reports area works
- **Home**: Favorites row (star), a Profitability feature card, then groups (the Technician performance tile sits in Business): Business, Time and people, Jobs and tickets, Inspections and compliance. Each tile has an icon, name, one line and one live number. Search is not needed for 25 tiles.
- **Date range**: one picker on the home, saved for the session. It carries into every report as the default; each report can change it. Point-in-time reports (open tickets by age, AR aging, backlog, inspections due) show **As of today** instead.
- **Every report screen**: arrow-only back, title, Example data badge, star, filters bar (date range first), Schedule email, Export CSV, Export PDF, KPIs, chart where useful, table, footer note. Rows with a chevron drill down to the ticket, quote, invoice or person.
- **Export CSV**: current filters, one row per table row (some reports offer a second level, for example one row per day). Cap 10,000 rows with the same message Timesheets uses today. **Export PDF**: title, filters, date, KPIs, chart and the first 200 rows.
- **Schedule email**: modal with report, recipients (company users only, decided; no typed outside emails), how often (daily, weekly, monthly), day and time, dates in each email (a rolling range such as Last 4 weeks), attach CSV, PDF or both. Shows the next send time. Admin and Manager only. Needs new data (see below).
- **Time display**: hours follow the company Time display format (display-only, set in Settings > Scheduling and time). The mockups use quarter hours, 2.50. Money is whole dollars or cents as the column needs.
- **States for every report**: *Loading*: filters and header stay, KPI cards and table rows show gray placeholder bars. *Empty*: a card in place of the table, "No results for these filters", a **Clear filters** button, and the date range echoed. *Error*: a banner with the plain message, **Try again**, and the request id; export buttons stay disabled. *Too many rows for export*: the existing 10,000-row message. *Feature off* (miles, by-ticket): the tile is hidden.

## Roles
Admin and Manager see everything. Office sees the Time and people, Jobs and tickets and Inspections reports (same as the Time page today: everyone's time). Money reports (Profitability, all Business, deficiency value, inspection fees) need the agreements page, the same rule `AgreementPresenter::canSeeMoney` uses today; without it money fields are absent, not zero. Sales sees their own rows in Sales pipeline and Upsell. A tech sees only their own row in Timesheets, Utilization and Miles (as the board scope works today) and no Business reports. Pay and cost rates are Admin only.

Decided: Profitability and all Business reports, including Technician performance, are Admin and Manager only; Sales sees only their own rows (Upsell, Sales pipeline). Each tech has their own cost rate, and only Admin sees it. In Technician performance, anything that would reveal one tech's rate (labor cost, gross profit, margin, profit per job, labor per job and cost vs average in dollars) shows to Admin only (in the mock: an "Admin only" lock chip on the Profit by tech and Labor cost per job cards, a lock on the labor cost column and on the one-tech gross profit KPI); for a Manager those columns and cards are absent; a Manager sees revenue, parts, jobs, time vs average, time score and the Productivity score. Company-level labor totals in Profitability mix many techs and stay visible to Managers.

## Report specs
Source column: **exists** = table and column found on main; **new** = needs new data.

### Profitability (R01a to R01e), group Profitability, Admin and Manager
Purpose: where the company makes its money. Columns throughout: revenue, labor cost, parts cost, gross profit, margin %, drill-down to tickets and quotes. Filters: date range, customer type, tech, site.
- **R01a Overview**: KPIs (revenue, labor, parts, gross profit, margin); stacked bars by system type (fire alarm, sprinkler, security/intrusion, access control, CCTV, monitoring, other) and by work type (service call, inspection, maintenance agreement, new installation, upsell/add-on); heat map system type x work type (margin % and gross profit, five bands); ranked list most to least profitable.
- **R01b Service rate check**: per labor rate tier: rate, billed hours, paid hours (billed, unbilled, travel, callbacks), effective billed $/hr (billed labor $ / all paid hours), true cost $/hr (wage + burden), margin $/hr and %, rate needed for the target margin, flag (Healthy, Raise rate, Below cost). Target margin is editable (30% in the mock).
- **R01c Upsell**: upsell revenue, margin and win rate by tech (quick quotes, deficiency quotes) and by salesperson (sale credit).
- **R01d Commission planner**: for each sale type, average sale, labor, parts, margin left, margin %. A target-margin slider gives max commission % of sale and max flat $ per sale. One panel for field tech sales, one for salesperson sales. It is a ceiling, not a plan.
- **R01e Drill-down**: tickets and quotes behind one cell (example: fire alarm, upsell and add-on).
- Export: CSV per screen. Schedule: any screen.

### Technician performance and profitability (R02a to R02d, P04), group Business, Admin and Manager only
Purpose: what each tech earns the company, and whether their jobs take longer or cost more than the company average for the same kind of job. Filters: date range, tech, work type, system type. Tabs: Overview, Time and cost vs average, One tech.
- **R02a Overview** (also R02d dark, P04 iPad): KPIs (tech revenue, tech gross profit and margin, time vs company average, cost vs average, minimum sample). Profit by tech, ranked by gross profit: jobs, revenue, labor cost (own cost rate, lock icon, Admin only), parts, gross profit, margin, profit per job, total row. Time and productivity table: jobs compared (of all jobs), time vs average (% faster or slower), time score, band, cost vs average ($), Productivity group score and its chip. Bars for time vs average and gross profit.
- **R02b Time and cost vs average**: heat map, job type (work type x system type, for example Fire alarm annual inspection, Sprinkler service call) by tech. Each cell shows % faster or slower than the company average hours for that job type and the job count. Cells under the minimum sample are gray ("3 jobs, Too few") and left out. Bottom row: each tech's time vs average and time score. Then labor cost per job vs company average by job type (hours vs average, company avg hours, labor per job, company avg, $ over or under per job, impact), with the total impact for the period, and total impact by tech.
- **R02c One tech** (Marcus Bell in the mock): breadcrumb, KPIs, jobs by type vs average (his avg hours, company avg, difference, labor per job, impact, band; small samples marked "Not counted"), hours over company average every two weeks against the 105% target, the r4 Productivity group panel, and outlier jobs (over 150% or under 50% of the average) with the closeout note.
- **Like-for-like rule**: compare a tech only with the company average for the same work type and system type. Company average = all techs over the last 12 months, stored per job type and refreshed monthly. Time vs average for a tech = their hours on eligible job types divided by the company-average hours for those same jobs (weighted by job count).
- **Minimum sample**: a tech needs at least 5 jobs of a job type in the range for it to count (Settings, default 5). The threshold shows in the KPI row, in the legend and on each gray cell.
- **Time score** (new metric, 0 to 100): 100 at 90% of the average or faster, minus 2 points for each 1% slower; the 105% target scores 70. Bands use the r4 chip names: **Ahead** (90% or less), **On target** (105% or less), **Over target** (over 105%). The 105% cap is the same as the r4 Productivity metric Hours vs quoted ("Target 105% or less").
- **Cost vs average**: labor per job = the tech's hours x their own cost rate; company average = average hours x company average cost rate ($63.24 in the mock, the blended true cost from R01b). Impact = (labor per job minus company average) x jobs. Positive means over average. A faster tech with a higher rate can still be over.
- **Productivity group, reused from approved tech ratings r4** (`/workspace/vt-mockups-ratings/r4/data.py` GROUPS and GPTS, `index.html` Productivity panel): same four metric names, targets and points: Completed tickets (weighted), target 40 points, worth 30; Hours vs quoted, target 105% or less, worth 25; Billable time, target 75%, worth 25; Same-day closeout, target 90%, worth 20. Group score out of 100; Productivity counts 20% of the r4 overall. Same chips (Ahead, On target, Just under, Over target) and the same rolling 90 days. The time score is shown next to it and is not part of the r4 score.
- Figures tie to other screens: revenue $362,200 and the per-tech revenue, labor and parts match B08; labor $148,600 matches Profitability; 412 jobs closed matches O05.
- Export CSV and PDF, Schedule email (company users) as every report.

### Business, group Business, Admin and Manager
| # | Report | KPIs and columns | Data source |
|---|---|---|---|
| B01 | Owner dashboard | 12 tiles with 11-month sparklines, each linking to its report; needs-attention list; revenue and gross profit by month | Rolls up the other reports. Exists once they exist |
| B02 | Revenue trend and forecast | KPIs: range revenue, YTD vs last year, next 3 months, recurring share, forecast range. Billed months table; forecast build (recurring, scheduled backlog, weighted pipeline, run-rate) | `invoices.issued_at`, `total`, `labor_total`, `parts_total` **exists**; last-year comparison needs 2025 invoices imported; pipeline weights **new** |
| B03 | Recurring revenue | MRR, ARR, net new, gross churn, renewals next 90 days; MRR by month; movement (new, rate increase, downgrade, cancelled); renewals 30/60/90; next to renew | `agreements.rate`, `status`, `end_date`, `auto_renew`, `cancel_requested_on`, `cancel_effective_on`, `cancel_reason`, `renewal_count`, `agreement_rate_history` **exist**. MRR by month needs a monthly snapshot or rebuilding from rate history |
| B04 | Customer profitability and concentration | Top 10 share, largest customer, customers billed, margin; ranked table with revenue, labor, parts, GP, margin, share, cumulative | Same inputs as Profitability by `customer_id` **exists**; `customers.type` **exists** |
| B05 | Cash and AR | AR, over 60 days, DSO, collected, unbilled; aging buckets; billed vs collected by month; AR by customer; unbilled completed work | `invoices.status`, `balance_due`, `issued_at`, `terms`; `payments.paid_at`, `amount` **exist**. Due date is not stored (derive from `terms`). Unbilled: `tickets.completed_at` with no invoice **exists**; "sent for billing by a tech" (Bill customer) **new** |
| B06 | Backlog, sold not done | Backlog $, not scheduled, weeks of work, age; by status and system type; job list | Accepted `quotes` (`accepted_at`, `ticket_id`, `total`) and visits **exist**; remaining value after partial billing needs milestone data (`pay_term_milestones` is jsonb); weeks of work needs capacity (`Capacity`) **exists** |
| B07 | Sales pipeline forecast | Open pipeline, weighted, win rate 90 days, days to close; by stage; by owner (tech and sales credit); largest open items | `quotes.status`, `total`, `owned_by_user_id`, `sent_at`, `accepted_at`, `declined_at`, `opportunities.stage`, `estimated_value`, `owned_by_user_id`, `sale_credits` **exist**; **stage probability is missing** |
| B08 | Revenue and gross profit per tech (overlaps R02a, see open questions) | Revenue, labor, parts, GP, margin, revenue and profit per paid hour; "not tied to a tech" row | Time entries by ticket **exist** (`time_entries`, by-ticket view); attribution rule (share of billed time) **new**; cost rate **missing** |
| B09 | Labor and overtime cost % of revenue | Labor %, labor cost, overtime hours, overtime cost, premium; by month; by tech | Hours **exist**; overtime rule **missing**; cost rate **missing** |
| B10 | Customer retention and lost accounts | 12-month retention, accounts lost, revenue lost, MRR lost, at risk; retention by quarter; reasons; lost and at-risk tables | `agreements.status`, `cancel_reason`, `cancel_effective_on` **exist**; customer-level lost date and reason **missing**; `opportunities.lost_reason` **exists** (for quotes, not customers) |

Export and schedule: CSV and PDF on every Business report; B01 exports as PDF only (a one-page summary) and is the best one to schedule weekly.

### Operational, groups Time and people, Jobs and tickets, Inspections and compliance
| # | Report | Purpose, filters, columns | Data source | Role |
|---|---|---|---|---|
| O01 | Timesheets (existing) | Hours by person: total, billable, no charge, do not bill, travel, office, overtime, gaps, approval. Filters: dates, person, type, status, customer | `time_entries`, `time_approvals`, `TimesheetController` **exist** | Admin, Manager, Office all; others own |
| O02 | Tech utilization | Available, booked, worked, billable, non-billable, travel, three % columns. Filters: dates, tech, include | `TechUtilization` **exists**; billable split from `Timesheets` totals **exists** | Board scope |
| O03 | Open tickets by age | Buckets, status, oldest list. Filters: type, board, tech | `TicketAging`, `tickets.opened_at`, `status_group` **exist** | Dashboard page |
| O04 | Inspections due and overdue | KPIs, by due month, by type, by site table. Filters: type, state, site | `InspectionsDue`, `inspection_plans`, `agreement_inspections` **exist** | Fee needs agreements page |
| O05 | First-time fix rate and callbacks | FTF %, callbacks, callback hours, visits per ticket; by week; by tech; recent callbacks | Visits per ticket **exist** (`visits`); callback link or rule and cause **new** | Admin, Manager |
| O06 | Open inspection deficiencies | Open, high severity, quoted not accepted, value, age; by severity, system; list | `deficiencies` (`severity`, `status` open/quoted/resolved, `quote_id`, `qty`) **exist** | Tickets page |
| O07 | Timesheet exceptions | Missed clock-outs, gaps over 30 min, days over 12 hrs, entries without a ticket; list with Fix | Gap logic (`GaplessTotals`, `Timesheets`) **exists**; the exception list and thresholds **new** | Admin, Manager, Office |
| O08 | Travel time and miles | Trips, miles, edited, drive hrs, miles per trip, reimbursable; corrected trips | `tech_trips`, `tech_trip_history`, `visits.drive_minutes`, travel entries **exist**; mileage rate setting **new** | Admin, Manager; tech own |
| O09 | Time edits audit | Edits by reason, list with before, after, change, edited by | `time_entries.edited`, `edited_at`, `edited_by_user_id`, `edit_reason` **exist**; before and after values **missing** unless the activity log keeps them | Admin, Manager |

## Profitability inputs: exist vs missing
| Input | Status | Where on main 5bf61a6f |
|---|---|---|
| Per-tech cost rate or burden | **Missing per tech.** Only company-wide: `overhead_settings.labor_cost_per_hour` (migration 2026_11_18_210000) and `quick_quote_settings.labor_cost_per_hour`, default 50 (2026_11_08_193000). `users` has no wage or burden column. **Planned (decided):** each tech has their own cost rate, Admin only | Needs a cost rate (and burden %) per user with effective dates, Admin only |
| Part cost vs sell price | **Exists, with gaps.** Cost: `ticket_parts_used.cost` (unit cost snapshot) and `qty`; `catalog_parts.cost` (nullable); `quote_lines.unit_cost`, `markup_pct`, `unit_price`. Sell: `invoice_lines.unit_price`, `amount` with `kind = parts` and `catalog_part_id` | `ticket_parts_used` has no sell price (sell comes from the invoice line). Parts with null catalog cost show as zero cost |
| System type on tickets and quotes | **Missing as a field. Planned (decided):** a real system type field on tickets and quotes now. `tickets.trade` and `quotes.trade` are strings (Fire, Intrusion, Video, Access) and cannot split fire alarm from sprinkler. `ticket_systems` links a ticket to systems (migration 2026_11_21_070000); `systems.trade` is a string. `system_types` (key, label, trade; 2026_11_26_100000) exists but only quote kits, SOW templates and catalog parts use it. `invoice_lines.system` is free text. Also `time_entries.system` and `tasks.system` (fire, intrusion, access, video, other) exist; they cannot split fire alarm from sprinkler either | Needs `system_type_id` on tickets and quotes, or a rule through `ticket_systems`. The seven buckets in the mock come from `system_types` plus Monitoring and Other |
| Work type | **Partly.** `tickets.type` (Inspection, Install, Meeting, Office, Remote, Sales, Service, Task; `TicketCatalog::TYPES`), `task_types.kind` (Inspection, Service, Install), `invoices.source` (ticket or agreement_recurring) for maintenance agreements, `quotes.source` (office, tech_quick, deficiency) | **No upsell flag. Planned (decided):** a real upsell field on tickets and quotes now. Until then upsell is inferred: quotes with `source` tech_quick or deficiency, and `opportunity_conversions.kind = change_order`. Needs an explicit work type on ticket and quote |
| Target margin and commission defaults | **Missing. Planned (decided):** 30% target margin, 30% tech and 20% salesperson commission as editable Settings defaults | New Settings fields |
| Sales credit | **Exists.** `sale_credits` (`quote_id`, `user_id`, `credited_at`, `parts_total`, `labor_total`, `tax`, `total`, `reversed_at`); `quotes.owned_by_user_id`; `opportunities.owned_by_user_id` | Commission plan itself (rates, caps, who is paid) is **missing** |
| Labor rate tier | **Exists.** `rate_tiers` (name, rate), `invoices.rate_tier`, `quotes.rate_tier_id` and `rate_tier_label` | Billed hours by tier come from invoice labor lines (`kind = labor`, `hours`, `rate`) |
| Unbilled, travel and callback hours | Travel **exists** (`time_entries.kind = travel`, `visits.drive_minutes`). Unbilled time **exists** (`time_entries` billing: Billable, No Charge, Do Not Bill). Callbacks **missing** | Callback link needed (also for O05) |

## Business inputs: exist vs missing
| Input | Status | Where on main 5bf61a6f |
|---|---|---|
| Monitoring contracts and MRR | **Exists.** Monitoring MRR is an agreement of type Monitoring: `agreements.rate` (monthly), `cost` (monthly station and cell cost), `type`, `services`. `monitoring_accounts` holds station, account number and status but **no price** | MRR by month is not stored; rebuild from `agreement_rate_history` or add a monthly snapshot |
| Agreement renewal dates | **Exists.** `agreements.end_date`, `auto_renew`, `notice_days`, `renew_months`, `renewal_count`, `last_renewed_on`, `escalation_*`, `next_escalation_on` | 30/60/90 buckets computed on read |
| Agreement churn | **Exists.** `status` (Cancelling, Expired), `cancel_requested_on`, `cancel_effective_on`, `cancel_reason` (free text) | Reason is free text; a pick list would report better |
| Quote probability | **Missing. Planned (decided):** probability by stage in Settings, with a per-quote override. `quotes.status` (draft, pending_approval, sent, accepted, declined, void) and `opportunities.stage` (open, quoting, won, lost) exist; no probability or expected close date | Needs stage probabilities (a Settings table) and an expected close date on quotes and opportunities |
| Payments and AR dates | **Mostly exists.** `invoices.issued_at`, `status` (draft, open, paid, void, overdue), `balance_due`, `amount_paid`, `terms`; `payments.paid_at`, `amount`, `method` | **No due date column.** Derive from `terms`, or add `due_on` |
| Unbilled completed work | **Exists in part.** `tickets.completed_at`, `tickets.billed_hours`, `invoices.ticket_id` (one non-void ticket invoice per ticket) | "Sent for billing by a tech" (Bill customer) is **new**; no field yet |
| Overtime rules | **Missing.** No overtime fields on users, time entries or settings; `Timesheets` counts hours only | Needs an overtime rule (hours over 40 a week, daily, multiplier) per company, and a per-tech exempt flag |
| Lost-account reason | **Partly.** `agreements.cancel_reason` and `opportunities.lost_reason` exist; customers have no status, lost date or reason | Needs `customers.lost_on` and `lost_reason`, or derive from agreements |
| Customer type | **Exists.** `customers.type` (free text), `customers.since` (year) | Concentration and retention filters |
| Backlog capacity | **Exists.** `Capacity` (shift minutes per tech per day) and `visits` | Weeks of work = remaining labor hours / weekly capacity |
| Favorites and scheduled emails | **Missing.** Decided: scheduled emails go to company users only | A per-user favorites table; a `report_schedules` table (report, filters, recipients, frequency, format, next run) and a queue job; a PDF renderer |

## Technician performance inputs: exist vs missing
Checked read-only on main 5bf61a6f (`git archive`, no writes).
| Input | Status | Where on main 5bf61a6f |
|---|---|---|
| Job duration source | **Exists, pick one.** Three candidates: (1) **on-site time**: `time_entries` with `kind = work` and `ticket_id` / `visit_id`, `started_at`, `ended_at` (migration 2026_11_04_000600); `LeaveByScanner` already treats a work entry with a ticket as on-site time. (2) **clock**: `tech_days.started_at`, `ended_at`, `break_ms` (whole day, not per job). (3) **task time**: `tasks.logged_ms`, `est_hours`, `running`. Scheduled length is on `visits.starts_at` / `ends_at` with `over_minutes`, not actual time | Mock uses (1), work entries per visit, summed per ticket. Clock is too coarse; task time misses work not logged to a task |
| Work type | **Partly.** `tickets.type` (Inspection, Install, Service, ...), `time_entries.work_type` (`TimeCatalog::WORK_TYPES`: Inspection, Install, Service, Onsite, After Hours, ...), `task_types.kind` (Service, Inspection, Install). No "annual" vs "quarterly" inspection split except through `task_types.name` | Job type key = ticket type plus task type name, or the planned work type field |
| System type | **Missing as a fine field; planned.** `time_entries.system` and `tasks.system` are fire, intrusion, access, video, other; `ticket_systems` links tickets to systems; `system_types` is used only by quote kits | Needs the planned system type on tickets (decided) |
| Per-tech cost rate | **Missing; planned** (Admin only, decided) | Cost vs average and labor cost need it |
| Historic baseline storage | **Missing.** Nothing stores average hours per job type. `task_types.default_minutes` and `override_minutes` are estimates, not history; `CallTime` sums those estimates | Needs a `job_type_baselines` table (job type, average hours, job count, window, refreshed at), filled monthly, or computed on read |
| Minimum sample setting | **Missing.** No setting exists | A company setting, default 5 jobs |
| Productivity metrics (r4) | **Partly.** Hours vs quoted: `tickets.est_hours`, `visits.est_hours` plus work entries **exist**. Billable time: `time_entries.billable` **exists**. Same-day closeout: `tickets.completed_at` vs last visit **exists**. Completed tickets (weighted): weights **missing** | Weights per job type are new (same need as r4) |
| Outlier note | **Exists.** Closeout notes (`TaskNotes`, guided notes) | Outlier thresholds 150% and 50% are new constants |

## Later candidates (not mocked)
- **Time edits by person** (trend): shows who edits most; add to O09 once edit history exists.
- **Parts margin by catalog item**: finds parts sold under markup; needs part cost on every line.
- **Truck stock value and turns**: stock is behind a flag; wait until stock is live.
- **Warranty and no-charge work**: how much work is covered; uses `tickets.covered`.
- **Agreement profitability**: MRR less visits and monitoring cost per agreement; needs cost rate first.
- **Quote turnaround**: hours from request to quote sent; uses `quotes.sent_at`.
- **Customer portal activity**: requests and reports viewed; low value for the owner.

## Checks (src/check.json)
Run on all 36 screens at their real size with Chrome: no emoji, no horizontal overflow (also checks charts fit their cards), no text under 11px (also SVG text), no truncated text, no console errors, text contrast 4.5:1 (3:1 for large text), in light and dark. Result: **0 issues, 0 errors**. Charts are inline SVG and use the same tokens as the dark palette.

## Decided
1. Each tech has their own cost rate, Admin only (Teejay).
2. Add real system type and upsell fields to tickets and quotes now (Teejay).
3. Reports becomes one sidebar link to the home; Timesheets is a tile.
4. Profitability and Business reports are Admin and Manager only; Sales sees only their own rows.
5. The 30% target margin and the 30% tech and 20% salesperson commission are editable Settings defaults.
6. Quote probability is set by stage in Settings, with a per-quote override.
7. Scheduled emails go to company users only.

## Open questions (new, from R02)
1. B08 (revenue and profit per tech) now repeats the R02a profit table. Fold B08 into R02?
2. Job duration source: on-site work entries per visit (mocked), clock, or task time?
3. Manager view: hide every dollar that reveals a tech's rate (mocked), or let Managers see gross profit per tech?
4. Time score: keep it outside the r4 score (mocked), or let it replace Hours vs quoted in r4 Productivity?
5. Company baseline: last 12 months, refreshed monthly (mocked)? And is 5 jobs the right minimum sample?
