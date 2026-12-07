# SITE-WALK-SYSTEMS: techs add systems, panels, sub-equipment and points from the site walk (spec v1, APPROVED)

**Status: v1 APPROVED by Teejay, Dec 7, 2026, 9:45 AM PT ("Approved", after Pip's recommendations).** The answers to the open questions are recorded in section 16 (Q1 to Q10) and applied through the spec. Written read-only: no repo was changed while auditing, no tenant 2 data was touched. **Nothing is built yet.** Build order: after the current WALK-T04 units (section 14). All names, serials and part numbers in the mockups are fake and tagged "(example)".

Teejay's words (9:13 AM PT): *"As a technician, I should be able to add the main panel and equipment to a site. If I go to a service call and the customer has fire, access, video, intrusion and other, I should be able to add those equipment panel and points/zones to the site without the office. This would all be part of the purpose of a site walk."*
Added 9:17 AM PT: *"Require photos of the main panels and control boards and optionally devices and keypads etc."*

| | |
|---|---|
| Tech repo baseline | `teejaymurone89/veratracks-v2-tech-app` main `a7dfa9197b01aeb9ba6da63635b5312969dd0ff4` |
| Office repo baseline | `teejaymurone89/veratracks-v2` main `223fb5bb3bed10be07abc437960a55915055e9fc` |
| Mockup | `site-walk-systems-mockup.html` (clickable, one file), `png/` (22 shots) |

Note on the screenshot: Teejay's screenshot (T-1008, Tbm Fire & Security, Panel step) could not be opened by this run (private attachment). Its text matches the code string at `src/walkV2/WalkV2Screen.tsx:181`, which is the dead end it shows. The mockup header copies that ticket's wording and the r3 walk look from the earlier equipment walk r3 mockups.

---

## 1. The 5-line design

1. **The Panel step becomes "Systems".** An empty site shows **Add system**. The tech picks a type (fire, intrusion, access, video, nurse call, intercom, other or a company type), names it, picks the main panel from the catalog (free-text fallback offline), and adds serial, firmware, location and monitoring.
2. **Sub-equipment and points hang under the panel.** Power supplies, NACs, expanders, keypads, readers, cameras, NVRs and communicators are sub-equipment. Points and zones are single adds or a **bulk add** of sequential addresses.
3. **Photos are required for the main panel and each control board, optional for everything else.** The rule set is per system type in a new Admin-only Settings section, with a reason-coded skip (approved, Q5). Offline, the photo only has to be captured on the phone. Save system and Finish walk are blocked until the required photos exist or are skipped with a reason.
4. **Records are live immediately, no approval.** They are written through the sync ops that already exist (`systems.add`, `devices.add`, `zones.add`, `points.add`) plus a few additions, stamped `source = tech_walk` with the tech, the ticket and an audit line. The office sees them flagged "Added by tech", and can edit, merge duplicates or mark them reviewed.
5. **Offline-first with the existing patterns.** Local `client_uuid` ids, a persisted draft (today's v2 walk keeps its draft only in memory), ops queued parent-first with `system_client_uuid`, `parent_pending` retries, and the pull swaps in server ids. Everything stays off by default and on for tenant 3 only on staging.

---

## 2. What exists today (with references)

### 2.1 Two walks already exist, and neither does what Teejay asked

| | **A. Site "Equipment walk" (older, WALK-T01 / EQ-T01 era)** | **B. Ticket "Equipment walk" v2 (the screenshot)** |
|---|---|---|
| Entry | Site detail row, `app/(tabs)/sites/[id]/index.tsx:181`, gated by `equipmentWalkEnabled()` (`src/walk/flag.ts`, `EXPO_PUBLIC_EQUIPMENT_WALK_ENABLED`) | Ticket Tools sheet tile `tl-walk`, `src/components/workOrder/ToolsSheet.tsx:76`, opened at `app/ticket/[id].tsx:696`. Needs `equipmentWalkV2Enabled()` (`src/walkV2/flag.ts`) and ticket page R7 |
| Can add a system? | **Yes.** `app/(tabs)/sites/[id]/walk-system.tsx`, drafts in `src/walk/walkDrafts.ts`, queue rows in `src/walk/walkOutbox.ts:82` (`systems.add`) and `:104` (`devices.add`) | **No.** Panel step only picks an existing system: `WalkV2Screen.tsx:181` shows "This site has no systems on the office yet. Points need a system on the site to sit under." |
| Limits | Four trades only (`WALK_TRADES`, `walkDrafts.ts:26`: Fire, Intrusion, Access, Video). A panel from the **catalog is required** (`walkOutbox.ts` hold `needs_panel`). No points or zones, no photos, no bulk add | Points are **count lines** (24x smoke detector at 1st floor) from 48 types in 5 groups (`src/walkV2/pointTypes.config.ts`, `pointTypeCount: 48`: Fire 17, Intrusion 10, Access 7, Video 7, Nurse call 7). Panel details only on an existing system |
| Where it lands | **Live immediately** (flag-gated push, `src/walk/pushFlag.ts`) | Walk object submitted for **office approval** (`WalkService.php:293` submit, `:386` approve). Copy at `WalkV2Screen.tsx:219`: "added ... once the office approves" |
| Offline | Drafts persisted, queued as sync ops with `client_uuid`, parent-first order | REST only (`src/walkV2/api.ts`, `sendWalk.ts`). **The draft is an in-memory Map** (`WalkV2Screen.tsx:92`, `const kept`), so an app kill loses it |
| Server flags | `tech_sync.equipment_push` (`config/tech_sync.php:114`) | `equipment_walk.v2_enabled` (`config/equipment_walk.php:16`, env `TECH_EQUIPMENT_WALK_V2_ENABLED`), plus `equipment_walk_push` |

Per the Dec 2 flag inventory (the team's flag inventory, not re-checked live today): `TECH_SYNC_EQUIPMENT_PUSH`, `TECH_SYNC_EQUIPMENT_WALK_PUSH` and `TECH_SYNC_ZONE_POINT_EDIT` were on in prod and staging; `TECH_EQUIPMENT_WALK_V2_ENABLED` was off everywhere. `eas.json` `production` already sets `EXPO_PUBLIC_EQUIPMENT_WALK_ENABLED`, `..._TECH_EQUIPMENT_WALK_V2_ENABLED` and `..._TECH_SYNC_EQUIPMENT_PUSH_ENABLED` to true; `staging-central` has the push and zone-point-edit flags but not the walk flags. The comment at `src/walkV2/flag.ts:2` ("in no eas.json profile") is now stale. **Pip should confirm which of these a build actually carries before QA.**

### 2.2 Tech app: data, sync, photos

| Area | What it does today | File |
|---|---|---|
| Site/system model | Pulled `sites` record with nested `systems` -> `devices`, `zones`, `points`. `TechSystem.kind` is only `fire`, `intrusion`, `other`; `systemGroup(trade)` maps to fire, intrusion, access, video, other. Phone-added rows carry `clientUuid` | `src/sites/siteModel.ts`, `src/data/workOrder.ts:106` |
| Offline ids | `newClientUuid()`; add ops carry `client_uuid`; a device or zone under a phone-added system names it by `system_client_uuid`; the server answers retryable `parent_pending` until the system arrives | `src/sync/recordMutations.ts`, `src/sync/contract.ts:322`, `src/walk/walkOutbox.ts:7-23`, `src/sync/batchOrder.ts` |
| Queue ops the phone may send | `systems:add/update`, `devices:add/update`, `zones:add/update`. **`points:add` and `points:update` are not in the phone's allow-list.** `communicator` and `installed_on` are not sendable either | `src/db/sanitizer.ts:679-684` |
| Zones | Zone list with edit and "Add zone" (needs push flag and `zone_point_edit`), 8 zone types, number 1 to 999, no remove | `src/zones/zoneEdits.ts`, `src/components/workOrder/ZoneEdit.tsx` |
| Catalog | `GET /api/tech/equipment/catalog/search`, ACTIVE parts only, no prices, **online only** ("the office contract has no offline catalog") | `src/parts/partsCatalog.ts:5`, `src/walk/WalkCatalogPicker.tsx` |
| Photos | Upload queue with presign and complete. `photos:attach` parent is `tickets` or `task_checklist_items` only; any other parent is a final `unsupported_parent`. Walk v2 photos go through the walk REST tag (`target` point or panel) and need a **server** system id | `src/sync/attachParent.ts:32`, `src/walkV2/api.ts` |
| Flags | Phone env flags as listed in 2.1 plus `EXPO_PUBLIC_TECH_ZONE_POINT_EDIT_ENABLED` (`src/zones/zonePointFlag.ts`) | `eas.json` |

### 2.3 Office: models, endpoints, permissions

| Area | What it does today | File |
|---|---|---|
| Tables | `systems(trade varchar(40), name, panel_mfr/name/pn, serial, location, installed_on, firmware, communicator, verified, last/next_inspection)`, `devices(name, mfr, pn, qty, mode individual/count, location, serial, warranties ...)`, `zones(zone, label, type)`, `points(point, address, type, device, location, zone, notes)`. `client_uuid` added to systems and devices, then zones and points. **No `source`, `created_by`, review, photo or walk columns on any of the four** | `database/migrations/2026_11_04_000200_create_customer_domain_tables.php:123-200`, `2026_11_21_090000_add_tech_field_adds.php`, `2026_11_24_090000_add_client_uuid_to_zones_and_points.php` |
| System types | `TicketCatalog::TRADES = ['Fire','Intrusion','Video','Access']` is the only allowed `systems.trade` for tech adds (`EquipmentRules.php:30`). A per-tenant `system_types` table exists (five defaults: access_control, fire_alarm, video, intrusion, nurse_call), **not linked to `systems`**, used by quotes and the pill colors | `app/Tickets/TicketCatalog.php:72`, `app/Quotes/Wizard/SystemTypes.php:42`, `app/Models/SystemType.php`, migration `2026_11_26_100000_create_system_types_table.php` |
| Tech create ops (already built) | `systems.add`, `devices.add`, `zones.add`, `points.add` (and the four `.update`) on `POST /api/tech/sync/push`: scope check, `client_uuid` replay, `client_uuid_taken`, one `sites` activity line per write, parent by `system_id` or `system_client_uuid` | `app/TechSync/Push/EquipmentPush.php` (KEYS `:48-70`, `parentSystem :198`, `addZone :233`, `addPoint :253`, `inScope :389`), contract `docs/backend/tech-sync-field-t01.md`, `docs/backend/zone-point-push.md` |
| Field rules | `systems.add` **requires `panel_catalog_part_id`** (an ACTIVE catalog part). Raw `panel_mfr`, `panel_name`, `panel_pn` are prohibited. New catalog parts start `PENDING_REVIEW`, so a tech cannot invent one | `app/AccountSetup/EquipmentRules.php:31,103`, `docs/backend/g6-catalog-pending-review-contract.md` |
| Flags | `tech_sync.equipment_push`, `equipment_walk_push` (zones.add/points.add), `zone_point_edit` (the update ops), all global env booleans, default off | `config/tech_sync.php:114-128` |
| Batch size | Up to 100 mutations per push | `config/tech_sync.php:59` |
| Walk v2 REST | `/api/tech/equipment-walks...` behind `tech.screen:site_walk`; office review at `/api/sites/{site}/equipment-walks/...` behind `page:sites,edit`. **Approve writes `devices` only for an exact ACTIVE catalog part number, otherwise the point is "unmatched" and stays on the walk. Walk points never become `points` or `zones` rows** | `routes/tech.php:158-169`, `routes/web.php:427-432`, `app/EquipmentWalk/WalkService.php:386-480` |
| Scope | A tech can write only to sites in `TechScope::siteIds()`: the sites of their in-window assigned tickets and visits (14 days either side). Otherwise `not_assigned`. This fits "I'm on a service call" exactly | `app/TechSync/TechScope.php`, `EquipmentPush.php:389` |
| Permissions | Push ops are screen-gated: `systems/zones/points/devices` need the `tickets` screen (`RoleCatalog::screenForOp`, `:108`); walk v2 needs the `site_walk` screen (`techScreens`, `:131`: Admin, Manager, Office, Technician, Sales). Office edits need `page:sites,edit` + `crm.edit` and Technicians get 403 (`SiteEquipmentController.php` header). **No per-record-type create/edit/delete capability exists, so any in-scope row can be edited by a tech today** when the update flags are on (guarded only by `office_changed`) | `app/Auth/Permissions/RoleCatalog.php`, `app/Http/Controllers/Sites/SiteEquipmentController.php` |
| Tickets <-> equipment | `ticket_systems` and `ticket_devices` pivots (tickets name systems and devices) | migration `2026_11_21_070000_create_ticket_systems_and_ticket_completion.php`, `app/Tickets/TicketSystems.php` |
| Photos of equipment | **No storage for photos on a system, device, zone or point** (no match in app or migrations). The only equipment photos are walk-v2 tags (`equipment_walk_photos`) | `database/migrations/2026_11_29_180000_create_equipment_walks_tables.php` |
| WALK-T04 devices | `equipment_units` (per-unit identity for task-card history) is **spec only**: no match in either repo at the baseline SHAs. T04 open item 5 says to leave `TRADES` alone and give units their own `system_key` | `task-cards/WALK-T04-SPEC.md` in this repo (section 4, `equipment_units`; open item 5) |

### 2.4 The gaps, in one list

1. Walk v2 cannot create a system, so an empty site is a dead end (`WalkV2Screen.tsx:181`).
2. Walk A can, but needs a catalog panel, allows four trades, has no sub-equipment taxonomy, no points, no photos.
3. System types: nurse call, intercom, other and company types cannot be created by a tech (`TRADES`), and `systems` has no link to `system_types`.
4. No free-text panel (manufacturer + model) path, and the catalog is online-only.
5. `points.add` exists on the server but not in the phone's allow-list. No bulk add anywhere.
6. No `source`, `created_by`, `walk` or review columns, so the office cannot tell tech-added from office records or merge them.
7. No photo storage on equipment, no required-photo rules, no skip reasons.
8. Walk v2 draft is in memory only, and v2 is online-REST, not offline-first.
9. Walk v2 sends everything to approval, which contradicts "without the office".
10. No create/edit/delete capability per role for site equipment.

---

## 3. Scope and rules

- **In:** add systems, main panel or controller, sub-equipment, points and zones, photos; offline; duplicate warning; office review and merge; per-role permission; Admin photo rules; flags.
- **Out:** editing or deleting existing office records from the phone (techs add only, never delete; editing becomes a per-role permission later, Q3), an offline catalog snapshot (later follow-up, Q7), floor plans, customer portal changes, pricing, anything on tenant 2.
- Rules every unit keeps: flags default off and flag off equals main byte for byte; staging test data on **tenant 3 only**; no demo-seed, workflow or `.github` change; no IAM; no secrets; full 40-character SHAs; managers see no cost fields (none are involved here).

---

## 4. Data model

### 4.1 System types

A system has a **`system_type_key`** (new nullable column on `systems`, matches `system_types.key`). `trade` stays for old code and is filled from the type (`Fire`, `Intrusion`, `Access`, `Video`; **`Other`** for nurse call, intercom, other and company types). Seed more `system_types` rows lazily per tenant, as `SystemTypes::ensure()` already does for the five: add `intercom` and `other` (nurse call exists). **Company types** are added by an Admin in the type catalog in Settings (rows with `status ACTIVE`, archive-only). **CO / gas** and **Gate operator** are seeded as optional company types that **start disabled** (`status ARCHIVED` until an Admin enables them), so the default picker is the seven types only (Q8). This keeps WALK-T04's choice not to widen `TicketCatalog::TRADES` (open item 5) while making the types real.
Coordinate with T04: its units already carry their own `system_key`; they should read `systems.system_type_key` once it exists.

| Type (tech label) | `system_type_key` | `trade` | Notes |
|---|---|---|---|
| Fire alarm | `fire_alarm` | Fire | |
| Intrusion | `intrusion` | Intrusion | |
| Access control | `access_control` | Access | |
| Video / CCTV | `video` | Video | |
| Nurse call | `nurse_call` | Other | |
| Intercom | `intercom` | Other | new default row |
| Other | `other` | Other | the tech types a name; stored in `systems.name` and `system_type_label` |
| Company type | custom key | Other | added in Settings; `co_gas` and `gate_operator` are seeded disabled |

### 4.2 Systems and the main panel

The panel stays on the `systems` row (as today), extended:

| Field | Source | Rule |
|---|---|---|
| `name`, `location`, `serial`, `firmware` | tech | name required, others optional (max 255 as today) |
| Panel part | `panel_catalog_part_id` **or** free text `panel_mfr_text` + `panel_model_text` | one of the two required. Free text stores `panel_source = 'custom'`. The office matches it to the catalog later (same idea as walk v2 "Unknown part"). Today's server prohibits raw panel text; this is a **new tech-only key pair** that fills `panel_mfr` and `panel_pn` with `panel_source custom` |
| Monitoring | `communicator` (exists), `monitored` bool, `monitoring_note` | chips: Not monitored, Cellular, IP, Phone line. No account numbers or codes from the phone (those stay in Settings > Site communicators and codes) |
| Provenance | `source`, `created_by_user_id`, `source_ticket_id`, `walk_client_uuid` | new columns, see 4.5 |
| Photos | `equipment_photos` (4.6) | see section 5 |

### 4.3 Sub-equipment

Stored as `devices` rows (existing table, existing `devices.add`), with one new nullable column **`role`** and two optional ones, `address` (module address, port or IP) and `firmware`:

| System type | Sub-equipment `role` values (chips in mockup 07) | Counts as a control board for photos |
|---|---|---|
| Fire alarm | `power_supply`, `nac_booster`, `loop_card`, `expander`, `annunciator`, `keypad`, `communicator`, `battery_cabinet`, `other` | `loop_card`, `expander` (optional by default, see 5.2) |
| Intrusion | `expander`, `keypad`, `communicator`, `power_supply`, `siren_driver`, `other` | `expander` |
| Access control | `door_controller`, `reader`, `power_supply`, `expander`, `elevator_interface`, `other` | `door_controller` (each one) |
| Video | `nvr`, `dvr`, `encoder`, `poe_switch`, `camera`, `monitor`, `other` | `nvr`, `dvr` (each one) |
| Nurse call | `master_station`, `power_supply`, `gateway`, `other` | `master_station` |
| Intercom | `master_station`, `door_station`, `power_supply`, `other` | `master_station` |
| Other / company | `other` plus Admin-defined roles | Admin-defined |

A device is catalog-linked when picked from the catalog (`catalog_part_id`) and name-only otherwise (`devices.add` already allows a name with no part). Quantity uses the existing `qty` and `mode`.

### 4.4 Points and zones

| What the tech enters | Becomes | Why |
|---|---|---|
| One addressed point (smoke at L1-015, zone Z3) | one `points` row via `points.add` | The office Points tab lists `points` (`address`, `device`, `location`, `zone`) |
| Bulk add of sequential addresses (12 smokes, L1-001 to L1-012) | N `points` rows, one `points.add` each, each with its own `client_uuid` (idempotent) | A bulk of 250 is three pushes of 100 (`max_mutations`) |
| Zone-based systems (conventional fire, intrusion) | `zones` rows via `zones.add` (zone number, label, type) | Matches `ZONE_TYPES` and `zoneEdits.ts` |
| A quantity with no addresses (24 horn/strobes, "all exits") | one `devices` row, `mode count`, `qty` | No per-address identity to record |

Device types per system type reuse the walk-v2 list (48 types in 5 groups, `pointTypes.config.ts`) and add **Intercom** and **Other** groups, so the type chips are: Fire: smoke, heat, pull, duct, beam, waterflow, tamper, monitor module, control module, relay, CO, horn/strobe, speaker/strobe, annunciator. Intrusion: door contact, window contact, motion, glass break, keypad, siren, panic, water, temperature, overhead door. Access: card reader, door controller, strike, mag lock, REX, door position, power supply. Video: dome, bullet, PTZ, NVR, encoder, PoE switch, monitor. Nurse call: pillow speaker, patient station, pull cord, dome light, staff station, master station, code blue. Intercom: door station, video door station, master station. Other: free text. `points.type` is `varchar(255)` and `zones.type` `varchar(80)`, so no schema change is needed for the labels; **add `points.add` to the phone allow-list** (`sanitizer.ts:679`).
Optional point photo: a tech may photograph any point, keypad, reader or camera (optional). Required photos are only for the main panel and control boards.

### 4.5 Provenance, review and audit (new columns on `systems`, `devices`, `zones`, `points`)

| Column | Meaning |
|---|---|
| `source` | `null` = office or old, `tech_walk` = created from the walk. (Existing activity lines already say `tech_sync`; this is queryable on the row.) |
| `created_by_user_id` | the tech |
| `source_ticket_id` | the ticket the tech was on |
| `walk_client_uuid` | groups everything from one walk |
| `reviewed_at`, `reviewed_by_user_id` | the office "Mark reviewed" |
| `possible_duplicate_of_id` (systems only) | set by the server when type + panel model + serial or room match |
| `merged_into_id` (systems only) | set by the office merge, record kept as a tombstone for the audit trail, hidden from lists |

Every tech write keeps writing its one `sites` activity line (`EquipmentPush::logged`) with the actor, `tech_walk`, the ticket number and the record name. Bulk adds write **one** summary line per push, not 250 (new, to keep the activity feed readable).

### 4.6 Photos (new)

`equipment_photos`: `tenant_id`, `id`, `client_uuid` (unique per tenant), `subject_type` (`system`, `device`, `zone`, `point`), `subject_id`, `slot` (below), `tech_upload_id` / `object_key` (the existing upload), `skip_reason` (nullable), `skip_note`, `taken_at`, `created_by_user_id`, `source_ticket_id`. Either `object_key` or `skip_reason` is set. Tenant RLS and composite FKs as the other equipment tables. Photos are read through the same signed-URL path as ticket photos.
Slots: `panel_exterior`, `panel_open`, `board`, `wiring`, `label_serial`, `battery_date`, `controller_exterior`, `device`, `other`.

---

## 5. Photo rules (Teejay 9:17 AM)

### 5.1 What is required and what is optional

- **Required:** the main panel or controller **and each control board** (a fire panel's main board, an access controller board, an intrusion control board, an NVR or DVR). A system cannot be **saved as complete** and the walk cannot be **finished** until every required photo exists on the phone, or is skipped with a reason (5.4).
- **Optional:** sub-equipment, devices and points, keypads, readers, cameras, power supplies.
- **Suggested shots** (shown as optional tiles, mockups 04 and 11): panel exterior (door closed), open door, board and wiring, labels or serial plate, battery date code.

### 5.2 Defaults per system type (Admin can change them, 5.3)

| System type | Required (default) | Suggested (optional) |
|---|---|---|
| Fire alarm | Panel exterior; Main board (door open) | Board and wiring; Labels and serial; Battery date; NAC power supply board; loop cards |
| Intrusion | Panel exterior; Control board (label legible) | Wiring; Battery date; Keypad |
| Access control | Controller enclosure; Controller board, **per controller** | Wiring and terminals; Label; Reader; Power supply |
| Video | NVR/DVR front; NVR/DVR rear or label (the "board"), **per recorder** | Camera; Switch |
| Nurse call | Master station exterior; Controller board | Station; Power supply |
| Intercom | Master station exterior; Controller board | Door station |
| Other / company type | Panel exterior; Controller board | Anything |

### 5.3 Company setting (new Settings section "Site walk", Admin only)

Mockup 17. Admin-only, matching Teejay's Settings direction (View and Edit switches per section; Admin on; custom roles only what he grants; Manager and Office default View). It holds:
- **Required photos per system type:** a toggle per slot and the scope (per system, per controller, per board, per device kind).
- **Skip:** the reason-coded skip is **on** (approved, Q5; an Admin can turn it off); reasons list (No access, Unsafe to open, Customer said no, No separate board, Other, Admin can add reasons); note required for Other; alert the office on a skip.
- **Techs can:** add systems and equipment from a walk (default on for Technician; **Sales cannot**, Q9). Techs never delete. Editing existing office records is **not part of v1**; it becomes a per-role permission later (Q3). There is no "hold for approval" switch (Q1).
- Stored in a new `site_walk_settings` row per tenant and `site_walk_photo_rules(tenant_id, system_type_key, slot, required, scope, sort)`. A walk in progress keeps the rules it started with (the app snapshots them at walk start through the pull).

### 5.4 Missing-photo and skip behavior

- **States per tile:** Saved on phone (green check), Required and missing (red dashed, "Take photo"), Optional (grey dashed), Skipped (amber, reason shown).
- **Offline:** the photo only has to be **captured locally** (file kept by the existing upload queue). It counts as present at once; it uploads later. Review shows "9 photos are waiting to upload" and Finish stays enabled. The upload queue's own retry and stuck-row handling is unchanged.
- **Save system** (panel form): disabled with "Main board photo needed to save" until the required tiles are done. **Save draft** keeps the draft on the phone (persisted, not sent).
- **Review:** red banner "Can't finish yet" naming the system and the photo, with **Add photo** and **Skip with a reason**. Finish walk is disabled with the reason under it.
- **Skip with a reason** (mockup 13): a radio list, then the tile shows Skipped; the system gets `photo_status = skipped`, shown to the office as a badge and optional in-app alert. A skip can be fixed later by anyone adding the photo.
- **Server stance:** the server **never refuses** a tech-added system for a missing photo (a rejected offline add would lose the tech's work). It computes `photo_status` (`complete`, `pending_upload`, `skipped`, `missing`) from the rules and `equipment_photos`, and flags `missing` to the office. The app blocks the walk; the server records anything that gets through (an old build, a crash).

---

## 6. Walk flow and screens (phone, mockup PNGs)

The walk keeps its four steps (Panel, Points, Photos, Review) and the r3 look. The first step is titled by what is in it.

| # | Screen | PNG | Notes |
|---|---|---|---|
| 1 | Empty state with **Add system** | `01-empty-state.png` | replaces the dead-end hint at `WalkV2Screen.tsx:181`; Next is locked until a system exists |
| 2 | System type picker | `02-system-type-picker.png` | seven types plus company types; shows the required photos for the picked type |
| 3 | Add system, panel catalog search | `03-add-system-panel-catalog-search.png` | catalog results, "Not in the catalog? Type manufacturer and model" |
| 4 | Panel form with required photos missing | `04-...-missing-a.png`, `04-...-missing-b.png` | serial, firmware, monitoring; photo tiles; Save system disabled |
| 5 | Possible duplicate | `05-possible-duplicate.png` | Use existing, Add anyway, Cancel |
| 6 | Panel added | `06-panel-added.png` | Live and New badges, photo count, add sub-equipment, add points, add another system |
| 7 | Add sub-equipment | `07-add-sub-equipment-a.png`, `-b.png` | role chips, part, qty, serial, connection, optional photos |
| 8 | Points list | `08-points-list.png` | by loop, NEW badges, Bulk add, Add point |
| 9 | Bulk add | `09-bulk-add-points.png` | type, first address, how many, loop, location, live preview (clickable) |
| 10 | Add point | `10-add-point.png` | type chips per system, address, zone, location, optional photo |
| 11 | Photos step | `11-photos-step-a.png`, `-b.png` | per system: required first, then suggested shots; missing banner |
| 12 | Review, blocked | `12-review-blocked-missing-photo-a.png`, `-b.png` | counts, New records, blocker with Add photo or Skip |
| 13 | Skip reason | `13-skip-photo-reason.png` | reason-coded |
| 14 | Review ready, offline | `14-review-ready-offline.png` | all required in, photos waiting to upload, Finish enabled |
| 15 | Office: tech-added records | `15-office-view-tech-added.png` | filters, badges, Mark reviewed |
| 16 | Office: merge and audit | `16-office-merge-audit.png` | duplicate merge, photos, audit trail |
| 17 | Office settings: photo rules | `17-office-settings-photo-rules.png` | the Admin-only section |
| 18 | iPad | `18-ipad-systems-and-panel.png` | systems list left, panel, photos and points right |

In the flow, "Back" from Points returns to Systems; Add system is always available at the bottom of the Systems list (not only when empty), so a customer with fire, access, video and intrusion is four adds in one walk.
Existing v2 point-entry UI (48 types, battery, linked reader) is reused for the Points step. **Rule for the builders (Q2):** the v2 "count line" and the new addressed point are one entry screen that writes `devices` (quantity, no addresses) or `points` (addresses), per 4.4.

---

## 7. Offline-first and sync (reuse, do not invent)

Ids and drafts
- Every new system, device, zone, point and photo gets a `client_uuid` (`newClientUuid()`, `src/sync/recordMutations.ts`) when created. That is the local temp id and the idempotency key (`<entity>:<op>:<uuid>`).
- The draft is **persisted** in the local DB (a new `meta` key or table; `src/db/schema.ts` creates tables with `CREATE TABLE IF NOT EXISTS`, so no version bump), replacing walk v2's in-memory `kept` Map. An app kill never loses a walk. This also fixes an existing v2 gap.
- Rules snapshot (photo rules, skip reasons, permissions) is read from the pull at walk start so the walk works offline.

Ops and order (all through `POST /api/tech/sync/push`, queue order by `created_at`, as `walkOutbox.ts:241` already does)
1. `systems.add { client_uuid, site_id, name, system_type_key, trade, panel_catalog_part_id | panel_mfr_text + panel_model_text, serial, location, firmware, communicator, monitored, source, source_ticket_id, walk_client_uuid }`
2. `devices.add { client_uuid, system_client_uuid | system_id, role, catalog_part_id | name, qty, serial, location, address, firmware }`
3. `zones.add` / `points.add { client_uuid, system_client_uuid | system_id, ... }`
4. **`equipment_photos.add { client_uuid, object_key, subject_entity, subject_client_uuid | subject_id, slot, taken_at }`** (new; or `skip_reason`, `skip_note`). Rejected retryable `upload_not_ready` until the file is complete and `parent_pending` until its subject exists, like `devices.add`.
5. **`site_walks.finish { client_uuid, ticket_id, site_id, counts }`** (new, small): writes the summary activity line, optionally a ticket note, and notifies the office. Not required for the records to be live.
- Parent-first ordering uses `system_client_uuid` and the existing `parent_pending` retry (`contract.ts:322`, `batchOrder.ts`). A failed parent holds its children (`dependsOnFailedBatch`).
- Server id reconciliation: the pull returns `client_uuid` on systems, devices, zones and points (already, behind `equipment_walk_push`); the phone swaps the local id for the server id, as `pulledUuidKey` / `settle` do in `walkOutbox.ts`. Photos tied to a local subject keep `subject_client_uuid` until the swap.
- Catalog: **v1 stays online-only** (approved, Q7). Search uses the existing `GET /api/tech/equipment/catalog/search`; offline, the tech types manufacturer and model (free text, Q6) and the office matches it later. An offline catalog snapshot pull key is a **later follow-up**, not in v1.
- Throttles: bulk and photo ops use the same `tech-push` limit. Bulk add is chunked client-side to the 100-per-push cap.

---

## 8. Duplicate handling

- **On the phone, before saving a system:** compare against the site's pulled and local systems. Warn on (same `system_type_key`) and one of: same serial, same catalog panel and same location text, or a name that matches after trimming and case. The sheet (mockup 05) offers **Use the existing system** (the tech then adds sub-equipment and points under it), **Add as a second panel anyway**, or Cancel. A second panel of the same model in a different room is normal and never blocked.
- **Sub-equipment and points:** same device type and address on the same system warns "Address L1-015 is already used by a smoke detector" (like `ZONE_ERR.taken` in `zoneEdits.ts`). Zones and points keep the office's unique-looking rule: the same zone number on a system is blocked client-side and validated server-side.
- **On the server:** a system that matches an existing one on type, panel part and serial or room is still created (live), with `possible_duplicate_of_id` set and a badge for the office. Two offline techs adding the same panel is the case this catches. The office **Merge** (mockup 16) keeps the older record, moves points, devices, photos, notes and `ticket_systems` links to it, and leaves a tombstone with `merged_into_id`.

---

## 9. Office review

- Records are live immediately and visible everywhere (site Equipment tab, tickets, inspections), marked **Added by tech** with the tech, ticket, time and photo count (mockup 15). An Equipment filter chip "Added by tech" and a banner "2 systems added by a tech" appear until reviewed.
- Office actions: Edit (existing EQ-T01 editor, `resources/js/components/sites/equipment-editor.tsx`), **Merge** into another system, **Mark reviewed** (single or all), add a missing photo, match a free-text panel to a catalog part (clears `panel_source custom`).
- Audit trail per record (mockup 16): created by the tech from the tech walk, points and devices added, photos attached, skips with their reasons, later edits by the office.
- **No approval switch** (approved, Q1): records are live the moment they sync, and nothing is held back from quotes, inspections or tickets. Review is only the office marking records reviewed, editing or merging.
- Notifications (approved, Q9): when a walk finishes, an in-app alert goes to **the ticket's office owner and to Dispatch** (counts, skipped photos, possible duplicates), through the existing office alert path. No SMS or email.

---

## 10. Permissions

- **Who can create:** field techs, on sites in `TechScope::siteIds()` (their assigned, in-window service calls). The existing screen gates stay (`tickets` for the ops, `site_walk` for the walk screen; `RoleCatalog.php:108,131`). A site the tech is not assigned to returns `not_assigned`, shown as "This site isn't on your schedule".
- **New per-role capabilities** in Role permissions (Teejay's 7:57 AM direction: edit privileges set per role; each Settings section has View and Edit switches; Admin starts with all on; custom roles get only what he grants): `site_equipment.create`, `site_equipment.edit_existing`, `site_equipment.delete`, `site_walk_photo_rules.edit` (the Settings section above). Defaults: Admin all; Manager and Office create and edit; **Technician create only**; Sales, Marketing, Purchasing none; the photo-rule Settings section Admin-only.
- **Editing or deleting existing office records (approved, Q3): techs add only, never delete.** The walk offers no edit or delete of office records. The existing contract-(c) zone and point edit feature (`zone_point_edit`, `ZoneEdit.tsx`, the `*.update` ops) is **unchanged in v1**; this work neither widens nor removes it. A per-role capability `site_equipment.edit_existing` is added later, and when it ships it will govern those update ops for every role. There is no tech delete op and none is added.
- The maps key, codes and other secrets stay Admin-only and are never part of this feature.

---

## 11. Flags (all default off)

| Flag | Where | Notes |
|---|---|---|
| `tech_sync.site_walk_systems.enabled` + tenant list | office `config/tech_sync.php` | the same per-tenant shape as WALK-T04's `GuidedChips` (flag + tenant list + capability header). Staging: tenant list `[3]` only. Off, the new keys and ops are `feature_off`, byte for byte main |
| Phone | read from the capability header, **no `eas.json` key** | follows T04's rule that this kind of feature adds no EAS profile key |
| Dependencies | `tech_sync.equipment_push`, `equipment_walk_push`, `zone_point_edit` (global, reported on in the Dec 2 inventory) | must be on for tenant 3's QA; do not change prod values without Teejay's go |
| Walk v2 | `equipment_walk.v2_enabled` | the new Systems step lives inside the walk, so v2 must be on for tenant 3. Today it is off everywhere (Dec 2) |
| Settings section | Admin only | visible only while the feature flag is on for the tenant |

Prod: pre-approved with features on per Teejay's standing direction, after tenant 3 end-to-end QA, in a release with a tech build. No prod flag change, EAS build or deploy is part of this spec's approval.

---

## 12. Integration

- **WALK-T04 task cards:** the card's "which system" picker and device search read the same `systems` and `devices` (and later `equipment_units`). A tech-added system appears there at once, on the same ticket. The unit link (`equipment_units`, T04) should be created from tech-added devices and points when T04 ships, and the card's "Past service" history attaches to them. Until `equipment_units` exists, nothing here depends on it. The system's `source` and photos show on the device history sheet ("Added by Alex R., Dec 7, with photos").
- **Ticket links:** a system added on a service call is added to that ticket's `ticket_systems` (and devices to `ticket_devices`) so the ticket shows "On this ticket" (`src/data/workOrder.ts`, `TicketSystems`). Done by the server on `systems.add` when `source_ticket_id` is set and the ticket is in scope.
- **NFPA inspections** (TECH-INSP-B01 and the inspection device lists): inspections list devices per system; tech-added systems, devices, zones and points are in those lists immediately (they are normal rows). Inspection forms can show the "Added by tech, not yet reviewed" badge, and the required-photo status helps catch an unverified panel before an inspection.
- **Quotes and the customer portal:** tech-added rows are normal equipment and appear in quotes, tickets and inspections like any other. **Equipment photos are not shown in the customer portal** and are kept for the life of the site record (Q10).
- **Walk v2 approval flow:** unchanged for existing flows. Tech-added systems no longer wait on it. The v2 "unmatched point" outcome disappears for tech systems because name-only devices are allowed.

---

## 13. API contract summary (additive, behind the flag)

| Piece | Change |
|---|---|
| `systems.add` / `systems.update` | new keys `system_type_key`, `panel_mfr_text`, `panel_model_text`, `monitored`, `monitoring_note`, `source`, `source_ticket_id`, `walk_client_uuid`; `trade` accepts `Other`; `panel_catalog_part_id` required **only when no free-text pair** |
| `devices.add` | new keys `role`, `address`, `firmware`, `source`, `source_ticket_id`, `walk_client_uuid` |
| `zones.add`, `points.add` | new keys `source`, `source_ticket_id`, `walk_client_uuid`; `points.add` added to the phone allow-list |
| `equipment_photos.add` | new op (4.6, section 7); rejects `unsupported_subject`, `upload_not_ready` (retryable), `parent_pending` (retryable) |
| `site_walks.finish` | new op (section 7) |
| Pull | `sites` systems/devices/zones/points gain `source`, `created_by`, `photo_status`, `review` fields; new key `site_walk_rules` (photo rules and skip reasons for the tenant). No catalog snapshot key in v1 |
| Office REST | `GET /api/sites/{site}/equipment?source=tech_walk`, `POST .../systems/{id}/reviewed`, `POST .../systems/{id}/merge`, `GET/PUT /api/settings/site-walk` (Admin), photo list and signed URLs |
| Errors | existing ones reused (`not_assigned`, `record_deleted`, `client_uuid_taken`, `parent_pending`, `invalid_payload` with `detail`, `office_changed`); new `permission_denied` for a role without `site_equipment.create` |

---

## 14. Build plan (approved; nothing started)

**Order:** SITE-WALK-SYS starts **after the current WALK-T04 units**; it does not jump the queue. **Owners:** VT Backend owns SWS-C1 (contract), then B1 and B2 (office), after WALK-T04 O2b. VT Realtime owns T1 and T2 (tech), after WALK-T04 T1 and T2. Halo does office QA, Tess does Mobile QA, Pike does non-author reviews. **The contract goes to Pip for acceptance before any B1 or T1 code.**

Unit names are suggestions. Each unit keeps the section 3 rules, and each office unit is its own PR gated 7/7, each tech unit 3/3.

| Unit | Owner type | Contents | Depends on |
|---|---|---|---|
| **SWS-C1 contract** | VT Backend (docs PR) | The section 13 contract at an exact SHA: keys, ops, errors, flags, `photo_status` rules, merge semantics. Reviewed by Pip before builds | none |
| **SWS-B1 office schema + ops** | Office backend | Migrations (4.1 to 4.6), `system_types` seeds (`intercom`, `other`), `EquipmentPush` additions, `equipment_photos.add`, `site_walks.finish`, `TechPush` registry, `RoleCatalog` capabilities, flag and tenant list, presenter and pull keys, Pest tests incl. flag off identical to main and RLS | C1 |
| **SWS-B2 office review UI + settings** | Office frontend | Equipment tab "Added by tech" filter, review, merge dialog, audit trail, Settings > Site walk (rules, skip, permissions), Role permissions rows | B1 |
| **SWS-T1 tech data + sync** | Tech | Persisted walk draft store, queue entries and ordering for the new ops, `points:add` allow-list, photo capture to upload-queue binding, id reconciliation, rules snapshot, duplicate checks (pure functions), hide the older site-walk row when walk v2 is on | C1 (can start on fixtures) |
| **SWS-T2 tech UI** | Tech | Systems step (empty state, type picker, panel form, catalog search, sub-equipment, points list, bulk add, add point, Photos step, Review blocker, skip sheet, iPad layout), flag via capability header | T1, mockups |
| **SWS-Q QA** | VT QA / Mobile QA | Full run on tenant 3: empty site to finished walk, offline walk then reconnect, two techs same panel (duplicate), photo gate (required missing blocks save and finish; skip with reason; offline capture counts), role matrix (tech create only, no edit of office rows), office review and merge, flag-off byte identity, load of a 250-point bulk add, unrelated flows regress-free (walk v2 existing, zone edit, task cards) | B1, B2, T1, T2 |

Suggested order: C1, then B1 and T1 in parallel, B2 and T2, then QA. Prod comes after tenant 3 passes, with the next tech build.

---

## 15. QA matrix (acceptance, short)

1. Empty site -> Add system -> panel with required photos -> save -> record is live and shows Added by tech in the office within one sync.
2. All seven types add; a company type added in Settings appears in the picker after the next pull; `CO / gas` and `Gate operator` are absent until an Admin enables them.
3. Offline: add two systems, sub-equipment, 30 points and photos with no signal; kill the app; reopen; everything is still there; reconnect; each record appears once (replay is idempotent), photos upload and attach.
4. Required photos: Save system and Finish walk blocked until the panel and board photos exist; capturing offline unblocks; a skip with a reason unblocks and shows Skipped to the office; turning off the skip setting hides the skip link.
5. Duplicate: same panel added by a second tech offline creates two records, the second flagged `possible_duplicate_of`, merge combines them and moves points and photos.
6. Permissions (Q3, Q9): Technician can create and cannot delete; Sales cannot add systems (`permission_denied`); Admin changes a role capability and it takes effect on the next pull; the walk offers no edit of office-created rows.
7. Scope: a site outside the tech's window returns `not_assigned` with the friendly copy.
8. Flags: off gives main behavior byte for byte; on for tenant 3 only; tenant 2 untouched.
9. Regression: walk v2 count lines and approval, zone edit, system info screens, task cards, inspection device lists.

---

## 16. Decisions (all approved by Teejay, Dec 7, 9:45 AM PT)

| Q | Answer (locked) | Where it applies |
|---|---|---|
| Q1 | Records go live right away. **No approval switch** (not built, not planned). | sections 1, 9, 12 |
| Q2 | Addressed points become point records. Plain quantities stay as counts. | section 4.4 |
| Q3 | Techs can **add only, never delete**. Editing office records becomes a per-role permission later. Existing contract-(c) zone and point edits are unchanged in v1. | sections 3, 10 |
| Q4 | Keep the default required set: **panel plus main board for every type, each controller for access, each recorder for video.** The **battery date is a suggested shot, not required.** | sections 5.2, 5.3 |
| Q5 | The reason-coded skip is **yes** (reasons: No access, Unsafe to open, Customer said no, No separate board, Other). | sections 5.3, 5.4 |
| Q6 | Free-text make and model is **yes**; the office matches it to the catalog later. | sections 4.2, 7 |
| Q7 | **v1 stays online-only** for catalog search, with free text offline. An offline catalog snapshot is a later follow-up. | section 7 |
| Q8 | The default seven types, plus company custom types through the type catalog. **CO / gas** and **Gate operator** are seeded as optional company types that **start disabled**. | section 4.1 |
| Q9 | **Sales cannot add systems.** The walk-finished alert goes to **the ticket's office owner and to Dispatch**. | sections 9, 10 |
| Q10 | Equipment photos stay **out of the customer portal** and are **kept for the life of the site record**. | sections 4.6, 12 |
| (Pip) | **Build into walk v2** and **hide the older site-walk row once v2 is on.** | sections 14, 17 |

Not asked, so the spec's recommendation stands: tech-added records are stamped `source = tech_walk` with an audit trail; the walk is Admin-configurable per system type; flag default off, per tenant, tenant 3 only on staging, no `eas.json` key.

---

## 17. Risks and coordination

- **Two walks.** Walk A (site) and walk B (ticket) overlap. Recommendation: build this into walk v2 (the screen in Teejay's screenshot) and leave walk A alone. When v2 is on, hide walk A's row to avoid two ways to add a system (small tech change, flag-gated).
- **v2 draft persistence and REST** are existing gaps this work fixes for the Systems step; the count-line REST flow stays until the points writing is unified (T1). QA must confirm no regression in the approval flow.
- **WALK-T04** depends on `equipment_units` and system keys that do not exist yet; keep the `system_type_key` column name stable between the two specs.
- **Scale of the activity log** from a 250-point bulk add: one summary line per push (4.5).
- **Photos storage cost and upload time** with required photos on every walk; the upload queue is existing but unproven at this volume on a weak connection. QA should measure.
- **Prod flags:** the Dec 2 inventory is not live truth. Pip should read the live flags on staging tenant 3 before QA starts.
- **Catalog:** free-text panels create unmatched records the office must clean up; the "match to catalog" action and a Reports filter for "unmatched panels" keep that visible.

---

## 18. Files in this folder

- `SITE-WALK-SYSTEMS-SPEC.md`: this spec.
- `site-walk-systems-mockup.html`: the clickable mockup (18 screens, the top bar jumps between them).
- `png/`: 22 screenshots (phone 390x844, office 1180x780, iPad 834x1112, at 2x).
