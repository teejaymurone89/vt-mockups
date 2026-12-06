# VeraTracks office Settings and Admin redesign (SETTINGS-NAV-T01)

Static mockups. Example data only (Northgate Fire & Security). Nothing is built, hosted or sent.
Source in `src/` (`ui.py` shared CSS and components, `screens.py` round 1 screens and the screen list, `screens2.py` round 2 Settings pages, `admin.py` Admin pages, `shoot.py` renders PNGs and runs the checks, `board.py` the overview). Rebuild: `cd src && python3 screens.py && python3 shoot.py && python3 board.py`.

Based on office repo `main` at 5bf61a6f (Dec 6, 9:14 AM PT), read-only (no repo writes). Styling from `vt-mockup.css` tokens (navy #395064 sidebar, white top bar, #24394B primary, #E7EDF0 page, terracotta/peach accents) and the real dark palette from `vt-shell.css` (#17222c page, #21303d cards, #31475a borders). Icons are Lucide, the same set the app uses.

## Screens
| File | What |
|---|---|
| 00-overview-board | All screens on one board |
| 01 | Settings home: 9 tiles |
| 02 | Scheduling and time, Time display format open |
| 03 | Tables and lists, ticket types table (one row editing, add row) |
| 04 | Billing and quotes, rate tiers table (one row editing, add row) |
| 05 | Search results for "clock" |
| 06 / 07 | Home and Scheduling and time in dark mode |
| 08 / 09 / 10 | iPad portrait: home, Scheduling and time, Tables and lists |
| 11 | Company and branding |
| 12 | Customers and sites |
| 13 | Integrations (QuickBooks, Google Maps, D-Tools, text messages, CSV) |
| 14 | Notifications and alert tones |
| 15 | My account |
| 16 | Notifications in dark mode (the round 2 dark sample) |
| 17 / 18 / 19 | iPad: Company and branding, Integrations, Notifications |
| 20 | Scheduling and time as a view-only role (Office) |
| 21 | Integrations with the D-Tools parts catalog mapping open |
| admin-00 / admin-00b | Admin tile home, desktop and iPad |
| admin-01 to admin-04 | Admin: Users, Roles and permissions, Audit log, Time approvals (flat pages, arrow back to Admin home) |
| admin-09 | Deactivate user confirm dialog |
| admin-05 / admin-06 | Admin: Edit user and Invite user dialogs |
| admin-07 / admin-08 | iPad Admin: Users, Roles and permissions |

## How it works
- **Home**: one tile per area (icon, name, one-line description). Search box on top, no helper text under it. Desktop is 3 columns, iPad 2.
- **Area page**: arrow-only back button, title, one line of subtitle, a compact search box on the right. Below is a flat stack of cards. Each card is a plain-language name, one line of explanation, and the control on the right. No tabs, no side menu, no nested pages.
- **Controls**: toggle saves on tap (toast "Saved"). Picker opens a menu and saves on choose. Edit opens that card in place (the card grows, with Cancel and Save). Segmented control is for 2 to 3 choices.
- **Tables**: grip handle drags to reorder, pencil edits the row in place (Save is the check, Cancel is X), archive removes it from pick lists but keeps history, the bottom row adds. Rows in use cannot be deleted, only archived.
- **Tables and lists page**: ticket types is open as a full table. The other lists show as compact cards (count, first values). Edit list opens that table in place on the same page. Labor rate tiers shows there as a link card that opens Billing and quotes.
- **Search**: the box on home and on every area page. Matches setting names, the words inside a card, and everyday synonyms. A result shows the area, the explanation, the current value and a `matched: ...` cue. Tapping a result opens the area page scrolled to that card, highlighted for 2 seconds.

## Area pages (cards and controls)
(New) = not in the app today. Everything else exists today under the old menu name in brackets.

**Company and branding** (drawn in 11, 17)
- Company details: Edit (name, address, phone, time zone).
- Which branding to use: two selectable cards with a live mini-app preview, VeraTracks default (system, read only) or the company profile. Choosing sets which one is in use. The default card cannot be edited.
- Logos (light and dark): two upload tiles, each with a preview on its own background, file name and size, and Replace. The light logo is for white screens and PDFs, the dark one for the sidebar and dark mode. (The app has one in-app logo today, so two logos is New.)
- App icon and favicon: previews at 512, 192, 180 px and favicon size, Replace icons (PNG, SVG, WebP, ICO for the favicon, 2 MB each, as today).
- Brand colors: five swatches (Primary / navy, Accent / terracotta, Icon V / peach, Support / mist, Icon label / white) with hex, Edit colors.
- Save draft saves without changing what is live. Use company branding makes the company profile live.
- ID numbers (admin, flag): Edit. Features: toggles. Tech sign-in (admin, flag): toggle. About and updates: version, read only.

**Users and roles** (approved: stays in Admin)
- No Settings page. The tile shows an arrow-up-right icon and "Opens in Admin" and links to Admin, Users. People, roles and permissions are built in Admin (see the Admin section).
- Tech sign-in (admin, flag) moved to a card on Company and branding.

**Scheduling and time** [Scheduling rules, Office activities] (drawn in 02, 07, 09)
- Time display format (New): see below.
- Round time for billing (New): picker (up to the next 15 minutes, nearest 15, nearest 6, exact). Separate from the display format.
- Business hours: Edit (hours per day, lunch).
- Week starts on, Default visit length, Overtime starts after, Minimum billable time: pickers.
- Count travel time on timesheets, Clock-out reminder, Require location to clock in (New): toggles.
- Office activities: count, Open in Tables and lists.

**Billing and quotes** [Labor rates, Know your overhead, Part pricing, Payment terms, Tax, Quote method, Purchasing] (drawn in 04)
- Labor rate tiers: table (Tier, $/hr, When it applies, Account tier, On). Add rate tier, edit, reorder, archive.
- Which rate applies: Edit rules (ordered rules by customer type and trade).
- Part markup: value and Edit. Default payment terms: picker. Sales tax: current rate and Manage tax rates.
- Quote method: segmented (build in app, upload spreadsheet). Quotes expire after: picker (New).
- Know your overhead: toggle. Purchasing: default supplier and PO terms, Edit (not available yet today).

**Customers and sites** [mostly New, gathered from customer form options] (drawn in 12)
- Customer types and contact roles: link card, Open in Tables and lists (the lists live there).
- Default customer type: picker.
- Default inspection schedule: picker (Monthly, Quarterly, Annually).
- Find site coordinates automatically: toggle (uses the Maps key from Integrations).
- Warn about duplicate customers: toggle. Require a billing contact: toggle.

**Integrations** [Integrations, Maps, CSV import] (drawn in 13, 18)
- QuickBooks Online: Connected chip, last sync, Sync now, Disconnect.
- Google Maps: key ending (never the full key), Test, Replace key (admin only).
- D-Tools (New): Not connected chip, Connect D-Tools. Connecting asks for the D-Tools credentials, then product lists and project equipment can be pulled into Parts and Installed equipment.
- Text messages (New): provider picker, free to paid: Android phone gateway, Textbelt, Twilio, Telnyx, Plivo, Vonage, Bandwidth, ClickSend, Sinch. Each row has a one-line description and a relative cost tier chip (Free, Low, Medium, Higher). No prices are shown. Choosing a provider swaps the credential fields on the right:
  - Android phone gateway: gateway URL and access key. Textbelt: API key. Twilio: Account SID, Auth token, From number, optional Messaging Service SID. Telnyx: API key, messaging profile ID, From number. Plivo: Auth ID, Auth token, Sender number. Vonage: API key, API secret, From. Bandwidth: Account ID, Application ID, API user, API password, From number. ClickSend: Username, API key, Sender ID. Sinch: Service plan ID, API token, From number.
  - Send test text: a phone number field and a button. States: sending (button shows a spinner), delivered (green line, shown), failed (red line with the provider's reason and Try again).
  - A2P 10DLC note: a callout that US carriers require A2P 10DLC registration for business texting from a 10-digit number, that it is done in the provider's console, and that toll-free numbers are verified separately.
  - Save provider stores the credentials, which are hidden after saving. Cancel discards.
- Import and export: one row per record type (Customers, Sites, Contacts, Parts and catalog, Installed equipment) with last import, Template (downloads a CSV with the right columns), Import (opens the file picker, then a preview with errors before anything is saved), Export (downloads a CSV).

**Tables and lists** [Ticket types, Task types, Boards and statuses, Priorities, Work types and roles, Office activities, Checklists, Common parts, Kits, Monitoring stations] (drawn in 03, 10)
- Ticket types: table (Name, Default priority, Tickets using it, On).
- Compact cards for the other 11 lists (now including Customer types and Contact roles), plus the Labor rate tiers link. Edit list opens each as the same kind of table.

**Notifications** [Notifications, Email and SMS, alert wording] (drawn in 14, 16, 19)
- Email sending: from name and reply-to, verified chip, Edit.
- Send text messages to customers: toggle. Shows the provider chosen in Integrations.
- Visit reminders to customers: picker (1 day before, 2 hours before, off).
- Alerts to the office: toggles (new ticket, quote accepted, tech running late, payment received).
- Alert wording: Edit wording (email and text templates).
- Alert tones: one row per alert type (New work, Good news, Schedule changed, Cancelled, Urgent, Message, Lunch coming up, Lunch ending) with the current tone picker and a Play button. Opening a row (Urgent is shown open) lists its 5 tones as chips, each with its own play button. A playing tone shows level bars. The selected tone has a heavy outline. Reset to defaults and Save tones at the bottom. Tone names and the 8 types come from the 40-tone set in /workspace/vt-alert-tones (index.md). Company default for the office and tech apps.

**My account** [My profile, Password and 2FA, Appearance] (drawn in 15)
- Profile: avatar, name, email, phone, role. Edit profile.
- Password: last changed, Change password.
- Two-step sign-in: On chip, Recovery codes, Manage.
- Appearance: three preview cards, Light, Dark, Match my device. Selecting one applies it at once for you only.
- Sign out on other devices: button.

## Time display format (drawn open in 02, 07, 09)
Company-wide, new setting. **Display only**: it changes how time is written, never stored time or billing math. It applies to the office app and the tech app. Tenths and quarter hours are display rounding. Billing rounding is the separate Round time for billing card.
| Option | Example for 2 h 30 min |
|---|---|
| Hours and minutes | 2:30 |
| Decimal hours | 2.50 |
| Hours, minutes and seconds | 2:30:00 |
| Tenths or quarter hours | 2.5 (tenth, 6 min) or 2.50 (quarter, 15 min). Choosing it shows a Round display to switch |
| Total minutes | 150 min |

Plus a 12-hour (8:05 AM) or 24-hour (08:05) clock switch, and a live preview: one sentence and a three-row timesheet that rewrite as the options change. Save format applies it for everyone, Cancel closes without changes. The footer says it is display only and applies to the office and tech app.

## Search
- Index (all 9 areas) = setting name + words in its card + synonyms. Examples: Time display format is found by clock, 12 hour, 24 hour, hours format, decimal, minutes, timesheet format. Labor rate tiers by rates, hourly, price per hour, wage. Logo by branding, letterhead. Tax by sales tax, vat. Payment terms by net 30, due date.
- Results state (05): count line, one card per match, area chip, current value, `matched: ...` cue (an option name, or "the name"). The matched word is highlighted.
- Empty: "No settings match 'xyz'" with the 9 tiles still below, so nobody hits a dead end. Searching is instant, no loading state.

## States
- **Loading**: area pages show gray placeholder cards (title and control bars) in the same positions. Tables show 5 gray rows. Controls stay disabled until the page loads.
- **Empty list**: a table card shows "No ticket types yet" with one Add button.
- **Error**: a toggle or picker that fails to save goes back to its old value and shows a red line under the card, "Could not save. Try again." Page load failure shows one card with Try again.
- **No permission** (approved: Admin and Manager edit): other roles that can open Settings (Office today) see every card read-only, drawn in screen 20: a "View only" banner, dimmed pickers and toggles, no Edit buttons, and no open cards. Roles with no Settings access do not see the page.
- **Unsaved edit**: leaving a card open with changes asks "Discard changes?"

## Dark mode
Content area only, same as the app today. Sidebar and white top bar stay as they are. Text, icons, borders, toggles, selected states and the highlight were contrast-checked (see below).

## Checks (shoot.py, all 32 screens)
No emoji, no horizontal overflow, no text under 11px, no truncated text, no console errors, plus a text contrast check (4.5:1 normal text, 3:1 large). Results are in `src/check.json`.

## Admin pages (round 2, from office main 5bf61a6f, read only)
**Inventory today** (`routes/web.php` line 1037, `resources/js/pages/admin/index.tsx`, nav in `portal-nav.ts`): one sidebar link, Admin, opens `/admin/{tab}` with four tabs. Page access is `page:admin`: Admin edits, Manager views. Nothing else lives under Admin in the nav.
| Tab | What it has today | Mock |
|---|---|---|
| Users | Table: user, title and skills, role (editable select), phone, email, status (Active, Invited, Inactive), 2FA, Edit, Resend invite. "X of Y tech seats used" label, search, Invite user form. Edit user dialog: name, short name, initials, title, phone, role, color, field tech, skills. Flag-gated columns: Username (tech sign-in) and Truck (truck stock). | admin-01, 05, 06, 07 |
| Roles and permissions | Roles with users count, ticket board view and "logs office activity". "Page access by role" matrix of 10 pages (Dashboard, Sites, Customers, Contacts, Tickets, Tasks, Schedule, Agreements, Admin, Settings) by role, each a none, view or edit select. Temporary access grant hours (default 24). Roles: Admin, Manager, Office, Sales, Technician. Marketing and Purchasing appear when tech roles is on. | admin-02, 08 |
| Audit log | Table: when, who, customer, area, change, with search. The API also has filters and a 10,000 row CSV export that this tab does not show. | admin-03 |
| Approvals | Time approvals: user, day, state, total, note, Approve and Reject for submitted days. Counts of submitted, approved, rejected. | admin-04 |
API only today, no screen: deactivate and reactivate a user, a user's devices, tech devices and revoke all, role ability flags (view or edit others' quotes, approve quote edits, manage issues, logs office activity, build Quick Quotes in the tech app) and the tech screens a role sees.

**What the mocks change (same data, simpler look)**
- Users: title, phone and email fold under the name so the table is 5 columns instead of 9 or 10. iPad drops the title column too.
- Roles and permissions: a readable matrix. Each cell is a colored pill with an icon and word (Edit green, View blue, None gray), pages are grouped Work and Company, there is a legend, and Admin's own Admin cell shows a lock. Clicking a pill opens a small menu (None, View, Edit), shown open on Office and Settings. The ability flags get their own matrix with check marks instead of being hidden in the API.
- Round 3: the four tabs are gone. Admin opens on a tile home (admin-00) with one tile each for Users, Roles and permissions, Audit log and Approvals, each showing a status chip (user and seat count, role count, last change, days waiting). Each tile opens one flat page with an arrow-only back to the Admin home.
- Edit user shows Deactivate user, which uses the existing deactivate endpoint.
Not changed: who can see or edit. Admin edits, Manager views, everyone else has no Admin link.

**Admin states**
- Loading: gray rows. Empty search: "No users match" with Clear search. Error: one card, "Could not load users. Try again."
- Manager (view only): no Invite user, no Edit, role selects and matrix pills are static.
- Seats over the limit: the seats label turns red, as it does today.
- Last admin: the matrix will not let the last Admin lose Admin edit, and shows "At least one Admin must keep Admin access."

## What changed in round 2
- Users and roles tile now opens Admin (arrow-up-right icon, "Opens in Admin"). Screens 01, 06, 08 updated.
- Time format card says display only, office and tech. Added a separate Round time for billing card. Screens 02, 07, 09 updated and 20 added.
- Customer types and Contact roles lists added to Tables and lists. Screens 03 and 10 updated.
- New pages 11 to 19. New Admin pages admin-01 to admin-08. Overview board 00 regenerated for all 28 screens.
- Checks: all 28 screens pass, including the contrast check (the fixes were darker avatar colors and removing the logo file's title text).

## Assumptions to confirm
- Text provider cost tiers (Free, Low, Medium, Higher) are my relative estimates and are not verified. Replace them with verified labels before this is built.
- Provider credential field names are the usual ones for each service, not checked against current docs.
- Where Tech sign-in and ID numbers live now that Users and roles stays in Admin (I put them on Company and branding).

## Round 3 changes
- **Alert tones are a company default only.** The Alert tones card shows a "Company default only" chip instead of a toggle. The footer says everyone hears the same tones in the office and tech apps and there is no per-person tone setting. My account has no tone control. Screens 14, 16 and 19 updated. Spec: tones are set by Admin or Manager under Notifications and nowhere else.
- **Admin tile home, no tabs.** New `admin-00-admin-home.png` and `admin-00b-ipad-admin-home.png`. Redid admin-01 to admin-08 without the tab strip. Each page has an arrow-only back (to the Admin home), its own title and one line of subtitle. The URLs could stay `/admin/users`, `/admin/roles`, `/admin/audit` and `/admin/approvals`, with `/admin` becoming the tile home.
- **Cost chips are estimates.** Every provider chip reads "Free, estimate", "Medium, estimate" and so on. An "Estimate, verify before build" chip sits on the provider list header, and the footnote says the same. Screens 13 and 18.
- **Deactivate confirm.** Edit user keeps Deactivate user (admin-05). New `admin-09-deactivate-confirm.png` explains what happens: signed out everywhere, cannot sign in until reactivated, history kept under their name, frees a tech seat, open tickets stay assigned and need reassigning. It has Cancel and a red "Deactivate Jordan Reyes" button. After confirming, a toast "Jordan Reyes deactivated" appears, the row shows Inactive, and Edit user offers Reactivate user.
- **D-Tools.** On 13 and 18 the D-Tools card shows Not connected, "Requires D-Tools partner approval", the line "This company only, never shared", Set up mapping and Connect D-Tools. New `21-integrations-dtools-mapping.png` shows the card open with the parts catalog mapping:
  | D-Tools field | VeraTracks catalog field |
  |---|---|
  | Manufacturer | Manufacturer |
  | Part Number | Part number |
  | Model | Name |
  | Category | Trade (value map, e.g. Fire Alarm to Fire, Security to Intrusion) |
  | Unit Cost | Cost |
  | Unit Price | Price |
  | Supplier | Vendor |
  | Labor Hours | Skip, do not import |
  Each target is a picker (any catalog field, or Skip). Imported parts arrive as Pending review in the catalog, the review state that exists today. The page carries both labels, "Requires D-Tools partner approval" and "This company only, never shared" (the mapping and imported parts stay in this company's catalog). Connect stays unavailable until partner approval is in place. Save mapping and Cancel at the bottom. The D-Tools field names follow typical D-Tools product exports and need checking against the real API once approved.
- Board 00 regenerated (32 screens). Checks rerun on all 32: all pass.
