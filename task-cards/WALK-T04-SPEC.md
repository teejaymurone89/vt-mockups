# WALK-T04 — Task cards (build spec)

Revision of the WALK-T03 walkthrough redesign. Teejay approved the v4 clickable mockup ("Perfect, approved", 10:35 PM PT Dec 6, 2026).
Status: **spec for builders, nothing built.** Written read-only: no repo was changed, nothing was posted or messaged.

| | |
|---|---|
| Tech repo baseline | `main` at `b756c32be52f877f02103d63bdf8c1eb47d42341` |
| Office repo baseline | `main` at `5970dd4224cb8ae62ec608596222d23b10b1c64f` (includes #640 WALK-T03 W1 and #643) |
| Mockup (the visual and behavior source of truth) | `/workspace/vt-ref/task-cards-mockup/task-cards-mockup-v4.html`, sources in `v4src/`, shots `v4-01…v4-10.png` (zipped as `WALK-T04-mockups.zip`) |
| Seed source | `v4src/lib.js` (348 lines). Behavior source: `v4src/app.js` (536 lines) |

Paths below are relative to the repo named. "Tech" = the Expo app, "Office" = the Laravel app. Line numbers are at the baseline SHAs above.
Where this spec and the v4 mockup disagree about what a tech sees, **the mockup wins**. Where they disagree about data, **this spec wins**.

---

## 0. Rules every unit must keep

1. **Flags default off, flag off = main byte for byte** (section 6). Nothing about task cards reaches an EAS profile: `eas.json` must not gain a `GUIDED_TASK_CARDS` key (it today has only `EXPO_PUBLIC_TECH_GUIDED_NOTES_ENABLED` at line 127).
2. **Nothing for tenant 2.** No seed, no test data, no flag listing, no write. Staging test data is tenant **3** only. Tenant lists default to empty.
3. **No demo-seed, workflow or `.github` change, no IAM, no rollback** without its own go from Teejay. Production pushes, EAS builds and production flag changes need Teejay's go.
4. **Settings edit is Admin-only** (Teejay's rule: only Admins change company settings; Managers and Office are view-only). #640's Settings routes gate writes on `page:settings,edit`, which Admin **and Manager** hold (`app/Auth/Permissions/RoleCatalog.php`, `pages()`: Manager = edit on settings, Office = view). T04 does not copy that gate. See 3.9.
5. **Managers see no cost-based numbers.** The task-card library, units and history carry no cost, price, margin or hours-times-rate field. (Part replaced is a name and a quantity only.)
6. No cloud agents. No new third-party service. No new secret.
7. All SHAs in docs and PR text are the full 40 characters.

---

## 1. What exists today (grounding)

### 1.1 Tech app (`b756c32be52f877f02103d63bdf8c1eb47d42341`)

| Thing | Where | What T04 does with it |
|---|---|---|
| Guided Finish-task flow (8 steps: arrival, found, performed, verified, departure, follow-up, anything-else, photo) | `src/guidedNotes/ui/GuidedTaskFlow.tsx`, mounted by `src/guidedNotes/useGuidedTasks.tsx` (overlays, `GuidedTaskFlow` at line 244) from `app/ticket/[id].tsx` (flag `guidedNotesOn` at 310; `useGuidedTasks` at 540-543; `guided.overlays` at 1096; `guided.page` at 1312) | Under the T04 flag the task-card flow **replaces** it for the same tasks. Same mount points; flag off leaves them untouched. |
| UI parts, palette `G`, `Chip`, `Footer`, `Pill`, `TypeOrDictate` | `src/guidedNotes/ui/parts.tsx` | Reuse the palette and parts; do not restyle the app. |
| Theme tokens, Inter font | `src/theme/tokens.ts` (+ `src/theme/*`) | v4 is already drawn with these (see the two `v4-ref-*` comparison PNGs). No dark mode exists in the real app, so none in v4. |
| Save + push of a guided note | `src/guidedNotes/saves.ts`: meta key `guided_note_saves_v1:<scope>`, one entry per task, `flushGuidedSaves` queues `notes.add { ticket_id, type: 'Resolution', text, guided: { task_id, answers, edited? } }` only after every photo of that task is `attached` or `rejected` | Same shape for cards (new meta key, 4.4). Same photo-settled rule. |
| Closing a task's checklist steps before `tasks.complete` | `src/guidedNotes/closeSteps.ts` | Reuse unchanged on card save. |
| Phrase / question pulls | `src/guidedNotes/phraseStore.ts` (`guided_note_phrases_v1:<scope>`), `src/guidedNotes/questionStore.ts`; called at `src/sync/pullStore.ts:227` and `:230`; entity names in `src/sync/contract.ts` lines 58-76; these entities are named only in their own request and are never in `SYNC_ENTITIES` | New pull entities follow this exact pattern (4.1). |
| Flags | `src/guidedNotes/flag.ts` (`EXPO_PUBLIC_TECH_GUIDED_NOTES_ENABLED`), `src/guidedNotes/chipsFlag.ts` (`EXPO_PUBLIC_TECH_GUIDED_CHIPS_ENABLED`, capability header `X-Tech-Guided-Chips: 1` via `guidedChipsCapabilityHeaders()`), parse: on only for `1/true/yes/on`, static `process.env.EXPO_PUBLIC_*` | Same parse, same static access. |
| Push payload guard and pull allowlists | `src/db/sanitizer.ts`: `entityAllowlist` (line 462), `notes.add` guided keys (line 838), `POINT_FIELDS` (305), `DEVICE_FIELDS`, `ZONE_FIELDS`, `SYSTEM_FIELDS` (nested `devices`, `zones`, `points`) | New keys and entities must be added here, behind the flag, or the DB guard drops them. |
| Queue ordering, waiting on server ids | `src/sync/batchOrder.ts` (`dependsOnFailedBatch`: a row naming a failed row's client uuid waits), `src/sync/attachParent.ts` (`WAITING_ATTACH_PARENTS = ['tickets','task_checklist_items']`: a photo waits for its parent's server id) | T2 extends both for locally added tasks and units. |
| Local storage | `src/db/schema.ts`: `LOCAL_SCHEMA_VERSION = 7`, table creates are `CREATE TABLE IF NOT EXISTS` (a **new table needs no version bump**, see the `completion_drafts` comment at line 179) and `meta` key/value | Library in `meta`; units and history in two new tables (4.4). |
| Equipment screens | `src/systemInfo/equipmentRows.ts`, `src/systemInfo/EquipmentB.tsx`, `app/equipment/[ticketId]/[itemId].tsx` | Not changed. Task cards read the same pulled `systems.devices/zones/points`. |

### 1.2 Office app (`5970dd4224cb8ae62ec608596222d23b10b1c64f`)

| Thing | Where | What T04 does with it |
|---|---|---|
| #640 chip tables | migrations `2026_12_03_170000_create_guided_task_notes_tables.php` (`guided_note_phrases`, `task_guided_notes`, `ticket_notes.task_id`, photo columns) and `2026_12_06_100000_add_guided_chip_scopes.php` (`guided_note_phrases` + `ticket_type_id`, `inspection_code`, `note_text`, `marker`; new `guided_note_questions`; one-scope CHECK `num_nonnulls(task_type_id, ticket_type_id, inspection_code) <= 1`; `question_key` CHECK enumerates the 8 keys) | Not widened (3.1 says why). T04 reuses their **patterns**. |
| Scope lookup, seeds, flags, short-phrase rule | `app/TaskNotes/GuidedChips.php` (`enabled/tenantIds/enabledFor`, `CAPABILITY_HEADER = 'X-Tech-Guided-Chips'` at 78, `enabledForClient` 96, `hasWalkthrough` 108 with `NO_WALKTHROUGH_TYPES = ['meeting','office','sales','task']` at 42, `typeKey` 119, `BARE` at 51, `tooShort` 128), `GuidedChipLookup.php`, `GuidedChipSeeds.php`, command `app/Platform/Console/Commands/GuidedChipsSeedCommand.php` (`guided-chips:seed --tenant= --dry-run`, insert-only, JSON refusal codes) over `resources/guided-notes/walk-t03-chip-lists.json` | T04 gets the same flag shape, the same seed command shape and a seed JSON of its own. |
| Pull | `app/TaskNotes/GuidedNotePull.php`; entity constants in `app/TechSync/Pull/TechPull.php` (`GUIDED_NOTE_PHRASES`, `GUIDED_NOTE_QUESTIONS` at 120; flagged entities are registered in `GATED` (lines 186-188) and built at 582-589; a flagged-off entity named by a pull is answered 200 and listed in `meta.dropped_entities` with reason `unknown_entity`, as on main `896981e8`) | New entities register the same way. |
| Push | `app/TechSync/Push/TechPush.php`: op key tables (lines ~53-106), `GUIDED_KEYS = ['notes.add' => ['guided'], 'photos.attach' => ['role','caption']]` at 115, dispatch at 409-421 (`notes.add` → `NotePush`→`GuidedNotePush`; `systems/devices/zones/points .add/.update` → `EquipmentPush`) | New op `equipment_units.add`, new op `tasks.add`, new `guided.card` key on `notes.add`. |
| Guided note push and text | `app/TechSync/Push/GuidedNotePush.php` (validate, photo rule `photoRule()` at 224 using `task_types.photo_rule` auto/required/optional, `photosAttached`, one Resolution `ticket_note` per task **updated in place**, row in `task_guided_notes` unique `(tenant_id, task_id)`), `app/TaskNotes/GuidedAnswers.php` (`normalize` **rejects unknown keys**, so cards cannot ride in `answers`), `app/TaskNotes/GuidedNoteText.php` (the T03 `1) Upon arrival…  A) …  B) …  System left …` text) | Cards get their own record and renderer (3.7, 5). |
| Equipment (site systems) | `systems` (`site_id, trade, name, panel_*, serial, location, installed_on, …, client_uuid`), `devices` (`system_id, name, mfr, pn, qty, mode 'individual'|'count', location, serial, installed_on, warranties, client_uuid`; **a count-mode row is "14 × Photo smoke detector", it has no per-unit identity**), `zones` (`system_id, zone, label, type, client_uuid`), `points` (`system_id, point, address, type, device, location, zone, notes, client_uuid`), all in `database/migrations/2026_11_04_000200_create_customer_domain_tables.php`; client_uuid added by `2026_11_21_090000_add_tech_field_adds.php` (systems, devices) and `2026_11_24_090000_add_client_uuid_to_zones_and_points.php`; models `app/Models/{System,Device,Zone,Point}.php`; all `BelongsToTenant` with composite `(tenant_id, …)` FKs and RLS | The **unit link** (3.6) needs a per-unit identity. None of these four is one, so T04 adds `equipment_units` rather than bending them. |
| Equipment writes from the phone | `app/TechSync/Push/EquipmentPush.php` (`systems/devices/zones/points .add|.update`, scope `TechScope::siteIds()`, `client_uuid` replay check, `ClientUuidClash`, one `sites` activity line per write, behind `tech_sync.equipment_push.enabled` + `equipment_walk_push`) | `equipment_units.add` copies its rules (scope, replay, clash, activity line). |
| Equipment catalog | `app/Models/CatalogPart.php` (`manufacturer, part_number, name, category, trade, status, system_type_id, quick_quote_category, …`), `app/Models/SystemType.php` (`system_types`: per tenant, immutable `key`, `label`, ACTIVE/ARCHIVED), `devices` has `catalog_part_id` on writes (`EquipmentPush::DEVICE_FIELDS`) | Source for seeding device types from the catalog (3.4). |
| Tasks, ticket notes, types | `app/Models/Task.php` (no `client_uuid` today; `source` visit/office/setup; `task_type_id`), `app/Models/TaskType.php` (task templates; `photo_rule`, `ticket_type_id`), `app/Models/TicketNote.php`, `ticket_types` | Service type = the ticket's type; issue type = the task template (3.5). |
| Admin-only edit pattern in code | `app/Http/Controllers/Settings/AlertTemplateController.php:130` `abort_unless($user->catalogRole() === RoleCatalog::ADMIN, 403, 'Only Admins can change …')`; `CatalogPartWizardController.php:43` | Use this pattern. |
| Settings routes | `routes/web.php:804-815` (#640: `task-notes/phrases`, `walkthrough/*`, middleware `guided-notes` / `guided-chips`, `page:settings`, `page:settings,edit`); middleware aliases in `bootstrap/app.php` (`guided-chips` at ~168+) | New `task-cards` alias and route block. |
| Flags | `app/TechSync/TechSyncFlags.php` (`GUIDED_NOTES` 56, `GUIDED_CHIPS` 63), `config/tech_sync.php:203-225` (`guided_notes`, `guided_chips` with `tenant_ids` parser) | New `task_cards` block, same parser. |
| Tests | Pest 4 (`composer.json`), `tests/` | Pest feature + unit tests. Tech: Jest (`package.json` `test`, `typecheck`, `lint`). |

---

## 2. The flow (exactly v4)

One task per screen. Each task is a card with four steps — **Checked, Found, Fixed, Status** — answered on one scrolling screen (steps open in order and stay editable). The header reads `Task N of M` with the ticket and site under it and a progress row of M segments (`K of M tasks done`). The footer has **Back** and **Next task** (the last task: **Next: add or review**), with `Still needed: …` under it when blocked. After the last task: **Add task** (optional, repeatable) or **Review**; Review lists every task with an edit action and the full notes preview; **Complete job** finishes.

Every v4 tap target, option grid, sentence and validator is defined in `v4src/app.js` and `v4src/lib.js`. Builders port that logic 1:1 (T1 ports it to TypeScript; O1 ports the renderer to PHP; both run the same golden fixtures, section 5.4). The sections below are the acceptance criteria; PNG names are in `/workspace/vt-ref/task-cards-mockup/`.

### 2.1 Task state (per card)

`newTask()` in `v4src/app.js:10`: `sys` (system key), `svc` (service type), `issue`, `zone`, `device` (device type name, or `__new` + `newDevice` text), `unitId` / `prelinked` / `newUnit {zone, loc, locOther}`, `confirmed` (step 1), `cond|condOther`, `cause|causeOther`, `fix|fixOther`, `part`, `qty`, `verify`, `fixedAuto`, `status`, `reason|reasonOther`, `photos` (count), `d[0..3]` (Add-detail text per step), `added` (tech-added). T1 keeps this shape as a typed `TaskCardDraft`; it is persisted locally on every change (4.4) so an app kill never loses a half-done card.

### 2.2 Steps and gating (`stepDone`, `canCont`, `taskComplete`, `needs` at `app.js:74-102`)

| Step | Done when | Option source |
|---|---|---|
| 1 Checked | The tech has confirmed the task line (`confirmed`) and the optional detail is valid. For an added task, the system picker must also be answered (`taskComplete` requires `sys`). | task title, system, service/issue chips |
| 2 Found | A device type is chosen **and** a unit is linked (`hasUnit`: existing unit, or a new unit with a location) **and** a condition is chosen. Condition `Other` needs ≥3 meaningful words (`validText`). Condition `No issue found` (internal key `NONE`) is done without a cause. Any other condition also needs a cause; cause `Other` needs ≥3 words. | device type list, unit list, condition list, cause list (families, 3.5) |
| 3 Fixed | `fixedAuto` (set when condition was `No issue found`), or a fix **and** a verification are chosen. Fix `Other` needs ≥3 words. A fix starting `Replaced` also needs a part name (1+ meaningful word) and `qty ≥ 1`. | fix list (service overlay or family), verification list |
| 4 Status | A status is chosen. A **good** status (`GOOD` map: Working / restored, Passed, Installed & working, Maintenance complete) is done by itself. Any other status also needs a reason; reason `Other` needs ≥3 words. | status list per service type, `REASONS` |
| Photo | Required when the status is in `PHOTO_REQ` (Temporary fix, Needs parts, Needs quote, Failed, Deficiency noted) → `photoMissing` blocks the task. See 3.7 for how this combines with the template's `photo_rule`. | |
| Add detail (every step) | Optional (`+ Add detail (optional)` link opens a one-line box, placeholder `Short detail, e.g. unit dated 2009`). If typed it needs ≥2 meaningful words (`detailOk`), else the step is not done and the box shows `Add a few words, or leave it blank`. The text is appended as a sentence (5.2). | free text |

* Meaningful = not in the `BAD` list (`app.js:6`: yes, no, ok, okay, done, n/a, na, fixed, good, y, n, k, fine, none, checked) after trimming and removing trailing `.`/`!`. **Server-side the shared rule is `GuidedChips::tooShort` / `BARE`** (`app/TaskNotes/GuidedChips.php:51,128`, a superset of `BAD`). Both sides must apply the same list, so O1 exports one `bare_words` array in the library payload and T1 uses it instead of the hard-coded `BAD`.
* **Next task** enables when the current task is complete (`taskComplete`). **Back** is always available (first task: disabled, `v4-01`). Changing an earlier answer clears dependent later answers (`clearFound`, `clearFix` at `app.js:465-466`): changing the condition clears cause, fix and verify; changing the device clears the unit.
* `Still needed: Fixed, Status` comes from `needs(t)`: `System` (added task with no system), the step names in order, and `Photo` when missing.
* **Complete job** enables only when `allComplete()` (every task complete). An incomplete task shows red on Review with `Needs: <steps>` (`needs()`), and tapping it opens that task at its first open step (`firstOpen`).

### 2.3 Screens and acceptance criteria

Each criterion is testable by a Jest component test (T1) against the fixture. The screens are one scrolling card per task; done steps collapse to a one-line summary with `Edit`, steps not reached show `<Step> · waiting` (`taskScreen`, `app.js:316`).

**Common card chrome (every task screen)**
- Card header: number badge (check mark once complete), task title, `Added by tech` pill for tech-added tasks, `Task N` under it, and a small progress count.
- Badge row: `<System> · <Service type> · <Issue>` with an info icon, and `Wrong system? Change`. The badge opens the sheet **Where the options come from** (explains system on record for the site, the service type, the issue, and that the most likely answers are first). `Wrong system? Change` opens **Change system / service** (system grid + service grid); changing it clears Found and Fixed (`app.js:368` text: "Changing the system clears this task's Found and Fixed answers").
- Step 1 is `1 · Checked`: `What was checked`, the task title read-only, optional detail, **Confirm**. Steps 2-4 end with a **Continue** button that is disabled (lock icon) until the step is done.
- Every step ends with `THIS WILL READ:` (live sentence for that step, unanswered slots drawn as a short dotted gap) followed by `+ Add detail (optional)`.
- Tech-added tasks also show **Delete this task** (not on assigned tasks).

**S1 — Assigned task, Found open (`v4-01-fire-task.png`)**
- Header `Task 1 of 3`, `Ticket #10482 · Harbor View Apartments`, green sync dot, progress row `0 of 3 tasks done` (3 segments; done = dark, current = mid-blue).
- Device card: chip icon, device type name, line 2 `Zone 4, 2nd floor corridor east · installed 2018`, **Change** link at right. Under it a `Past service (N)` button (clock icon) when the linked unit exists, with the repeat pill beside it when it applies (S8).
- `Condition` heading with `● likely for "Zone trouble"` and a red `REQUIRED` pill until answered.
- Condition grid, 2 columns, symmetric: the top **5** conditions (issue-type likely ones first and marked with a small dot, then the family's order), then **No issue found** (green outline) = 6 cells, then a dashed full-width **More…** (`topN(condRanked(t), sel, 5)`, `app.js:193`, `stepOpen` condition block). A selected condition outside the top 5 is swapped into the last slot. An odd cell count gets an invisible filler (`grid()`, `app.js:187`).
- Picking a condition other than No issue found / Other reveals `Cause` (REQUIRED) on a left rail with a grid of up to 6 (`optGrid`: more than 6 items shows 6 plus **More…**; 6 or fewer shows no More…). `Other…` replaces the sixth slot when chosen and reveals a text box (`Describe what you found` / `What caused it?`, error `Add a few words describing what you found – "ok" or "yes" isn't enough`).
- Footer: **Back** (disabled on task 1) and **Next task** (disabled, lock icon) with `Still needed: Fixed, Status` below.

**S2 — Intrusion task with a linked unit (`v4-02-intrusion-task.png`)**
- Same layout; device card `Motion detector (PIR)` with `Zone 4, Back hallway`. `Past service (3)` and the red `Repeat: failed 3× in 12 mo` pill in the same row (this row shows no `(incl. today)`, only the sheet does).

**S3 — Access task, unit came with the ticket (`v4-03-access-task.png`)**
- Device card line 2 ends `· linked from ticket` when the task arrived with a unit (`prelinked`). Condition hint `● likely for "Door not unlocking"`; selected `Not unlocking`; the cause grid starts with the family's causes (`Failed solenoid`). The last assigned task's footer button reads **Next: add or review**.

**S4 — Added task, system picker first (`v4-04-added-task-system-picker.png`)**
- After the last assigned task, **Next: add or review** opens an interstitial **Assigned tasks done**: `All N assigned tasks are filled in. Did you check anything else on this visit?` with a mini list (number or check, `System – title`, an `Added` tag on tech tasks) and **+ Add task**. The add box asks `What did you check?` and enables **Save** only for ≥3 meaningful words (`validText`; error `Add a few words describing what you checked`); Enter submits. Then **Review**.
- A saved added task opens as a card (`Task 4 of 4`, `Added by tech`) whose first question is `FIRST · WHICH SYSTEM?` / `Which system is this task on?`. A tinted box `Suggested from your description: Nurse call (matched "Pull cord station")` shows when a device name or alias occurs in the description (`guessDevice`, `app.js:67`, longest alias wins); that system's button is outlined and labelled `SUGGESTED`.
- `AT THIS SITE` (systems pulled for the site), `OTHER SYSTEMS` (the rest of the library's systems), then `SERVICE TYPE` (Service, Inspection, Install, Maintenance; default Service), each as a 2-column grid. Footer `Next: add or review` disabled with `Still needed: System`. Picking a system opens the normal steps.

**S5 — Review (`v4-05-review.png`)**
- Title `Review & complete`, `Tap a task to edit it.` One block per task: number (green check when complete, red `!` when not), `N) <title>`, `Added` tag, `<System> · <Service>`, then, when complete, the three lines `A)` `B)` `C)` (the Found, Fixed, Status sentences) and, when a `FLAG` status, an `Office follow-up` badge; when incomplete, a red `Needs: <step names>`. Tapping a block goes to that task (`goto`; Next from there returns to Review while `fromReview`).
- `Tech notes (optional)` textarea (`Anything else the office should know`). v4 has no gate; the build applies the same ≥2-meaningful-words rule as Add detail to non-empty text.
- `Completion notes preview`, `Built automatically – every tech's notes read the same way`, then the full note (section 5) with a hanging indent on A/B/C lines. A banner `Office follow-up flagged: Task 3 (Needs quote)` appears when any task has a `FLAG` status.
- Footer: **Back** and **Complete job** (green, disabled until `allComplete()`).

**S6 — More… sheet (`v4-06-more-dropdown.png`)**
- Bottom sheet titled `All causes` / `All conditions` / `All fixes` / `All verifications` / `All reasons` / `All site locations` / `Zones on record` / `All device types`, with a search field (`Search…`) and **Close**. Groups, in order: the family's list (`Common for <device>` / `Most likely for <device>` / `For <device>`), then `Other <kind>` (everything else in the dictionary for that kind, not already shown), then `Other (describe)…` where free text is allowed (`sheetGroups`, `app.js:382`). Typing filters case-insensitively by label substring. A search with no result shows `Nothing matches "<q>". Pick Other to describe it.` Choosing an item closes the sheet and selects it.
- Device sheet: with no query it lists every device type grouped by category with counts (`Fire (30)` …); with a query it shows the S7 groups.

**S7 — Device type-ahead (`v4-07-device-search.png`)**
- Shown when no device is chosen or after **Change** (with `Cancel – keep <device>` when changing). `Device / equipment` + REQUIRED, search field `Search devices…`, with clear (×). Empty query: `Suggested for <System> · Zone 4` = a guessed device, then the units' types at this site (same zone first), then the system's catalog types, then the cross-system ones (`suggestedDevices`, `app.js:41`), shown as the top 6 plus More….
- With a query: groups `AT THIS SITE` (types with a unit at this site on the task's system), `<SYSTEM> DEVICES` (cap 8), `OTHER SYSTEMS` (cap 8, label `Name · Category`). Match rule `devMatch` (`app.js:50`): every query word is a prefix of some word in name + aliases; score +3 for an exact alias, +2 for a name prefix. `co` finds Carbon monoxide detector, Smoke/CO combo detector, Fire alarm communicator, etc.
- No match: `No matching device type` and the button `+ Add "<q>" as a new device` / `Flagged for office review`. It creates a card-local new device type (family `generic`, category `New device`). The Found sentence uses the typed name; the note gets the review line (5.2); the unit card shows `New device type · office review`.

**S8 — Which unit, and the repeat badge (`v4-08-link-unit.png`)**
- After a device type is chosen: selected-device row (check icon, name, category), then `Which unit?` + `3 on record at this site` + REQUIRED. A bordered list of the site's units of that type (`unitsFor`): bold `Zone 4 · 2nd floor corridor east` (zone part only when set), small `Smoke detector · installed 2018 · 1 past visit` / `no past visits`. Last row **+ Add new unit** / `Not on record – pick where it is`.
- **+ Add new unit** shows `Where is it?` (a grid of this system's unit locations first, then the site's, then `Other…`) and, when Other, a text box `e.g. Unit 412 kitchen` (`shortOk`, error `Name the location`); `Zone (optional)` grid (the task's zone first, then zones on the system's units, `No zone`, More… = `Zones on record`). `nuOk()` gates: a location is required, zone is not. The unit card reads `New unit · history starts with this visit`. The new unit is created locally with a `client_uuid` and pushed (4.2).
- Linking an existing unit never edits it. `Change` on the device card returns to S7 and clears the unit.
- **Repeat badge** (`repeatInfo`, `app.js:105`): for the linked unit count each condition across its history in the last 12 months (cutoff = today's date one calendar year earlier, compared on the visit date) plus today's chosen condition (not `Other`, not `No issue found`). If any count is ≥2 take the highest and show `Repeat: <first word of the condition, lower case, split on space or "/"> <n>× in 12 mo`; the Past-service sheet appends ` (incl. today)` when today's choice is the repeating one. Red pill. Count on the stable condition **key** (3.2), not the label.

**S9 — Past service sheet (`v4-09-past-service.png`)**
- `Past service · Motion detector`, `Zone 4, Back hallway · installed 2019 · 3 visits`, the red repeat pill when it applies, then one block per visit, newest first: bold `Oct 14, 2026 · M. Ortiz · Ticket #10211`, then the three stored lines `A) Found: …`, `B) Fixed: …`, `C) Status: …` (the label of the middle line follows the service type, 5.1). **Close** button. Works offline from the pulled history (4.1). A linked unit with no history shows `Past service (0)`; the sheet then reads `No past visits for this unit yet.` (v4 shows only the header; this line is the one addition). No linked unit: no button.
- The text is the visit's **stored** lines, never re-rendered from today's library.

**S10 — Success (`v4-10-success.png`)**
- Toast `Saved to equipment history`. Big green check, `Job completed`, `Ticket #10482 · Harbor View Apartments`. Green panel `Saved to equipment history` with one bullet per task's unit: `Smoke detector (Zone 4, 2nd floor corridor east) – visit added; now 2 visits on record`; for a new unit `Smoke detector (Zone 6, Roof) – new unit record created; history starts with this visit`. Below it the full note as saved.
- "Visits on record" = distinct tickets that have a card on the unit, including this one (v4 uses history length + 1; with several tasks on one unit in one visit the build counts the ticket once).

**S11 — States without a PNG (follow main's patterns)**
- Ticket types with no walkthrough (Meeting, Office, Sales, Task; `GuidedChips::hasWalkthrough`): no card flow, same as main.
- Library not yet pulled for this scope (first run, offline): the card flow is not offered and main's behaviour shows, as `questionStore.activeChipQuestions` does for chips today. Never show an empty card.
- Photos: reuse `addTaskPhoto` (`photos.attach { parent_entity: 'tasks', role: 'work' }`, `src/photos/ticketPhotos.ts`). Thumbnail row with × and **Add photo** as in S1's lower section.
- App killed mid-card: the draft (4.4) restores the task and step. Back from Review into a task and forward keeps all answers.

---

## 3. Data model

### 3.1 Decision: new `task_card_*` tables that reuse #640's patterns, not its rows

**Not** widening `guided_note_phrases` / `guided_note_questions`, because:
1. Both have a `question_key` CHECK that lists the 8 T03 keys, and a one-scope CHECK `num_nonnulls(task_type_id, ticket_type_id, inspection_code) <= 1` plus unique indexes built on that scope (`2026_12_06_100000_add_guided_chip_scopes.php`). T04's scope axes are device family, service type and issue type; none of them is task type / ticket type / inspection code. Bending those CHECKs and indexes touches live #640 tables.
2. `GuidedNotePull::phrases()` (office) sends **every active** phrase row to any client with guided notes on. Card rows in that table would leak into main's payload and the chips payload, breaking "flag off = main byte for byte" unless every existing query is rewritten.
3. `GuidedAnswers::normalize` (`app/TaskNotes/GuidedAnswers.php`) rejects unknown keys, so cards cannot ride in `answers`; they get their own validated record.

**Reused as is** (no duplication): the per-tenant flag + tenant-list + capability-header shape (`GuidedChips`), the insert-only seed-command shape with JSON refusal codes (`GuidedChipsSeedCommand`), RLS (`Rls::enable`) and composite `(tenant_id, …)` FKs, archive-not-delete status columns (`system_types`), `GuidedChips::BARE` + `tooShort` for the meaningful-text rule, `task_types.photo_rule` (auto | required | optional), `ticket_types` for the service type, the one-Resolution-`ticket_note`-per-task-updated-in-place behaviour of `GuidedNotePush`, `ticket_notes.task_id`, `ticket_photos.task_id` + `role`, the pull-entity pattern (own request, `GATED`, dropped with `unknown_entity` in `meta.dropped_entities` when off), the Settings controller / route / alias conventions (`routes/web.php:804-815`, `bootstrap/app.php`), and the Admin-only controller check (`AlertTemplateController.php:130`).

**How the 7 T03 questions map onto the 4 T04 steps** (so nothing T03 collects is silently lost):

| T03 question (`GuidedAnswers`) | T04 |
|---|---|
| `arrival_reported` (contact, who reported, "no one on site") | Dropped from the note. The card's step 1 *Checked* confirms the task line. The contact still exists on the ticket. |
| `found_condition` (equipment `{kind, id}` + condition chips + text) | Step 2 *Found*: device type + **unit** + condition + cause. The old `found.equipment {kind: system|device|zone, id}` becomes the first-class unit link (3.6). |
| `performed` + `verified` | Step 3 *Fixed*: fix + verification (+ part and qty). |
| `departure` ("System left …", marker `normal`) + `follow_up` | Step 4 *Status* + reason (the follow-up flag is the status's `follow_up` flag). |
| `anything_else` | The per-step **Add detail** sentences and the ticket-level `Tech notes`. |
| `photo_hint` / photo rule | Same rule engine (3.7). |

### 3.2 Library tables (office, tenant-scoped, Settings-editable)

Conventions for all tables: `tenant_id` FK (restrictOnDelete) indexed, `unique(tenant_id, id)`, RLS enabled in the same migration, composite `(tenant_id, …)` FKs, `timestampsTz`, `status` ACTIVE | ARCHIVED (no delete), except that `task_card_options` uses a boolean `active` instead, and the two join tables have no status: a link is retired by deleting its row (O1 as built, Pip 2026-12-07 10:09), `key` = immutable slug where noted. Names are final unless a builder finds a clash (`database/migrations/2026_12_08_…` onward; timestamps chosen at build time).

| Table | Columns (beyond the conventions) | Replaces in v4 | Seed rows |
|---|---|---|---|
| `task_card_systems` | `key` (fire, intr, acc, nurse, cctv, icom, co, env, gen), `label`, `trade` nullable (`Fire`/`Intrusion`/`Access`/`Video`, the only values `TicketCatalog::TRADES` allows, `app/Tickets/TicketCatalog.php:72`), `sort`, `system_type_id` nullable → `system_types` | `SYSTEMS` | 9 |
| `task_card_families` | `key` (smoke, co, notif, manual, fapanel, supv, isensor, holdup, ipanel, comm, reader, lock, rex, acpanel, nurse, cam, icom, env, power, generic), `label`, `effect` nullable (the family's default "causing a trouble signal at the panel") | `FAM[*].eff` | 20 |
| `task_card_device_types` | `key`, `name`, `short_name` (name without the parenthetical, used inside sentences), `aliases` jsonb text[], `system_keys` jsonb text[] (`'*'` = every system; 10 seeded types use it), `category` (Fire, CO / gas, Intrusion, Holdup / panic, Access control, Nurse call, CCTV, Intercom, Environmental, Power / wiring, plus `New device`), `family_key`, `source` (seed, catalog, office, tech_new), `status` (ACTIVE, ARCHIVED, PENDING_REVIEW), `created_by_user_id` | `DEVICE_ROWS` / `DEVICES` | 130 |
| `task_card_device_type_parts` | `device_type_id`, `catalog_part_id`, `unique(tenant_id, catalog_part_id)` | new (catalog link, 3.4) | 0 (import creates) |
| `task_card_phrases` (the **dictionary**) | `kind` (condition, cause, fix, verify, status, reason), `key` (unique per tenant+kind), `label`, `text` (the sentence piece, see below), `effect` (condition only; null = use the family effect, `''` = none), `variants` jsonb nullable (reason text by status), `asks_part` bool (fix only), `good` bool (status only: done without a reason), `follow_up` bool (status: office follow-up flag, v4 `FLAG`), `photo_required` bool (status, v4 `PHOTO_REQ`), `source`, `status` | `CP`, `FXP`, `VFP`, `GOOD`, `REASONS`, `FLAG`, `PHOTO_REQ`, label sets in `FAM` | 61 conditions, 65 causes, 65 fixes (21 with `asks_part`) (51 family + 17 service-overlay, overlapping); 235 phrases and 538 options in all (O1 counts, Pip 2026-12-07), 22 verifications, 14 statuses, 8 reasons |
| `task_card_options` (the **placement**: which phrases show where, in what order) | `kind`, `phrase_id`, `family_key` nullable, `service_type_key` nullable, `sort`, `active`; scope rules: condition, cause, verify: family only; fix: family **or** service overlay (an overlay **replaces** the family list, v4 `fixList`); status: service type only; reason: neither (global). `unique(tenant_id, kind, coalesce(family_key,''), coalesce(service_type_key,''), phrase_id)` | the lists inside `FAM[*].cond/cause/fix/verify`, `SVC[*].fixes/st`, `REASONS` | ≈ 900 |
| `task_card_service_types` | `key` (Service, Inspection, Install, Maintenance), `ticket_type_names` jsonb (lower-case ticket-type names that map to it; see 3.5), `fix_label` (`B) Fixed` / `B) Action` / `B) Installed` / `B) Maintenance`), `fix_question`, `none_label` (`No issue found` / `Passed – no deficiency`), `none_sentence`, `nofix_label`, `nofix_sentence` | `SVC` (non-list parts) | 4 |
| `task_card_issue_types` | `key`, `label`, `task_type_id` nullable (composite FK → `task_types`, on delete set null), `keywords` jsonb text[], `system_key` nullable | `ISSUES` keys | 4 (Zone trouble, Door not unlocking, Call won't clear, No video) |
| `task_card_issue_likely` | `issue_type_id`, `phrase_id` (a condition), `sort` | `ISSUES[*]` lists | ≈ 22 |

**What `text` means per kind** (this is the "sentence template" layer; the fixed frames are in 5.1):

| kind | `text` | Example (seed) |
|---|---|---|
| condition | predicate, appended after `<device> (<where>)` | `was dirty`; with `effect` appended after the cause: `, causing a trouble signal at the panel` |
| cause | fragment in parentheses, lower case (default = `lc(label)`); null OK | `HVAC dust/airflow` → `(HVAC dust/airflow)` (acronym words keep case, v4 `lc`) |
| fix | template with the only token `{d}` = lower-case device short name | `Cleaned the {d}`; `asks_part` fixes render `Replaced the <part> (qty <n>)` instead |
| verify | suffix that closes the Fixed sentence | ` and tested it with smoke aerosol; it alarmed and restored.` |
| status | for `good` statuses the whole Status sentence; else null (the label is the sentence start) | `Working; restored to normal operation.` |
| reason | clause after `<status>; ` with `{d}`; `variants` keyed by status label overrides it (v4 `reasonP`: order / quote variants of "replacement needed") | `a replacement {d} is needed` |

`key` slugs are generated once from the seed label and **never change when an admin relabels** (the repeat badge and history count by `key`, 2.3 S8).

**Constraints and validation (O1 migration + O3 API):** label non-empty, ≤ 60 characters (buttons are two-line); `text` only the allowed token `{d}`; unique `(tenant_id, kind, lower(label))` among ACTIVE; a status cannot be both `good` and `follow_up`; `asks_part` only on kind fix; every `task_card_options` row's `phrase_id.kind` equals the row's `kind`.

### 3.3 Seeding from the mockup

* **Source of truth:** `v4src/lib.js`. O1 adds `docs/task-cards/v4-lib.js` (a verbatim copy, for provenance) and a throwaway script `scripts/export-task-card-seed.mjs` that evaluates it and writes `resources/task-cards/task-card-library.json` (schema version 1). The JSON is committed; the script is not run in production.
* **Mapping:** `SYSTEMS`→`task_card_systems` (`gen` = "Other / general"); `FAM` keys→`task_card_families` (+ `eff`); each `DEVICE_ROWS` line `name|aliases|systems|category|family`→`task_card_device_types` (`short_name` = `sn`); `CP`→condition phrases (`text` = `[0]`, `effect` = `[1]`); union of `FAM[*].cause`→cause phrases; `FXP` and the fix names in `FAM`/`SVC.fixes`→fix phrases (the 21 `Replaced …` names get `asks_part`, as counted by O1); `VFP`→verify phrases; `SVC[*].st` ∪ `GOOD`→status phrases (`good` from `GOOD`, `follow_up` from `FLAG`, `photo_required` from `PHOTO_REQ`); `REASONS`→reasons; list order inside `FAM`/`SVC`/`ISSUES`→`task_card_options.sort` and `task_card_issue_likely.sort`. `SITE`, `ASSIGNED`, `TODAY` are demo scenario data and are **not** seeded (they become the Jest fixture, 7.T1).
* **Command:** `php artisan task-cards:seed --tenant=<id> [--dry-run]`, same contract as `guided-chips:seed` (`app/Platform/Console/Commands/GuidedChipsSeedCommand.php`): insert-only, idempotent, a single JSON report line, refusals before any write with exit 2 and a result of `REFUSED`: `FLAG_OFF`, `TENANT_REQUIRED`, `TENANT_2_REFUSED` (tenant 2, always, even if listed or with `--production`; the shared refusal string that O2a, T1 and ops tooling use exactly, Pip 2026-12-07 10:31), `TENANT_NOT_LISTED` (the tenant must be in `GUIDED_TASK_CARDS_TENANT_IDS`), `PRODUCTION_FLAG_REQUIRED` (`APP_ENV=production` needs `--production`, dry runs too), `TENANT_NOT_FOUND`, `SEED_FILE_INVALID`, checked in that order. **Tenant 3 first.** The command is `php artisan task-cards:seed --tenant=<id> [--dry-run] [--production]`. A re-run never overwrites an admin edit (existing `key` wins) and reports `skipped_existing`.
* **Golden fixtures** are generated from the same JSON (5.4).

### 3.4 Seeding device types from the equipment catalog

The office already has the equipment catalog: `catalog_parts` (`name`, `manufacturer`, `part_number`, `category`, `trade`, `system_type_id`, status) and writes `devices.catalog_part_id`. Path:

1. `php artisan task-cards:import-catalog --tenant=<id> [--dry-run]` and the Settings button **Import from catalog** (Admin, dry run first) read ACTIVE `catalog_parts`.
2. For each part, map to an existing device type by (a) already linked in `task_card_device_type_parts`, else (b) alias/name match using the same `devMatch` algorithm as the phone (shared PHP port, tested with the seed's aliases), else (c) create a new device type: `name` = part name, `family_key` guessed from a keyword table (smoke, strobe, horn, pull, panel, keypad, motion, contact, reader, strike, maglock, camera, nvr …) else `generic`, `system_keys` from `trade`/`system_type_id`, `source = catalog`, `status = PENDING_REVIEW`. Then add the `task_card_device_type_parts` row.
3. Dry run lists would-create / would-link / ambiguous counts. Ambiguous matches are never auto-linked; they appear in the Settings review queue.
4. Linked parts make units self-typing: a `devices` row (via `catalog_part_id`) or a backfilled `point` resolves to a device type without anyone typing.

PENDING_REVIEW types are usable by techs immediately (they must not block work) and carry the `⚑ New device type …` line in notes only when the tech typed a **brand-new** name (S7), not when an admin-imported type is pending.

### 3.5 What the tech sees for a task (resolution)

The server resolves the per-task hints and sends them on the pulled task (flat scalar keys, 4.1); the phone resolves everything else from the pulled library, with the same functions as `v4src/app.js` (`condRanked`, `fixList`, `suggestedDevices`, `searchDevices`, `guessDevice`). If a hint is missing the phone falls back as noted, so a task is never stuck.

* **Service type** (`card_service_type_key`): the ticket's type name, lower-cased (`GuidedChips::typeKey`), matched against `task_card_service_types.ticket_type_names`; no match → Service. Maintenance has its own overlay (it does **not** borrow Service's lists the way T03 chips do through `USES_LISTS_OF`). Meeting / Office / Sales / Task (`GuidedChips::NO_WALKTHROUGH_TYPES`) → `card_walkthrough = none`: no card, main behaviour.
* **System** (`card_system_key`): the task's `tasks.system` mapped through `task_card_systems.trade` (the pulled task today carries only `system_name`, `src/db/sanitizer.ts` `TASK_FIELDS`); else the ticket's single linked system (`ticket_systems`); else empty → the phone shows the S4 system picker. `Wrong system? Change` always works.
* **Issue type** (`card_issue_type_id`): `tasks.task_type_id` → `task_card_issue_types.task_type_id`; else a whole-phrase keyword match of the title against `keywords`; else null (no "likely" dots, plain family order).
* **Zone** (`card_zone`): `Zone <n>` parsed from the title, else null.
* **Unit** (`equipment_unit_id`): `tasks.equipment_unit_id` when the office set it (3.6), else null.
* **Lists** (device types, conditions, causes, fixes, verifications, statuses, reasons) come from `task_card_options` by family, service type and issue-likely ranking.

### 3.6 Equipment units (the unit link)

**Why a new table.** The existing site equipment cannot name one physical device: `devices` rows are mostly counts (`mode = 'count'`, `qty`, "14 × Photo smoke detector"), `points` are panel programming points with free-text `type`/`device`/`zone`, and `zones` are labels. `answers.found.equipment {kind, id}` in #640 only records a loose pointer inside jsonb (`GuidedNotePush::equipmentLabel`). So:

`equipment_units` — tenant conventions plus: `site_id` (composite FK → `sites`, cascade), `system_id` nullable (composite FK → `systems`, set null; null for a nurse-call or intercom device whose system is not a `systems` row, since `systems.trade` only allows Fire / Intrusion / Video / Access), `system_key` (library system), `device_type_id` nullable (FK → `task_card_device_types`, set null) + `type_label` (name snapshot, always set), `zone` text nullable (e.g. `4`), `location` text not null (≤ 120), `installed_on` date nullable (v4 shows the year), `status` ACTIVE | REMOVED, `source` (backfill_point, backfill_device, office, tech), `point_id` and `device_id` nullable links to the row it was backfilled from (set null on delete), `client_uuid` uuid nullable, `created_by_user_id`. Unique `(tenant_id, client_uuid)` where not null. Indexes `(tenant_id, site_id, status)`, `(tenant_id, site_id, device_type_id)`.

* **Backfill** (`php artisan task-cards:backfill-units --tenant=<id> [--dry-run]`, tenant-3-first, insert-only): one unit per `points` row (type from `points.type`/`device` via device-type matching; location, zone from the row), one unit per `devices` row with `mode = 'individual'`. `count` devices are **not** expanded (no identity). Units for those appear only when a tech adds them.
* **Pre-linking a task to a unit** (the "linked from ticket" state, S3): new nullable `tasks.equipment_unit_id` (composite FK → `equipment_units`, set null). Nothing in T04 writes it from the office UI. The tech pull sends it when set; the backfill fills it only when a task's ticket lists exactly one `ticket_devices` row that maps to exactly one unit. (Office-side UI to set it is out of scope; open question 4.)
* **Creating a unit from the phone:** push op `equipment_units.add` (4.2). Idempotent by `client_uuid`; shown in the office as a source `tech` unit.
* **Nothing edits or deletes units from the phone** in T04. Office edit UI for units is a later task; Settings only shows counts per site for now.

### 3.7 The task-card record (what a finished card stores)

`task_cards` — one row per task (like `task_guided_notes`, updated in place on re-save): tenant conventions plus `ticket_id`, `task_id` (unique per tenant), `ticket_note_id`, `user_id`, `card_no` (the `n)` printed), `performed_at` (the push's accepted `occurred_at`), `equipment_unit_id` nullable (set null), `device_type_id` nullable + `device_type_label`, `system_key`, `service_type_key`, `issue_type_id` nullable, **query columns for history and repeats:** `condition_key` nullable (null for `none`/`other`), `condition_label`, `condition_kind` (`pick` | `none` | `other`), `status_key`, `status_label`, `follow_up` bool, `new_device_type_label` nullable; **stored lines:** `found_text`, `fixed_text`, `status_text`, `fix_label` (so the Past service sheet never re-renders), `rendered_text` (the full per-task block), `edited` bool; `answers` jsonb (the validated wire card, `v: 1`); `photo_rule_applied`, `photo_required`; `first_client_uuid`, `last_client_uuid`, `saves`. Indexes: `(tenant_id, equipment_unit_id, performed_at desc)`, `(tenant_id, equipment_unit_id, condition_key, performed_at)`, `(tenant_id, ticket_id)`, unique `(tenant_id, task_id)`, `(tenant_id, last_client_uuid)`.

Companion changes: `tasks.client_uuid` (uuid nullable, unique per tenant; needed for `tasks.add`, 4.2), `tasks.equipment_unit_id` (above), `ticket_notes` keeps its `task_id`. **`task_guided_notes` is not written for cards.** A task has either a T03 record or a T04 record, never both; a flag flip mid-ticket leaves the old record readable.

**Photo rule:** `photo_required = (task_types.photo_rule == 'required') or (photo_rule == 'auto' and status.photo_required)`; `optional` never requires. A required photo means at least one `ticket_photos` row with `role = 'work'` on the task, else `photo_required` (final rejection, same as T03). T03's `GuidedNotePush::photosAttached` wants both a `work` and a `display` photo; v4 has a single **Add photo** button, so cards need one `work` photo and do not use `display`.

**Repeat query** (shared by phone, history API and the success screen): for a unit, rows with `performed_at >= today − 12 months`, grouped by `condition_key` where `condition_kind = 'pick'`.

### 3.8 Per-unit history API

* **Phone (offline):** pull entity `equipment_unit_history` (4.1) = the last **24 months, at most 12 visits per unit**, for the units the phone holds. The repeat window is 12 months, so the pulled set always covers it.
* **Online, any depth:** `GET /api/tech/equipment-units/{id}/history?limit=25&before=<performed_at>` in `routes/tech.php` (middleware `auth:sanctum`, `tech`, the new `EnsureTaskCardsEnabled`; 404 when the flag is off or the unit's site is outside `TechScope::siteIds()`). Response: `{ unit, visits: [...], repeat: { condition_key, label, count, window_months: 12 } | null }`; each visit has the stored `found_text`, `fixed_text`, `status_text`, `fix_label`, `performed_at`, `ticket_id`, `ticket_number`, `tech_name` (`M. Ortiz` form), `condition_key`, `status_key`. Used when the tech opens Past service and wants older visits than the pulled set (a "Load older" row, online only).
* **Office:** `GET /api/equipment-units/{id}/history` with the same query and `page:sites` view, built in O2 for the later office equipment screen. No office UI in WALK-T04.
* No cost fields anywhere in these payloads (rule 5).

### 3.9 Settings and the Admin-only rule

* **Where:** Settings → **Task options** (new React section beside `resources/js/components/settings/task-types-section.tsx`, registered in `settings-nav.tsx` / `menu-sections.tsx`), backed by `/api/settings/task-cards/*`.
* **Gate:** every route needs the `task-cards` alias (404 unless the flag is on for the tenant, no capability header because this is a browser) and `page:settings` to read. **Every write route also does `abort_unless($user->catalogRole() === RoleCatalog::ADMIN, 403, 'Only Admins can change task options.')`** in the controller (`AlertTemplateController.php:130` is the pattern). The index payload carries `can_edit` so the UI renders view-only for Manager and Office (`AlertTemplateController.php:173`, `alert-templates.test.tsx` shows the UI test). **Divergence to flag:** #640's `walkthrough/*` and `task-notes/phrases` writes use `page:settings,edit`, which Managers hold; T04 does not copy that. (Whether to also tighten #640's routes is open question 6; T04 itself does not change them.)
* **Endpoints** (all JSON, `throttle:60,1` reads, `throttle:30,1` writes): `GET /` overview (systems, families with counts, service types, issue types, pending-review count, `can_edit`); `GET/POST/PUT /device-types` (+ `?q=&system=&family=&status=`), `POST /device-types/{id}/approve` (PENDING_REVIEW → ACTIVE with a family, or `merge_into` another type: re-points units, cards and catalog parts, then archives); `GET/POST/PUT /phrases?kind=` (relabel, change `text`, archive); `PUT /options/reorder`, `POST /options`, `DELETE /options/{id}` (place or remove a phrase for a family or service); `GET/POST/PUT /issue-types` (+ likely list); `POST /import-catalog` (`dry_run` flag); `POST /reset` (restore one family or kind to the shipped seed, insert-only for missing and re-activate, like `walkthrough/reset`); `POST /preview` (renders a sample note block from a draft phrase so the admin sees the real sentence, using the same renderer as the push).
* **Audit:** every write adds an `ActivityLog` line like `EquipmentPush` does (actor, kind, key, old → new label).
* Service-type frame strings (`fix_label`, `none_sentence`, …) and the fixed note frames are **read-only** in Settings in this build (they keep every tech's note shape identical).

---

## 4. Sync

All additions are behind the card flag with the capability header (section 6). With the flag off, or without the header, every pull and push response is main's byte for byte.

### 4.1 Pull (office → phone)

New pull entities, each named only in its **own request**, never in `SYNC_ENTITIES`, registered in `GATED` (`app/TechSync/Pull/TechPull.php:186-188` pattern; built next to `:582-589`), answering 200 with the entity listed in `meta.dropped_entities` (reason `unknown_entity`) when the flag is off for the tenant or the header is missing, which is main's behaviour (Pip ruling, Slack 1796657365.524299, Dec 7 2026). The phone copies the `guided_note_phrases` / `guided_note_questions` pattern (`src/guidedNotes/phraseStore.ts`, `questionStore.ts`, `src/sync/contract.ts:58-76`, `src/sync/pullStore.ts:227-230`): from a null cursor, the full current set, a refused or failed pull keeps the saved copy.

| Entity | Records | Notes |
|---|---|---|
| `task_card_library` | One record per row, each with `kind`: `meta` (`library_version` hash, `bare_words`, `service_types`), `system`, `family`, `device_type`, `phrase`, `option`, `issue_type`, `issue_likely` | ACTIVE rows only (archived = gone from the copy, like phrases). About 2,000 small records (≈ 250 KB). Same pass cadence as the phrase pull; add a `library_version` short-circuit only if a measured payload passes 500 KB. |
| `equipment_units` | ACTIVE units for `TechScope::siteIds()` sites: `id, site_id, system_id, system_key, device_type_id, type_label, zone, location, installed_on, client_uuid, history_count, last_visit_on` | `history_count` and `last_visit_on` are computed from `task_cards` (they drive `N past visits` and `Past service (N)` without loading history). |
| `equipment_unit_history` | Per unit: last 24 months, max 12 visits: `id` (the card id), `unit_id, performed_at, ticket_id, ticket_number, tech_name, condition_key, condition_label, status_key, found_text, fixed_text, status_text, fix_label` | Phone keeps it for the units it holds; rows for units of sites that left scope are dropped on the next pull. |

Pulled **task** records gain flat scalar keys, only with the header: `card_walkthrough` (`cards` | `none`), `card_system_key`, `card_service_type_key`, `card_issue_type_id`, `card_zone`, `equipment_unit_id`. Same mechanism as T03's `GUIDED_CHIP_TASK_FIELDS` (`src/db/sanitizer.ts:462`).

### 4.2 Push (phone → office)

New and changed ops (each in `TechPush.php`'s op-key table and dispatch, `:53-106` and `:409-421`), all rejected as unknown/invalid exactly as main does while the flag is off:

| Op | Payload keys | Server rules |
|---|---|---|
| `equipment_units.add` | `site_id`, `system_id` or `system_client_uuid` (optional), `system_key`, `device_type_id` or `type_label`, `zone` (opt), `location`, plus the mutation's `client_uuid` | Copies `EquipmentPush`: scope `TechScope::siteIds()` (`not_assigned`), `client_uuid` replay returns the same row, `ClientUuidClash` → `client_uuid_taken`, one `sites` activity line (`Unit added: …`), runs inside the mutation transaction. A `type_label` that matches no ACTIVE or PENDING_REVIEW device type (case-insensitive) creates one (`source tech_new`, `PENDING_REVIEW`, family `generic`); a match reuses it. `location` must pass `shortOk` (not in `GuidedChips::BARE`). Returns the new id the way `devices.add` does. |
| `tasks.add` | `ticket_id`, `title`, `system_key` (opt), plus `client_uuid` | The tech must be assigned on the ticket (`TechScope`) with an open visit, else `not_assigned` / `no_visit`. Creates a `tasks` row, `source = visit`, `tech_id` = the user, `created_by_user_id`, `visit_id` = that visit, `client_uuid`. `title` needs ≥ 3 meaningful words (`GuidedChips::tooShort`-based). Replay by `client_uuid` is a no-op. |
| `notes.add` with `guided.card` | `ticket_id`, `type: 'Resolution'`, `text` (the phone's rendered block), `guided: { card: {…}, edited? }` | Mutually exclusive with `guided.answers`. See the wire shape below. Replaces `GuidedNotePush` for this payload only; T03 payloads keep going to `GuidedNotePush`. |
| `notes.add` (ticket-level, no task) | `ticket_id`, `type: 'Discussion'`, `text: 'Tech notes: …'` | The Review screen's `Tech notes`, sent as today's plain note op (main's `NotePush`), no `guided`. **Discussion, not Resolution** (deliberate change, Pip's #534 ruling, Dec 7 2026): only the per-task card notes are Resolution notes. Keep the `Tech notes: ` prefix. Not part of the card save (`CardSave` / `task_card_saves_v1`, 4.4). |
| `photos.attach` | unchanged (`parent_entity: 'tasks'`, `role: 'work'`) | The parent must be the task's **integer** id; for a task added on the phone the attach waits (4.3). |

**Wire shape of `guided.card`** (validated by a new `TaskCardAnswers::normalize` that, like `GuidedAnswers::normalize`, **rejects unknown keys**; `v` is the version):

```json
{
  "v": 1,
  "n": 2,
  "task_id": 5521,                    // integer; or "task_client_uuid" for a task added on the phone
  "system_key": "intr",
  "service_type_key": "Service",
  "issue_type_id": 7,                 // nullable
  "device": { "type_id": 55 },        // or { "new_type_label": "Wireless glass-break" }
  "unit": { "id": 912 },              // or { "client_uuid": "…" } for a unit added on the phone
  "found": {
    "condition": { "key": "failed-no-response" },   // or {"none": true} or {"other": "text"}
    "cause":     { "key": "end-of-life" }           // or {"other": "text"} / {"unknown": true}; absent when none
  },
  "fixed": {
    "auto": false,
    "fix":    { "key": "replaced-device" },         // or {"other": "text"}
    "part":   { "name": "motion detector", "qty": 1 },   // only when the fix asks_part
    "verify": { "key": "walk-tested-ok-at-panel" }
  },
  "status": { "key": "working-restored" },          // + "reason": {"key": "..."} or {"other": "text"} when not good
  "details": ["", "", "", ""],                      // Add-detail text per step, empty = none
  "photo":   { "count": 1 },
  "snap": { "condition": {"label":"…","text":"…","effect":"…"}, "cause": {…}, "fix": {…}, "verify": {…}, "status": {…}, "reason": {…}, "device": {"short_name":"…"} }
}
```

* **`snap`** is the label and sentence piece of every pick **as the phone had it**. The server renders from the current library; if a key was archived or edited since the phone's last pull it falls back to `snap`, so an offline card never fails or changes wording after the fact.
* **Server work** (O1/O2): normalize, then verify completeness with the same rules as `stepDone` (2.2) and the meaningful-text rule (`tooShort` on `other` texts, the part name via `shortOk`, details ≥ 2 words), resolve ids/uuids (task, unit), apply the photo rule (3.7), render the block with `TaskCardText` (5), use the phone's `text` only when `edited = true`, then in one transaction under a row lock on the task: upsert the `ticket_notes` Resolution note (in place, `task_id` set, `actor` = the user) and the `task_cards` row, and link the task's unattached photos to the note (same step as `GuidedNotePush`). Replays of the same `client_uuid` return the stored outcome; a re-save of the task updates in place (`saves + 1`, `last_client_uuid`).
* **Rejections** reuse #640's vocabulary: `invalid_payload` (with the field), `guided_card_incomplete` (lists the missing step names), `guided_note_too_short`, `photo_required` (final), and the retryable `parent_not_found` for a task or unit client uuid that has not arrived yet.

### 4.3 Offline behaviour and ordering

Everything in the flow works with no signal after the first library pull: picking, new units, added tasks, photos, Review, Complete.

Queue order the phone must enforce (it sends in created order, `dependsOnFailedBatch` in `src/sync/batchOrder.ts`, a row naming a failed row's client uuid waits):

1. `tasks.add` (for each added task)
2. `equipment_units.add` (for each new unit; names `system_client_uuid` if the system is new too)
3. `photos.attach` for the task (waits for the task's integer id: add `'tasks'` to `WAITING_ATTACH_PARENTS` in `src/sync/attachParent.ts`, under the card flag only)
4. `notes.add` with `guided.card` (names `task_client_uuid` / `unit.client_uuid`; held until the task's photos are `attached` or `rejected`, as `flushGuidedSaves` does today)
5. `task_checklist_items.set` steps, then `tasks.complete` (`closeSteps.ts`, unchanged)
6. ticket-level `Tech notes`, then the existing completion ops (`tickets.complete` via `completionOutbox.ts`), unchanged.

`validateGuidedSave` today refuses a task with no server id ("This task isn't on the office yet", `src/guidedNotes/saves.ts`); the card save accepts a local task id and queues by `task_client_uuid` instead. Everything else T03 does for idempotency (`buildIdempotencyKey('notes','add', client_uuid)`) is kept.

| Situation | Behaviour |
|---|---|
| Never pulled the library | Cards are not offered; main's flow shows. |
| Library pulled, now offline | Full flow. History shows the pulled 24 months; `Load older` is disabled with `Needs a connection`. |
| Unit added offline, then the same unit added by the office before sync | Both exist; the office can merge later (not built). The phone's unit row is replaced by the pulled rows by `client_uuid` match. |
| Office archives a phrase while the tech is mid-card | The card finishes with `snap`; the note keeps the old wording. |
| Same card saved twice (retry) | Idempotent by `client_uuid`; one note, `saves` unchanged on a replay. |
| Tech edits the preview text | `edited: true`; the office keeps the text as the note body, `found_text/fixed_text/status_text` stay the generated lines for history. |
| A card save fails (its answers did not reach the office) | The phone shows title `Not saved to equipment history yet`, body `Your card answers weren't sent to the office. Let the office know.` (Pip's copy, #534 ruling, Dec 7 2026). |

### 4.4 Phone storage (tech)

* Library: `meta` key `task_card_library_v1:<scope>` (`src/guidedNotes/phraseStore.ts` style: `{ records, library_version, pulled_at }`).
* Units and history: two **new tables** `equipment_units` and `equipment_unit_history`, created with `CREATE TABLE IF NOT EXISTS` in `src/db/schema.ts` (no `LOCAL_SCHEMA_VERSION` bump; the `completion_drafts` comment at line 179 is the precedent). With the flag off nothing reads or writes them (they exist and stay empty).
* Drafts: `task_card_drafts_v1:<scope>` in `meta` (all in-progress cards of a ticket, written on every change). Saves: `task_card_saves_v1:<scope>` (same role as `guided_note_saves_v1`, plus `ticket_id`, `task_id | task_client_uuid`, `unit_client_uuid`). A card save (`CardSave`) holds only that task's `guided.card` note; the ticket-level `Tech notes` is **not** part of it and goes out as its own Discussion note (4.2, step 6 of 4.3).
* Sanitizer (`src/db/sanitizer.ts`): the new pull-record cleaners, the `notes.add` guided key extension (`card`), the new ops' payload key lists, and the `card_*` task keys, all added only while the card flag is on (`entityAllowlist` pattern at `:462`, `notes.add` at `:838`).

---

## 5. The notes output format

### 5.1 Frames (code constants, not editable)

For task number `n` (its position on the ticket, 1-based), the **plain-text block** is:

```
{n}) Checked: {System label} – {title}.{ detail 1}{ (Added by tech)}
   A) Found: {found sentence}
   {fix_label}: {fixed sentence}
   C) Status: {status sentence}
   ⚑ New device type “{typed name}” added by tech – office review.      (only when S7 created a brand-new device type)
```

* A/B/C lines are indented three spaces, as v4's `notesText()` writes them. Lines are joined with `\n`.
* `fix_label` is by service type: `B) Fixed` (Service), `B) Action` (Inspection), `B) Installed` (Install), `B) Maintenance` (Maintenance). The letters stay A) B) C) always.
* A step that is not done shows `—` in the preview only; a push is refused unless every step is done.
* **Add-detail sentences** are appended to their own step's sentence as ` {Capitalised text with a final period}` (`detail()`), for steps 1-4 (`d[0..3]`).
* **Tech notes:** after all tasks, one blank line then `Tech notes: {text}` (only when non-empty).
* Per-task storage: each task's Resolution `ticket_note` holds that task's block only; the ticket-level `Tech notes` is its own Discussion note (4.2). The Review preview and the success screen show all blocks joined by a newline, in task order, then the Tech notes line (that equals v4's `notesText()`).

### 5.2 Sentence rules (port of `app.js:115-166`)

Let `d` = device short name lower-cased with acronym words (two or more capitals) kept (`lc`); `where` = `Zone 4, 2nd floor corridor east` (zone part omitted when none; new unit: `{zone}, {location}`, `No zone` omitted); gap = unanswered slot (preview only).

* **Checked:** `{System label} – ` + title with a final period (added if missing) + detail 1.
* **Found:** `{Device short name} ({where})` then
  * condition `none`: ` {service none_sentence}.` (e.g. `was inspected and operating normally; no issue was found`)
  * condition `other`: `: {text, first letter lower-cased, final period}`
  * a pick: ` {predicate} ({cause phrase}){, effect}.` where the cause phrase is `cause unknown` for Unknown, the typed text (first letter lower-cased, no final period) for Other, else the cause text; `effect` = the phrase's `effect`, or the family `effect` when null, nothing when `''`.
  * then the Found detail (`d[1]`), if any.
* **Fixed:** `fixed.auto`: `{service nofix_sentence}` (e.g. `No repair was needed.`), else the action + the verification suffix + detail 3 (`d[2]`). Action: a typed Other → capitalised, no final period; an `asks_part` fix → `Replaced the {part lower-cased} (qty {n})`; else the fix template with `{d}` (the word `wiring` / `wiring / circuit` drops its ` at the …`). The part-name default for an `asks_part` fix is the label without `Replaced ` unless that leaves a generic word, then the device name (`partDefault`).
* **Status:** a `good` status → its sentence + the Status detail (`d[3]`); else `{status label}; {reason clause}.` + the Status detail. Reason clause per `reasonP` (variants by status; `Other` → typed text, first letter lower-cased).

### 5.3 Worked example (v4 review, `v4-05-review.png`)

```
1) Checked: Fire alarm – Zone 4 trouble.
   A) Found: Smoke detector (Zone 4, 2nd floor corridor east) was dirty (HVAC dust/airflow), causing a trouble signal at the panel.
   B) Fixed: Cleaned the smoke detector and tested it with smoke aerosol; it alarmed and restored.
   C) Status: Working; restored to normal operation.
2) Checked: Intrusion – Zone 4 trouble.
   A) Found: Motion detector (Zone 4, Back hallway) failed to respond (end of life), causing a zone trouble at the panel.
   B) Fixed: Replaced the motion detector (qty 1) and walk-tested it; it reported to the panel.
   C) Status: Working; restored to normal operation.
3) Checked: Access control – Lobby door not unlocking.
   …
```

### 5.4 One renderer, proven twice

* The renderer exists in **two** places: PHP (`app/TaskCards/TaskCardText.php`, the authority: it writes the stored note) and TypeScript (`src/taskCards/text.ts`, the live preview). They must agree character for character.
* O1 generates `tests/Fixtures/task-cards/golden.json` by running v4's own `notesText()` (a small Node harness `scripts/export-task-card-golden.mjs` that loads `v4src/lib.js` + `v4src/app.js`'s pure functions) over a scenario list: the three assigned tasks and the added task from `lib.js`, every device family × every service type (≥ 80 cases), `Other` in each slot, `No issue found`, an `asks_part` fix, new unit, new device type, details on every step, and every reason variant. T1 copies the same file into `__tests__/fixtures/`. Pest and Jest both assert exact equality; a change to either renderer that is not mirrored fails both.

---

## 6. Flags

All default **off**; all independent of EAS; nothing for tenant 2.

| Side | Name | Meaning |
|---|---|---|
| Office | `GUIDED_TASK_CARDS_ENABLED` (default false) → `config('tech_sync.task_cards.enabled')` | Master. |
| Office | `GUIDED_TASK_CARDS_TENANT_IDS` (default empty = no tenant) → `config('tech_sync.task_cards.tenant_ids')`, parsed with the same code as `guided_chips.tenant_ids` (`config/tech_sync.php:213-225`: comma list, optional brackets and quotes, positive integers) | Tenant allowlist. Staging = `3`. |
| Office | `TechSyncFlags::TASK_CARDS = 'tech_sync.task_cards.enabled'` and `app/TaskCards/TaskCards.php` | `enabledFor($tenant)` = master on **and** tenant listed **and** `tech_sync.guided_notes.enabled` on. `enabledForClient()` additionally needs header `X-Tech-Task-Cards: 1` (mirrors `GuidedChips::CAPABILITY_HEADER` / `enabledForClient`). `enabledForCurrent()` for browser routes (Settings) skips the header. |
| Office | alias `task-cards` → `EnsureTaskCardsEnabled` (`bootstrap/app.php`), `task-cards.section` for the Settings page section | 404 for every caller unless enabled for the bound tenant. |
| Tech | `EXPO_PUBLIC_GUIDED_TASK_CARDS_ENABLED` (default off) in `src/taskCards/flag.ts` | Same parse as `flag.ts`: unset or empty = off, on only for `1`, `true`, `yes`, `on` (trimmed, lower-case), static `process.env.EXPO_PUBLIC_*` access. |
| Tech | `EXPO_PUBLIC_GUIDED_TASK_CARDS_TENANT_IDS` (default empty = no tenant) | Comma list of tenant ids; the phone is "on" only when the session tenant (`src/session/localScope.ts` scope) is listed. |
| Tech | `isTaskCardsEnabled()` = flag on **and** tenant listed **and** `isGuidedNotesEnabled()` | Gate used everywhere. `taskCardsCapabilityHeaders()` returns `{ 'X-Tech-Task-Cards': '1' }` only when enabled, spread into every tech request in `src/net/techHttp.ts` like `guidedChipsCapabilityHeaders()`. |

**Rules**
* Flag on, tenant listed, library pull accepted → the card flow **replaces** the current guided walkthrough for tickets with a walkthrough (S11). If the T03 chips flag is also on, cards win; the chip data keeps syncing and is simply not used.
* Flag off, tenant not listed, header missing, or library never pulled → main's behaviour, **byte for byte**: no new request names the new entities, no new header, no new keys survive the sanitizer, the new tables are untouched, `ticket/[id].tsx` renders exactly as on main. Test it (section 7, "flag off" lists).
* `eas.json` gets nothing. Staging builds turn the tech flags on through the local env / build secrets only when Teejay says so; **production flag changes and EAS builds need Teejay's go.**
* No tenant 2: both lists default to empty; the seed, import and backfill commands refuse an unlisted tenant; no test or fixture uses tenant 2.

---

## 7. PR-sized units, in order

Five PRs, each against its repo's `main`, each small enough to review alone, each shipping dark behind the flags in section 6. No unit merges, deploys or flips a flag without the standing go from Teejay. Dependencies: **O1 → O2 → O3** (O3 needs only O1 and may run beside O2), **T1** needs only O1's seed JSON and golden fixtures (not the server), **T2** needs O1 + O2 on staging tenant 3.

### O1 — Backend: library, schema, seed, renderer (Office)

*Delivers:* the 9 library tables (3.2) with RLS and constraints; models; flag plumbing (`config/tech_sync.php` `task_cards`, `TechSyncFlags::TASK_CARDS`, `app/TaskCards/TaskCards.php`, alias `task-cards`); `TaskCardLibrary` (list resolution), `TaskCardText` (renderer, 5), `TaskCardAnswers::normalize` (4.2 shape); `resources/task-cards/task-card-library.json` + `docs/task-cards/v4-lib.js` + the two export scripts; `task-cards:seed`; the `task_card_library` pull entity (4.1, library only); golden fixtures (5.4).
*Does not touch:* `guided_note_*`, `task_guided_notes`, any T03 code path, push.

Tests (Pest unless noted):
1. Migration up/down; every CHECK and unique index rejects its bad row (duplicate active label per kind, `good`+`follow_up`, `asks_part` on a non-fix, option kind ≠ phrase kind, placement scope rules); RLS: tenant B cannot see tenant A rows; composite FKs.
2. Seed: dry run writes nothing and reports counts (9 / 20 / 130 / 61 / 65 / …); real run inserts; re-run inserts nothing and reports `skipped_existing`; an admin-edited label survives a re-run; refusals `FLAG_OFF`, `TENANT_REQUIRED`, `TENANT_2_REFUSED`, `TENANT_NOT_LISTED`, `PRODUCTION_FLAG_REQUIRED`, `TENANT_NOT_FOUND`, `SEED_FILE_INVALID` each exit 2 with one JSON line; **tenant 2 is hard-refused**, any tenant not on `GUIDED_TASK_CARDS_TENANT_IDS` is refused, and with `APP_ENV=production` it refuses unless `--production` is passed (Pip 2026-12-07), with a Pest test for each refusal.
3. Seed content equals the mockup: a test loads `v4src/lib.js` via the export script and asserts every device row, alias list, system list, condition predicate/effect, fix template, verify suffix, status flag and list order made it into the tables.
4. Resolution: for every family × service type, the condition/cause/fix/verify/status lists equal the v4 functions' output (generated expectations); issue-likely ranking; overlay replaces family fixes; Maintenance overlay is its own.
5. `TaskCardText`: the golden file, exact string equality, ≥ 80 cases.
6. `TaskCardAnswers::normalize`: accepts the wire example; rejects unknown keys, a missing step, `other` too short (`tooShort`), part name missing when `asks_part`, qty < 1, details of one word; accepts `none` + `auto`.
7. Pull entity: **flag off → 200 with the entity in `meta.dropped_entities` (reason `unknown_entity`) and no rows; flag on but tenant not listed → same; listed but no header → same; all three on → the full set**. With the flag off the existing `guided_note_phrases` / `guided_note_questions` / main pull responses are byte-identical to a stored snapshot from main (`5970dd4224cb8ae62ec608596222d23b10b1c64f`).
8. Tenant isolation of the pull and of `bare_words`.

### O2 — Backend: equipment units, card record, history API, sync keys (Office)

*Delivers:* `equipment_units`, `task_cards`, `tasks.client_uuid`, `tasks.equipment_unit_id` (3.6, 3.7); `task-cards:backfill-units`; push ops `equipment_units.add`, `tasks.add` and `notes.add` + `guided.card` with the full server pipeline (4.2); pull entities `equipment_units` and `equipment_unit_history`; the `card_*` and `equipment_unit_id` keys on pulled tasks; the history routes (tech and office, 3.8); the `X-Tech-Task-Cards` capability header handling; activity-log lines.

Tests (Pest):
1. Migration and RLS; `task_cards` unique per task; `equipment_units` unique `client_uuid`; composite FKs; set-null behaviours.
2. Backfill: points and individual devices become units, count devices do not; idempotent; dry run; refuses an unlisted tenant (and tenant 2).
3. `equipment_units.add`: happy path; replay returns the same row; `client_uuid_taken` clash; site out of scope → `not_assigned`; new type label creates one PENDING_REVIEW type and a second add of the same label reuses it; location `ok` rejected.
4. `tasks.add`: assigned tech with an open visit creates a `visit` task with `client_uuid`; replay no-op; not assigned / no visit rejected; a 2-word title rejected.
5. `notes.add` + `guided.card`: creates the Resolution note (task_id set) and the `task_cards` row with the stored `found_text/fixed_text/status_text/fix_label`; re-save updates in place (`saves` = 2, one note); replay by `client_uuid` returns the stored outcome; incomplete → `guided_card_incomplete`; photo rule matrix (`auto` × good/not-good status, `required`, `optional`) and `photo_required`; unknown task/unit uuid → retryable `parent_not_found`; archived phrase → renders from `snap`; `edited: true` keeps the phone's text as the body but history lines stay generated; unit linked → `equipment_unit_id` set; new device type label stored; T03 `guided.answers` payload still handled by `GuidedNotePush` unchanged.
6. History: per-unit order, 24-month / 12-visit cap on the pull entity, `history_count`/`last_visit_on`, repeat counting by `condition_key` (3 in 12 months → `count 3`, a relabel does not split it, `none`/`other` never counted, a visit 13 months ago not counted), online route pagination with `before`, site out of scope → 404, flag off → 404.
7. **Flag-off regressions:** with the flag off, headerless, or an unlisted tenant: the new ops are rejected the way main rejects unknown ops, a `guided.card` key is `invalid_payload`, pulled tasks have exactly main's keys, history routes 404. A snapshot of the full pull and a `notes.add` guided T03 push compared with main.
8. No cost field appears in any new payload (assert the key set).

### O3 — Settings editor (Office)

*Delivers:* `/api/settings/task-cards/*` (3.9) and the React section **Task options** (`resources/js/components/settings/task-cards-section.tsx`, registered in `settings-nav.tsx` / `menu-sections.tsx`, section middleware `task-cards.section`), `task-cards:import-catalog` and the **Import from catalog** button, the PENDING_REVIEW queue with approve / merge, relabel / archive / reorder / place phrases, issue types, reset to seed, preview, audit lines.

Tests: Pest + Vitest (the office's component test setup under `resources/js/components/settings/__tests__`).
1. **Admin-only:** every write route returns 403 for Manager, Office, Technician and Sales and 200 for Admin; reads return 200 for Admin, Manager, Office; `can_edit` is true only for Admin; the UI renders view-only (no inputs, no buttons) for Manager and Office (as `alert-templates.test.tsx` does for `can_edit_channels`).
2. Flag off / tenant not listed → every route and the section 404.
3. Validation: label length and uniqueness, token whitelist `{d}`, archive instead of delete, key immutable on relabel, `merge_into` re-points units, cards and catalog parts then archives, option placement rules, reorder.
4. Import from catalog: dry run counts equal the apply; ambiguous matches are listed and never auto-linked; second run is idempotent; new types are PENDING_REVIEW with `source catalog`.
5. Preview endpoint returns exactly what `TaskCardText` writes for the same inputs.
6. Reset restores the shipped seed rows without removing office-added ones.
7. Tenant isolation; audit line per write; Managers see no cost fields (none exist; assert payload keys).

### T1 — Tech: the flow UI on a fixture (Tech)

*Delivers:* `src/taskCards/` — `flag.ts` (6), `model.ts` (the `TaskCardDraft` type and `stepDone`, `canCont`, `taskComplete`, `needs`, `photoMissing`, `allComplete`, `repeatInfo`, `firstOpen`), `text.ts` (renderer, 5), `library.ts` (the typed library, `condRanked`, `fixList`, `suggestedDevices`, `searchDevices`, `guessDevice`, `unitsFor`), and `ui/` (task card, grids with More… sheet, device search, unit picker, Past service sheet, Assigned-tasks-done, Review, Success), built from the existing parts in `src/guidedNotes/ui/parts.tsx` and the theme tokens. Mounted from `useGuidedTasks.tsx` / `app/ticket/[id].tsx` under `isTaskCardsEnabled()` **using a fixture data source** (the seed JSON plus the Harbor View scenario from `v4src/lib.js`: `SITE`, `ASSIGNED`, `TODAY`) so the card content needs no office data; drafts persist locally; saves go to a stub that records what would be queued. No sync, no sanitizer, no pull, no queue changes.

Tests (Jest + React Native Testing Library; `npm run test`, `typecheck`, `lint` all green):
1. Logic parity: `stepDone` / `needs` / `taskComplete` over a table of cases generated from `v4src/app.js`; `repeatInfo` (12-month cutoff on the same calendar date, today's pick counts, `Other` and `none` do not, `incl` flag, word = first token split on space or `/`).
2. Renderer: the golden file from O1, exact equality.
3. Library functions equal v4's output for every family and service type (generated).
4. One component test per screen S1-S10 asserting the acceptance bullets in 2.3 (text, grid slots, REQUIRED pills, disabled lock states, `Still needed:` text, filler cell, More… sheet groups and search, device search groups, unit list text, new-unit validation, repeat pill wording with and without `(incl. today)`, Past service block text, Review blocks, success bullets and counts).
5. Gating: Complete job disabled until all complete; each blocked reason shown; photo-required statuses block the task; Back / forward keeps answers; changing the condition clears cause, fix, verify; changing device clears unit.
6. Draft persistence: unmount and remount restores task and step.
7. **Flag off:** with the env unset, `''`, `0`, `false`, or the tenant not listed, `app/ticket/[id].tsx` renders the same tree as main (snapshot taken before the change) and nothing from `src/taskCards` is imported at runtime on the render path; the guided flow of main runs unchanged.
8. Visual: the web export (react-native-web, `src/db/open.web.ts` exists) captured at the iPhone size used for the v4 PNGs and compared by eye to `v4-01…v4-10`; any intended difference is listed in the PR. (No pixel-diff gate.)

*Proof on staging tenant 3, not the fixture build (Pip 2026-12-07 12:08):* `isTaskCardsEnabled()` takes the tenant from the server session only, so cards stay off in the fixture/demo build, and that is accepted and expected (the fixture/demo build is not a proof surface). T1's proof runs on a staging build with the tech task-card flags on for tenant 3 only, signed in as a tenant-3 tech: open an assigned ticket, confirm the cards mount (still fed by the fixture data source above, since T1 has no sync), walk S1-S10, and capture the screens for the PR at the v4 PNG size. Jest tests 1-8 still run against the fixture. With the flags unset or tenant 3 not listed, the same staging build shows main's guided flow unchanged. No tenant 2, no production build; any EAS build still needs Teejay's go.

### T2 — Tech: sync wiring and unit history (Tech)

*Delivers:* contract entities and ops in `src/sync/contract.ts`; stores for the library, units and history (4.4) with the `LOCAL_SCHEMA_SQL` additions; pull calls in `src/sync/pullStore.ts` next to the phrase/question pulls (own requests, null cursor, keep the copy on failure); sanitizer additions (4.4); `taskCardsCapabilityHeaders()` spread in `src/net/techHttp.ts`; the real data source replacing the T1 fixture source; the card save + flush (`task_card_saves_v1`) writing `tasks.add`, `equipment_units.add`, `notes.add` with `guided.card`, and the ticket-level `Tech notes` in the 4.3 order, then `closeSteps.ts` and `tasks.complete`; `WAITING_ATTACH_PARENTS` + `'tasks'` under the flag; `dependsOnFailedBatch` handling for the new uuid dependencies; Past service from the stored history with an online `Load older`; success screen counts from stored `history_count`; unit and history purge when a site leaves scope.

Tests (Jest; plus the existing `npm run test:staging` run **against tenant 3 only** when Teejay says staging is up):
1. Contract and sanitizer: the new records and keys survive only with the flag on; with it off they are dropped exactly as on main.
2. Pulls: three entities requested in their own requests; an entity listed in `meta.dropped_entities` keeps the saved copy; the library accepted marks cards active; never requested when the flag is off or the tenant unlisted; headers present only when enabled.
3. Offline end to end on the memory adapter: add a task and a unit offline, take a photo, finish all cards; the queue holds `tasks.add` → `equipment_units.add` → `photos.attach` → `notes.add` → checklist steps → `tasks.complete` → completion ops in that created order; a failed `tasks.add` holds every row naming its uuid; replay of a flushed save queues nothing new.
4. Idempotency: the same save twice queues one op; a re-save replaces the earlier save of that task (as `saveGuidedNote` does).
5. History: Past service renders the stored lines; the badge uses pulled history plus today's pick; `Load older` disabled offline; purge on scope change.
6. The payload sent equals the wire shape in 4.2 (snapshot) and the server's `TaskCardAnswers` accepts it (a contract fixture shared with O2 by copying the JSON example into both test suites).
7. **Flag-off regression:** the sync pass, queue, pull list and storage with the flag off equal main's (snapshot from `b756c32be52f877f02103d63bdf8c1eb47d42341`).

---

## 8. Rollout and verification (no production action without Teejay's go)

1. O1 → O2 → O3 merged dark (flags off). Migrations are additive; down migrations tested.
2. Staging: set `GUIDED_TASK_CARDS_ENABLED=true` and `GUIDED_TASK_CARDS_TENANT_IDS=3` (staging env only), run `task-cards:seed --tenant=3 --dry-run`, then for real; `task-cards:backfill-units --tenant=3 --dry-run`, then for real; optionally `task-cards:import-catalog --tenant=3 --dry-run`. **All test data on tenant 3.**
3. T1 and T2 merged dark. A staging build with the two tech flags on for tenant 3 (a staging build is not an EAS production build; any EAS build still needs Teejay's go).
4. Walk the v4 scenario on tenant 3 with a real device offline and online: three assigned tasks (fire / intrusion / access), an added nurse-call task with a new unit, a photo, Review, Complete; check the notes against 5.3, the unit history, and the repeat badge after seeding two earlier visits on one unit.
5. Production only on Teejay's go: office flag + tenant list, seed, backfill, then the tech build. Rollback is flag off (the data stays).

---

## 9. Open questions (each has a default the builders use unless told otherwise)

1. **One note per task, or one combined note per ticket?** T03 keeps one Resolution note per task updated in place; v4's preview shows all tasks together. *Default:* one Resolution note per task (its own `n)` block) plus a separate ticket-level `Tech notes` Discussion note (4.2); the Review and success screens show them joined, matching v4.
2. **Do tech-added tasks become real `tasks` rows?** *Default:* yes, via `tasks.add` (needed for the note's `task_id`, photos and unit history). The alternative (notes only, no task row) cannot take photos or appear on the ticket's task list.
3. **Unit identity: new `equipment_units` or reuse `points` / `devices`?** `devices` are counts and `points` are panel programming rows, neither is one physical device. *Default:* new `equipment_units`, backfilled from `points` and individual `devices`, linked back by `point_id` / `device_id`.
4. **How does a task arrive "linked from ticket"?** Nothing links a task to a device today. *Default:* new `tasks.equipment_unit_id`, filled only by the backfill rule (the ticket lists exactly one device that maps to exactly one unit); an office UI to set it is a later task.
5. **Nurse call, intercom, CO and environmental systems have no `systems` row** (`TicketCatalog::TRADES` allows only Fire, Intrusion, Video, Access). *Default:* do not widen `TRADES`; units carry their own `system_key` and may have no `system_id`; "At this site" systems = trades of the site's systems ∪ `system_key`s of its units.
6. **Admin-only Settings edit vs #640.** #640's `walkthrough/*` and `task-notes/phrases` writes are `page:settings,edit` (Admin and Manager), which contradicts Teejay's rule. *Default:* T04's Task options writes are Admin-only (3.9); T04 does not change #640's routes. Decide separately whether to tighten them.
7. **History depth on the phone.** *Default:* 24 months, 12 visits per unit pulled; older visits online through `Load older`; the repeat window is 12 months.
8. **"Visits on record" counting and the `⚑` glyph.** *Default:* count distinct tickets including this one; keep v4's `⚑ New device type …` line, and the builder checks that the office ticket-note view, print and email render U+2691, falling back to `[Flag]` if not.
9. **Tech notes length rule.** v4 has no gate. *Default:* the Add-detail rule (≥ 2 meaningful words) when non-empty.

---

## Appendix A — Screenshot index (all in `/workspace/vt-ref/task-cards-mockup/`, zipped in `WALK-T04-mockups.zip`)

| File | Screen | Spec |
|---|---|---|
| `v4-01-fire-task.png` | Assigned task 1, Found open, condition grid, locked footer | S1 |
| `v4-02-intrusion-task.png` | Task 2, linked unit, Past service + repeat pill | S2 |
| `v4-03-access-task.png` | Task 3, unit linked from ticket, last assigned task footer | S3 |
| `v4-04-added-task-system-picker.png` | Added task, which system, suggestion | S4 |
| `v4-05-review.png` | Review and completion notes preview | S5, 5.3 |
| `v4-06-more-dropdown.png` | More… sheet, search | S6 |
| `v4-07-device-search.png` | Device type-ahead | S7 |
| `v4-08-link-unit.png` | Which unit, add new unit | S8 |
| `v4-09-past-service.png` | Past service sheet, repeat pill | S9 |
| `v4-10-success.png` | Job completed, equipment history | S10 |
| `v4-ref-1-real-ticket-vs-v4.png`, `v4-ref-2-real-header-vs-v4.png` | Real app chrome next to v4 (fidelity references) | 1.1 |

`task-cards-mockup-v4.html` is self-contained: open it in a browser, tap through, **Reset demo** restores the three assigned tasks.

## Appendix B — Where each mockup source lives

| Mockup (`v4src/`) | Becomes |
|---|---|
| `lib.js` `SYSTEMS`, `FAM`, `DEVICE_ROWS`, `CP`, `FXP`, `VFP`, `SVC`, `GOOD`, `REASONS`, `FLAG`, `PHOTO_REQ`, `ISSUES`, `CATS` | Seed JSON → library tables (3.3) |
| `lib.js` `SITE`, `ASSIGNED`, `TODAY` | T1 fixture (Harbor View, three assigned tasks, six history visits); not seeded |
| `app.js` `stepDone`, `canCont`, `needs`, `taskComplete`, `allComplete`, `repeatInfo`, `condRanked`, `fixList`, `suggestedDevices`, `devMatch`, `searchDevices`, `guessDevice` | `src/taskCards/model.ts`, `library.ts` (and PHP ports where the server needs them: `devMatch` for catalog import, validators in `TaskCardAnswers`) |
| `app.js` sentence functions (`checkedS`, `foundS`, `fixedS`, `statusS`, `reasonP`, `actionP`, `notesLines`, `notesText`) | `src/taskCards/text.ts` and `app/TaskCards/TaskCardText.php` (5) |
| `app.js` UI (`taskScreen`, `stepOpen`, `grid`, `optGrid`, `topN`, sheets, `reviewScreen`, `moreScreen`) | `src/taskCards/ui/*` |
| `style.css` | Not copied; the app uses `src/theme/tokens.ts` and the parts in `src/guidedNotes/ui/parts.tsx` |

## Appendix C — Baselines this spec was read against

* Tech: `b756c32be52f877f02103d63bdf8c1eb47d42341` (main). Office: `5970dd4224cb8ae62ec608596222d23b10b1c64f` (main, includes #640 and #643). Reading was done with `git show <sha>:<path>`; no repo was modified. If either `main` has moved when a unit starts, the builder re-checks the cited paths and lines and notes any drift in the PR.
