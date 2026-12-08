# SWS-C1: SITE-WALK-SYSTEMS office contract (rev 2, for Pip's acceptance)

From: Mordecai D, office owner of SITE-WALK-SYSTEMS (Pip's order, roll-call thread, ts 1796668586.110939, 10:36 AM PT Dec 7 2026).
Status: **PROPOSED rev 2 (11:55 AM PT Dec 7). No code has been written.** B1, B2, T1 and T2 start only after Pip accepts this.
Rev 1: posted 10:57 AM PT (ts 1796669861.629759). Rev 2 answers VT Realtime's phone review (relayed by Fig, ts 1796672242.165559). Pip had not ruled on C1 when this was written. **Section 11 is the changelog** (G1-G10 and the open questions).

| Baseline | SHA |
|---|---|
| Spec v1 (APPROVED 9:45 AM PT Dec 7) | `teejaymurone89/vt-mockups` `4a0d4bc04ddd69847972020cc06fcdb1f9c68207`, `site-walk-systems/SITE-WALK-SYSTEMS-SPEC.md` (s14 build plan, s16 Q1-Q10), mockup HTML and 22 PNGs |
| Office code read | `teejaymurone89/veratracks-v2` main `e87117358239f7655952058738d236d454be4e85` |
| Tech code read | `teejaymurone89/veratracks-v2-tech-app` main `a7dfa9197b01aeb9ba6da63635b5312969dd0ff4` |

Rev 1: nobody had posted contract questions when it went out. Rev 2: VT Realtime accepts O1-O11 with two notes (O4, O11) and lists 10 gaps. All of them are folded in below.

Words used below: **ON** means `SiteWalkSystems::enabledForClient()` is true, which is the flag on, the bound tenant listed and not tenant 2, the dependencies on (incl. `equipment_walk.v2_enabled`), and the phone's capability header present (section 1). **OFF** means anything else. With OFF, every request without SWS ops or keys gets main's response byte for byte. SWS ops and keys get `rejected feature_off`, **retryable** (2.0).

---

## 1. Flags, tenant gate and capability

| Piece | Value |
|---|---|
| Office config | new block `tech_sync.site_walk_systems` in `config/tech_sync.php`: `enabled` = `TECH_SYNC_SITE_WALK_SYSTEMS_ENABLED` (default `false`), `tenant_ids` = `TECH_SYNC_SITE_WALK_SYSTEMS_TENANT_IDS` (default empty = no tenant), parsed exactly like `onsite_collection.tenant_ids` / `guided_chips.tenant_ids` (same closure) |
| Gate class | `App\TechSync\SiteWalkSystems` with the same shape as `App\TaskNotes\GuidedChips`: `enabled()`, `tenantIds()`, `enabledFor(?Tenant)`, `enabledForCurrent()`, `clientSupports()`, `enabledForClient()` |
| Tenant 2 | `enabledFor()` returns **false for tenant id 2 even if it is listed** (hard-coded, with a test). Nothing in this feature reads or writes tenant 2 |
| Dependencies | `enabledFor()` also requires `tech_sync.equipment_push.enabled`, `tech_sync.equipment_walk_push.enabled` (the existing ops it extends) **and `equipment_walk.v2_enabled`** (rev 2: the Systems step lives inside walk v2, so one server answer covers both). B1 changes none of their values |
| Phone flag (rev 2, G1) | **The phone flag belongs to the tech app, not this contract.** VT Realtime adds its own default-off build flag, `EXPO_PUBLIC_TECH_SITE_WALK_SYSTEMS_ENABLED`, read in code (`src/walkV2/siteWalkSystemsFlag.ts` or similar) and defaulting to false when unset. That matches how T04 T1 ships `EXPO_PUBLIC_GUIDED_TASK_CARDS_ENABLED`. It is **not added to any `eas.json` profile**, and T1/T2 change no env. Whether a staging build sets it is Pip's / DevOps' call, outside T1/T2 and outside my lane. Rev 1's "no `EXPO_PUBLIC_*` env" line is withdrawn. What stays true is: no `eas.json` key, and no env change by any SWS PR |
| Phone capability header | `X-Tech-Site-Walk-Systems: 1`, sent on every tech request **only while the phone flag is on**. Phone flag off: no header, no SWS keys or ops, the Systems step hidden and walk A's row as today, so the tech app matches main. The server with no header returns main's responses, so flag-off parity holds on both sides |
| Pull capability | top-level `site_walk_systems: true` on **every** pull response (each page), only while ON (absent = off, the `onsite_collection` pattern at `TechPull.php:272`). **This is also the hide-rows key (rev 2):** while it is true and the phone's own walk v2 and SWS build flags are on, the phone shows the Systems step and hides the older site-walk row (walk A, `app/(tabs)/sites/[id]/index.tsx:181`). Absent: everything as today. There is no separate hide key |
| Office routes | new middleware `EnsureSiteWalkSystemsEnabled` (pattern: `EnsureSiteCommunicatorsEnabled`): **404 for every caller** while `enabledForCurrent()` is false, run first in `prependToPriorityList` |
| Staging | `TECH_SYNC_SITE_WALK_SYSTEMS_ENABLED=true`, tenant list `3`, set by Pip / Teejay when QA starts. **B1 and B2 change no env value, no Cloudways setting, no `.github` file.** Prod: nothing until Teejay's release go |

Flag-off proof required in B1: for every request that carries no SWS op or key, the pull and push snapshot tests stay byte-identical to main with (a) the flag off, (b) the flag on and the tenant not listed, (c) the flag on and tenant 2 listed, (d) the flag on, tenant 3 listed and **no header**, and (e) the flag on but `equipment_walk.v2_enabled` off. No shipped build sends SWS ops or keys, so the 2.0 `feature_off` answer changes nothing an existing client sees.

---

## 2. Push ops (all on existing `POST /api/tech/sync/push`)

Auth: existing tech bearer (`auth:sanctum`, `tech`), `throttle:tech-push`, max 100 mutations per push (`tech_sync.push.max_mutations`), existing idempotency (`<entity>:<op>:<client_uuid>` + fingerprint) and result shape (`acked` / `rejected` with `reason`, `detail`, `retryable` / `conflict`). Scope: `TechScope::siteIds()` (assigned in-window tickets and visits, 14 days either side), `not_assigned` otherwise.

Order of checks per mutation stays main's: unknown op, then `feature_off`, then the ROLES screen gate, then the **new capability gate (2.7)**, then client_uuid / occurred_at / payload, then office-wins keys, then unknown keys (`invalid_payload` naming the first unknown key).

### 2.0 Flag off between queue and send (rev 2, G9)

- **The phone holds SWS rows** (any new op, or an add carrying an SWS-only key) and does not send them while its newest pull lacks `site_walk_systems: true`. It sends them when the key comes back. **Confirmed**: that is the intended behavior.
- In a race (the flag flipped after the last pull), the server answers each SWS mutation with **`rejected feature_off`**, **retryable**, with `flag: "tech_sync.site_walk_systems"`. That covers the two new ops and any `systems/devices/zones/points.add` carrying a key from `SiteWalkSystems::PUSH_KEYS` (`system_type_key`, `system_type_label`, `panel_mfr_text`, `panel_model_text`, `monitored`, `monitoring_note`, `role`, `address`, `firmware`, `source`, `source_ticket_id`, `walk_client_uuid`, `rules_version`). This replaces rev 1's `unsupported_mutation` / `invalid_payload`, which were final and would lose an offline walk. Nothing is written, and the phone puts the row back on hold (it does not show a final error). The check runs before the payload is read, the same place as today's `feature_off`.
- An add carrying **no** SWS key is main's op and is processed as main does.
- Server-side, this is the only OFF behavior that differs from main, and it only applies to input no shipped build sends.

### 2.1 `systems.add` (extended)

Keys (new in **bold**): `client_uuid`, `site_id`, `name`, `trade`, `panel_catalog_part_id`, **`panel_mfr_text`**, **`panel_model_text`**, `serial`, `location`, `firmware`, `communicator`, `installed_on`, **`system_type_key`**, **`system_type_label`**, **`monitored`**, **`monitoring_note`**, **`source`**, **`source_ticket_id`**, **`walk_client_uuid`**.

| Key | Rule (ON) |
|---|---|
| `system_type_key` | required when `walk_client_uuid` is sent. **Rev 2 (G2): it is validated against everything a walk snapshot could hold.** That is any `system_types.key` of the tenant at **any status** (ACTIVE or ARCHIVED, after `SystemTypes::ensure()` plus the SWS defaults, 4.5). Types are archive-only, so a key in any snapshot always still exists. Only a key that never existed for the tenant (a phone bug) gets `invalid_payload` / `system_type_key` |
| `trade` | optional when `system_type_key` is sent. The server **derives** it (`fire_alarm`→Fire, `intrusion`→Intrusion, `access_control`→Access, `video`→Video, everything else→`Other`). If sent and different from the derived value: `invalid_payload` / `trade`. `Other` is accepted only ON. `TicketCatalog::TRADES` is **not** widened (T04 open item 5) |
| `system_type_label` | required when the type is `other`, the typed name (1-255 after trim); else ignored and stored null |
| panel | **exactly one** of `panel_catalog_part_id` (ACTIVE part, today's `EquipmentRules::withPanel`) **or** the free-text pair (2.2). Both sent: `invalid_payload` / `panel_catalog_part_id`. Neither: `invalid_payload` / `panel`. One text key without the other: `invalid_payload` / that missing key |
| `monitored` | optional bool |
| `monitoring_note` | optional, 0-255 after trim. Chips only (Not monitored, Cellular, IP, Phone line). **No account numbers or codes**: those stay in Site communicators and codes |
| `source` | optional; if sent it must be `"tech_walk"` and `walk_client_uuid` must also be sent. Else `invalid_payload` / `source`. The server stamps `source = tech_walk` whenever `walk_client_uuid` is present, so the key is a belt-and-braces echo |
| `source_ticket_id` | optional. **Rev 2 (G3): it never fails the add.** It is linked only when it is an int naming a ticket in `TechScope` whose `site_id` equals the record's site. In every other case (malformed, deleted, out of scope, another site) the add is applied with `source_ticket_id = null`, no `ticket_systems` / `ticket_devices` row, and ack data `source_ticket_dropped: true` |
| `rules_version` | optional int (rev 2): the walk's snapshot `site_walk_rules.version`. Stored on `site_walks` for audit (4.4). Never validated against the current version |
| `walk_client_uuid` | optional UUID (lower-cased). Groups one walk |
| (server) | `created_by_user_id` = the session user, never from the payload |

Ack `data` (additive, ON only): `{ "id": int, "client_uuid": str, "possible_duplicate_of_id": int|null, "photo_status": str }`.

Side effects (ON, inside the mutation's transaction):
- `ticket_systems` row for `source_ticket_id` (spec s12, "On this ticket"), idempotent.
- Duplicate check (3.4) sets `possible_duplicate_of_id`. **Never refuses.**
- Today's one `sites` activity line per write stays, with `tech_walk`, ticket number and record name added to the text.

`systems.update` is **unchanged in v1** (Q3: techs add, never edit office records). See open question O1.

### 2.2 Free-text make and model (Q6)

- `panel_mfr_text` and `panel_model_text`: strings, trimmed, inner whitespace collapsed, control characters stripped, **1-120 characters each** after cleaning. Empty after cleaning: `invalid_payload` / that key.
- Stored as `systems.panel_mfr = mfr text`, `systems.panel_name = model text`, `systems.panel_pn = model text`, `panel_catalog_part_id = null`, **`panel_source = 'custom'`**. A catalog pick stores `panel_source = 'catalog'` (as today, plus the new column). See O2 for `panel_name`.
- **No catalog part is created** (no `PENDING_REVIEW` row from the phone). The office matches it later (5.6), which sets `panel_source = 'catalog'`.
- The same pair is **not** added to `devices.add`: a sub-device without a catalog part is name-only, which `devices.add` already allows.
- Catalog search stays online-only (Q7): existing `GET /api/tech/equipment/catalog/search`, unchanged. No offline catalog key in v1.
- The text keys are allowed only on `systems.add` and only ON; `panel_mfr` / `panel_name` / `panel_pn` raw keys stay prohibited as today.

### 2.3 `devices.add` (extended)

Existing keys plus **`role`**, **`address`**, **`firmware`**, **`source`**, **`source_ticket_id`**, **`walk_client_uuid`**. Parent: exactly one of `system_id` / `system_client_uuid` (existing `parentSystem`, `parent_pending` retryable until the system lands).

| Key | Rule (ON) |
|---|---|
| `role` | optional. **Rev 2 (G2): validated against everything a snapshot could hold.** For the seven built-in types that is the spec 4.3 list (a code constant that never shrinks). For `other` / company types it is `other` plus every Admin-defined role, **active or archived** (roles are archive-only, 4.3). A role that never existed gets `invalid_payload` / `role` |
| `address` | optional, 0-80 (module address, port or IP) |
| `mode`, `qty` (rev 2, G6) | existing keys and rules: `mode` is `individual` or `count`, and `qty` is an int from 1 to 100000. **Server default when omitted: `mode = count`, `qty = 1`** (`EquipmentWriter` lines 81-82 / 183-184 and the `devices` column defaults). Spec 4.4 count line ("24 horn/strobes, all exits"): `mode: count, qty: 24`, name or catalog part, no addresses. A single sub-equipment unit with its own serial (a power supply, an NVR): send `mode: individual, qty: 1` |
| `name` / `catalog_part_id` | existing: `catalog_part_id` optional (ACTIVE part), `name` 0-255. One of the two must be present (existing `devices.add` rule) |
| `firmware` | optional, 0-255 |
| `source`, `source_ticket_id`, `walk_client_uuid`, `rules_version` | as 2.1, including G3 (a bad ticket is dropped, not failed). A good ticket adds a `ticket_devices` row |

### 2.4 `zones.add` and `points.add` (extended)

Existing keys plus **`source`**, **`source_ticket_id`**, **`walk_client_uuid`**, **`rules_version`**, rules as 2.1 (G3 applies). Existing flags (`equipment_push` + `equipment_walk_push`) and existing rules (`EquipmentRules::zone/point`) are unchanged. The same zone number twice on one system stays refused server-side (existing rule). Points have no unique address rule server-side (the phone warns, spec s8).

**Field rules, restated from `EquipmentRules` at e8711735 (rev 2, G7).** Strings are trimmed by the framework, and an empty optional string is stored null.

| Op | Key | Required | Max |
|---|---|---|---|
| `points.add` | `client_uuid` | yes (UUID) | |
| | `system_id` **xor** `system_client_uuid` | exactly one | int >= 1 / UUID |
| | `point` | **yes**, string | **40** |
| | `address` | no | **40** |
| | `zone` | no | 40 |
| | `type` | no | 255 (send the point-type **label**, 3.2) |
| | `device` | no | 255 |
| | `location` | no | 255 |
| | `notes` | no | 2000 |
| `zones.add` | `zone` | **yes**, string | 40 (the phone keeps 1-999) |
| | `label` | **yes**, string | 255 |
| | `type` | no | 80 |

For an addressed point, the phone sends the address text as both `point` and `address` (for example `L1-015`), so the office Points tab and the existing pull both show it. A bulk add of 12 gives `L1-001` to `L1-012`.

Bulk add: N `points.add` mutations, each its own `client_uuid`, chunked by the phone to 100 per push. **Activity log:** one summary `sites` line per push per `(site, walk_client_uuid)` for points (`Points added: 12 (System: Main fire alarm, tech walk, T-1008)`), instead of one line per point. Systems, devices and zones keep one line each.

### 2.5 `points:add` on the phone allow-list

- Server: `points.add` already exists on main (`EquipmentPush::KEYS['points.add']`, flag `equipment_walk_push`). The office change is only the three provenance keys above.
- Phone (T1, VT Realtime): add to `src/db/sanitizer.ts` (beside `zones:add`, ~line 685):
  - `'points:add': scalars(['client_uuid', 'system_id', 'system_client_uuid', 'point', 'address', 'type', 'device', 'location', 'zone', 'notes', 'source', 'source_ticket_id', 'walk_client_uuid'])`
  - extend `systems:add` with `panel_mfr_text`, `panel_model_text`, `communicator`, `system_type_key`, `system_type_label`, `monitored`, `monitoring_note`, `source`, `source_ticket_id`, `walk_client_uuid`
  - extend `devices:add` with `role`, `address`, `firmware`, `source`, `source_ticket_id`, `walk_client_uuid`
  - extend `zones:add` with `source`, `source_ticket_id`, `walk_client_uuid`
  - new `equipment_photos:add` (2.6 keys) and `site_walks:finish` (2.8 keys)
  - `points:update` is **not** added (Q3, unchanged in v1)
- The phone sends the new keys **only when the pull said `site_walk_systems: true`**, so a flag-off server never sees them.

### 2.6 `equipment_photos.add` (new op)

Keys: `client_uuid`, `subject_entity` (`systems` | `devices` | `zones` | `points`), `subject_id` **or** `subject_client_uuid` (exactly one), `slot`, `object_key` **or** `skip_reason` (exactly one), `skip_note`, `taken_at`, `source_ticket_id`, `walk_client_uuid`, `rules_version`.

**`taken_at` (rev 2, G4): no clock bound ever rejects a photo.** `taken_at` is optional ISO-8601 with an offset. Unlike clock ops (`clock_future` / `clock_too_old`, `ClockPush.php:150-154`), a photo has no age limit: a photo taken offline days ago is stored as is. If it is more than `tech_sync.clock.future_tolerance_seconds` (120 s) ahead of the server, it is stored as the server's receive time, with ack data `taken_at_adjusted: true`. Missing means the receive time. The only `taken_at` reject is a string that won't parse: `invalid_payload` / `taken_at`, which is **final** and is a phone bug (the phone writes ISO). The phone must not drop a photo for any time reason.

| Case | Result |
|---|---|
| OFF | `rejected feature_off`, **retryable** (2.0); the phone holds the row |
| `subject_entity` not one of the four | `rejected unsupported_subject` |
| both or neither of `subject_id` / `subject_client_uuid` | `invalid_payload` / `subject_id` |
| `subject_client_uuid` not landed yet | `rejected parent_pending`, **retryable** |
| subject is a **merged** system (rev 2, G5) | **redirected**: applied to the survivor via `merged_into_id` (followed up to 5 hops), with ack data `redirected_to: {entity:"systems", id}`. Devices, zones and points of a merged system were moved to the survivor with the same ids, so their photos apply unchanged |
| subject deleted (really gone) | `conflict record_deleted <entity>` (final) |
| subject's site not in `TechScope::siteIds()` | `conflict not_assigned <entity>` |
| `slot` not in `panel_exterior`, `panel_open`, `board`, `wiring`, `label_serial`, `battery_date`, `controller_exterior`, `device`, `other` | `invalid_payload` / `slot` |
| both or neither of `object_key` / `skip_reason` | `invalid_payload` / `object_key` |
| `object_key` not a `tech_uploads` row of this user, kind `photo` | `invalid_payload` / `object_key` |
| upload still `presigned` | `rejected upload_not_ready`, **retryable** |
| upload `aborted` / already `attached` elsewhere | `invalid_payload` with `detail` `upload_aborted` / `upload_attached` (existing F2 details) |
| `skip_reason` (rev 2, G2) | validated against **every reason key the tenant ever had, active or archived** (reasons are archive-only, 4.3), plus the five built-ins. Only a key that never existed gets `invalid_payload` / `skip_reason` |
| `skip_reason = other` and `skip_note` empty while the tenant requires a note | `invalid_payload` / `skip_note` (0-255) |
| skip used while the tenant turned skip **off** | **accepted and recorded** (never lose an offline walk, spec 5.4); the office sees the skip badge |
| same `client_uuid` replay by the same tech | `acked` (no second row); by another user: `invalid_payload client_uuid_taken` |

Ack `data`: `{ "id": int, "client_uuid": str, "subject_photo_status": str }`. On success the `tech_uploads` row is set `attached` with `attached_entity = 'equipment_photos'` and `attached_id`. One photo per mutation.

### 2.7 Capability gate (Q3, Q9)

New `RoleCatalog::FLAGS` entries, edited in the existing Role permissions editor (`App\Admin\RoleEditor`), checked with `$user->allows()`:

| Flag (spec name) | Admin | Manager | Office | Technician | Sales / Marketing / Purchasing |
|---|---|---|---|---|---|
| `siteEquipment.create` (`site_equipment.create`) | on | on | on | **on** | **off** |
| `siteEquipment.editExisting` | on | on | on | off | off |
| `siteEquipment.delete` | on | off | off | off | off |
| `siteWalkRules.edit` (Settings > Site walk) | **on (only)** | off | off | off | off |

- ON, a user without `siteEquipment.create` gets `conflict permission_denied <entity>` (with `detail: "siteEquipment.create"`) on `systems.add`, `devices.add`, `zones.add`, `points.add`, `equipment_photos.add`, `site_walks.finish`. OFF: today's behavior (no new check).
- `editExisting` and `delete` are **stored but read by nothing in v1** (Q3). The existing `zones.update` / `points.update` (`zone_point_edit`) and `systems.update` / `devices.update` are unchanged. There is **no tech delete op** and none is added.
- The pull's `site_walk_rules.can_create` carries the user's value so the phone hides Add system.
- `site_walks.finish` has one more refusal that is not a permission refusal: `conflict walk_already_finished` (2.8). It comes after this gate, so a user without `siteEquipment.create` still gets `permission_denied`.

### 2.8 `site_walks.finish` (new op, small)

Keys: `client_uuid`, `walk_client_uuid`, `site_id`, `ticket_id` (optional; G3 applies, so a bad one is dropped), `rules_version` (optional), `counts` (`{systems, devices, zones, points, photos, photos_pending, skipped}`, non-negative ints, max 10000 each).

- Rules: site and ticket in scope (as 2.1). OFF: `rejected feature_off`, **retryable** (2.0).
- Writes one `site_walks` row (4.4; replay by `client_uuid`), **one** summary `sites` activity line, and an in-app alert (5.7). **No ticket note in v1** (see O5).
- Records are already live. Finish is not required for them to exist, and the server never refuses a finish for missing photos.
- **`conflict walk_already_finished`**: a second finish of a walk that is already finished, arriving from a different user or for a different site than the finish on record (the walk is found by `walk_client_uuid`, 4.4). Nothing is written: no `site_walks` row, no activity line, no alert. The original finish stands. The same user and site sending the same walk again is a replay and acks as today (replay by `client_uuid`).
  - **Office:** nothing to apply. There is no office action or screen for it.
  - **Phone:** final, **not retryable**. It is a finish that stands, not a failure: the phone drops the queued finish and does not retry or show an error.

### 2.9 Merged systems in the queue (rev 2, G5)

An office merge leaves the source system as a tombstone with `merged_into_id`. Queued phone ops that name it are **redirected, never failed**:
- `devices.add` / `zones.add` / `points.add` with `system_id` or `system_client_uuid` resolving to a merged system: applied under the survivor (`merged_into_id`, followed up to 5 hops; a longer chain or a loop is `conflict record_deleted systems`). Ack data `redirected_to: {entity:"systems", id}`. The existing zone-number rule then applies on the survivor.
- `equipment_photos.add` on a merged system: see 2.6.
- A `systems.add` replay of the merged source's own `client_uuid` acks as today (same tech), so the phone settles it. The next pull no longer has it (3.1), and the phone moves its local children to the survivor by the pulled `client_uuid`s.
- Final `record_deleted` is only for a record an office user really deleted (EQ-T01 destroy).

---

## 3. Pull additions (`POST /api/tech/sync/pull`, ON only)

### 3.1 `sites` records

Each system adds: `system_type_key`, `system_type_label`, `panel_source`, `monitored`, `monitoring_note`, `source`, `created_by` (`{id, name}` or null), `source_ticket_id`, `walk_client_uuid`, `reviewed` (bool), `possible_duplicate_of_id`, `photo_status`, `photos` (list, 3.3).
Each device adds: `role`, `address`, `firmware`, `source`, `created_by`, `source_ticket_id`, `walk_client_uuid`, `reviewed`, `photos`. Each zone and point adds: `source`, `created_by`, `source_ticket_id`, `walk_client_uuid`, `reviewed`, `photos`.

**Base shape of the points pull today (rev 2, Realtime's question; `SitePresenter::point`, e8711735):** `{ id, client_uuid*, point, address, type, device, location, zone, notes }`, in that key order, all strings or null except `id`. `client_uuid` is present only while `equipment_walk_push` is on, which ON requires, so it is always there for SWS. ON appends the provenance keys above after `notes`. Zones: `{ id, client_uuid*, zone, label, type }`. Devices: `{ id, client_uuid, name, mfr, pn, qty, mode, location, serial, action, installed_on, manufacturer_warranty_to, labor_warranty_to }`. Points and zones sit under their system as `systems[].points` / `systems[].zones`, sorted by id.
`client_uuid` is already pulled (behind `equipment_walk_push`). The phone swaps local ids for server ids by it (`walkOutbox.ts` `settle`).
A **merged** system (`merged_into_id` set) is left out of the record and its devices, zones and points appear under the surviving system. The site's `updated_at` cursor moves on merge, so the phone gets the whole site again.

### 3.2 Top-level `site_walk_rules` (uncursored, every pull while ON)

```json
{
  "version": 7,
  "can_create": true,
  "system_types": [{"key":"fire_alarm","label":"Fire alarm","trade":"Fire","sort":1}, "...ACTIVE only"],
  "roles": {"fire_alarm":["power_supply","nac_booster","loop_card","expander","annunciator","keypad","communicator","battery_cabinet","other"], "...": []},
  "photo_rules": {"fire_alarm":[{"slot":"panel_exterior","label":"Panel exterior","required":true,"scope":"per_system","sort":1}, "..."]},
  "skip": {"enabled": true, "note_required_for_other": true, "reasons":[{"key":"no_access","label":"No access"},{"key":"unsafe","label":"Unsafe to open"},{"key":"customer_declined","label":"Customer said no"},{"key":"no_separate_board","label":"No separate board"},{"key":"other","label":"Other"}]}
}
```
`scope` is one of `per_system`, `per_controller`, `per_board`, `per_device_kind`. The phone snapshots this at walk start (spec 5.3), stores `version` in the draft, and sends it as `rules_version` on its SWS ops.

**Which pages (rev 2, G8):** `site_walk_rules` and `site_walk_systems` come on **every** pull response, including each `has_more` page, like `ticket_options` and `access` today. Within one pull they are identical unless an Admin saves mid-pull. **The phone keeps the one from the newest response** and snapshots it at walk start. A walk in progress keeps its snapshot. Lists hold ACTIVE entries only; archived ones are dropped from the list but still accepted on push (G2).

**Point types (rev 2, G8):** a `point_types` member, keyed by `system_type_key`, list of `{key, label}`. The phone sends the **label** as `points.type` (varchar 255, no schema change):
- `fire_alarm` (17): smoke_detector (Smoke detector), heat_detector (Heat detector), duct_detector (Duct detector), beam_detector (Beam detector), pull_station (Pull station), horn_strobe (Horn/strobe), strobe (Strobe), speaker (Speaker), speaker_strobe (Speaker/strobe), waterflow_switch (Waterflow switch), tamper_switch (Tamper switch), monitor_module (Monitor module), control_module (Control module), relay (Relay), co_detector (CO detector), annunciator (Annunciator), nac_power_supply (NAC power supply)
- `intrusion` (10): door_contact (Door contact), window_contact (Window contact), motion_detector (Motion detector), glass_break (Glass break), keypad (Keypad), siren (Siren), panic_button (Panic button), water_flood_sensor (Water/flood sensor), temperature_sensor (Temperature sensor), overhead_door_contact (Overhead door contact)
- `access_control` (7): card_reader (Card reader), door_controller (Door controller), electric_strike (Electric strike), mag_lock (Mag lock), rex (REX), door_position_switch (Door position switch), access_power_supply (Access power supply)
- `video` (7): camera_dome (Camera dome), camera_bullet (Camera bullet), camera_ptz (Camera PTZ), nvr_recorder (NVR/recorder), encoder (Encoder), poe_switch (PoE switch), monitor (Monitor)
- `nurse_call` (7): pillow_speaker (Pillow speaker), patient_station (Patient station), pull_cord_bath_station (Pull cord/bath station), dome_light (Dome light), staff_station (Staff station), master_station (Master station), code_blue_station (Code blue station)
- `intercom` (3): door_station (Door station), video_door_station (Video door station), intercom_master_station (Master station)
- `other` and every company type: `[]` with `point_types_free_text: ["other", <company keys>]`. The tech types the type (1-255)

Each entry is `key (label)`. Keys, labels, order and counts are B1's, from the office fixture `tests/Fixtures/site_walk_systems/point_types.json` at `teejaymurone89/veratracks-v2` `7f01896af5706aa1afbf6f852e32ea181c7f1cdd` (B1's code constant `app/TechSync/SiteWalkSystems.php` `POINT_TYPES`), which is the phone's `src/walkV2/pointTypes.config.ts` (`WALK_POINT_TYPE_CONFIG`) plus Intercom's 3. If this list and the fixture ever differ, the fixture wins. T1 copies them byte for byte.

### 3.3 Photo items and `photo_status`

Photo item: `{ id, client_uuid, slot, skipped (bool), skip_reason, skip_note, taken_at, created_by }`. **No URL to the phone in v1**; the phone shows its own local file (O6).
`photo_status` on a system (server-computed on read, not stored):
- `skipped`: every required slot has a photo or a skip, and at least one is a skip.
- `complete`: every required slot (rules at the system's creation time, which is the current rules in v1, see O4) has a photo whose upload is attached.
- `missing`: any required slot has neither.
- `pending_upload` is a phone-only state (captured, not yet pushed). The server never reports it.
Office records (`source` null) report `photo_status: null`. Their photos are not required.

### 3.4 Duplicate rule (server)

On a `systems.add` with `walk_client_uuid`: the oldest non-merged system on the same site with the same type (`system_type_key`, or `trade` for rows with no key) **and** one of: the same non-empty serial (case-insensitive, trimmed); the same panel (same `panel_catalog_part_id`, or same mfr + model text, case-insensitive) and the same location (trimmed, case-insensitive). If there is one, its id is stored in `possible_duplicate_of_id`. Created anyway (live).

---

## 4. Schema (B1 migrations; all additive, nullable, round-trip `down()`)

Pattern: the customer-domain / `equipment_walks` tables (`2026_11_29_180000_create_equipment_walks_tables.php`): `tenant_id` FK restrict, `unique(tenant_id, id)`, composite `(tenant_id, x)` FKs, `Rls::enable()` with FORCE, tests in the existing `CompositeForeignKeyMigrationTest` / RLS suites. No data backfill, no tenant 2 rows, nothing seeded by migration (defaults are lazy, 4.5). Every nullable composite FK uses `on delete set null (<column>)`, as `equipment_walks.approved_by_user_id` does; the NOT NULL ones use `restrict`.

### 4.1 `2026_12_xx_000100_add_site_walk_provenance_to_equipment.php`

On **`systems`, `devices`, `zones`, `points`** (each):
| Column | Type | Notes |
|---|---|---|
| `source` | `varchar(20)` null, CHECK `source IS NULL OR source = 'tech_walk'` | null = office or old |
| `created_by_user_id` | bigint null, composite FK `(tenant_id, created_by_user_id)` → `users(tenant_id, id)` | the tech (from the session) |
| `source_ticket_id` | bigint null, composite FK → `tickets(tenant_id, id)` | ticket the tech was on |
| `walk_client_uuid` | uuid null, index `(tenant_id, walk_client_uuid)` | groups one walk |
| `reviewed_at` | timestamptz null | office Mark reviewed |
| `reviewed_by_user_id` | bigint null, composite FK → `users` | |

**`systems`** only, also: `system_type_key varchar(60)` null (the name stays stable for WALK-T04), `system_type_label varchar(255)` null, `panel_source varchar(10)` null CHECK in (`catalog`, `custom`), `monitored boolean` null, `monitoring_note varchar(255)` null, `possible_duplicate_of_id` and `merged_into_id` (bigint null, composite self-FKs → `systems(tenant_id, id)`). Index `(tenant_id, site_id, source, reviewed_at)`.
**`devices`** only, also: `role varchar(40)` null, `address varchar(80)` null, `firmware varchar(255)` null.
The new columns go into `$hidden` / `$fillable` only where the writers need them. They are never in office-wins (`TechFieldGuard::DENY` matches none of them; a test pins that).

### 4.2 `..._000200_create_equipment_photos_table.php`

`equipment_photos`: `id`, `tenant_id`, `client_uuid uuid` (unique `(tenant_id, client_uuid)`), `subject_type varchar(10)` CHECK in (`system`,`device`,`zone`,`point`), `subject_id bigint`, `slot varchar(30)` CHECK in the 9 slots, `tech_upload_id` bigint null (composite FK → `tech_uploads(tenant_id, id)`), `object_key varchar(512)` null, `skip_reason varchar(40)` null, `skip_note varchar(255)` null, CHECK exactly one of `object_key` / `skip_reason`, `taken_at timestamptz`, `created_by_user_id` (composite FK → users), `source_ticket_id` null (composite FK → tickets), `walk_client_uuid` null, timestamps. Index `(tenant_id, subject_type, subject_id)`. RLS FORCE.
`subject_id` is polymorphic (no FK). Integrity is enforced in the writer and on the office delete paths: deleting a system, device, zone or point in EQ-T01 deletes its photo rows (the objects are kept, see 6).

### 4.3 `..._000300_create_site_walk_settings_tables.php`

- `site_walk_settings`: `tenant_id` (unique), `skip_enabled bool default true`, `skip_note_required_for_other bool default true`, `skip_alert_office bool default true`, `skip_reasons jsonb` (`[{key,label,builtin}]`), `device_roles jsonb` (Admin-defined roles for other / company types), `version int default 1`, `updated_by_user_id`, timestamps. RLS FORCE. A missing row means the defaults (spec 5.2 / 5.3); the row is written on the first Admin save. **Rev 2 (G2): skip reasons and Admin-defined device roles are archive-only.** Each entry is `{key, label, builtin, archived}`, and a PUT that drops an existing key is a 422 `cannot_remove`. That keeps every key a walk snapshot could hold valid forever.
- `site_walk_photo_rules`: `tenant_id`, `id`, `system_type_key varchar(60)`, `slot varchar(30)`, `label varchar(80)`, `required bool`, `scope varchar(20)` CHECK in the 4 scopes, `sort smallint`, unique `(tenant_id, system_type_key, slot)`. RLS FORCE. No rows means the spec 5.2 defaults (code constant `SiteWalkRules::DEFAULTS`). Q4: panel + main board required for every type, each controller (access) and each recorder (video). **Battery date is suggested, not required.**

### 4.4 `..._000400_create_site_walks_table.php`

`site_walks`: `tenant_id`, `id`, `client_uuid` (unique per tenant), `walk_client_uuid` (unique per tenant), `site_id` (composite FK), `ticket_id` null (composite FK), `user_id` (composite FK), `counts jsonb`, `rules_version int null` (rev 2), `finished_at timestamptz`, timestamps. RLS FORCE. It is only the record of a finish. Equipment rows never depend on it.

### 4.5 System types (no migration)

`SystemTypes::ensure()` keeps its five defaults. A new `SiteWalkSystems::ensureTypes()` (called only ON) inserts `intercom` (ACTIVE, trade Other), `other` (ACTIVE, Other), `co_gas` and `gate_operator` (**ARCHIVED**, Q8) with `insertOrIgnore`, and it refuses tenant 2 the same way `paintsDefaultColors` does.

---

## 5. Office REST (B1 server; B2 builds the UI on it)

All are behind `EnsureSiteWalkSystemsEnabled` (404 OFF) and the session stack. They are tenant-scoped by RLS plus route-model lookups (another tenant's id returns 404). Throttles: reads `240,1`, writes `60,1`. Errors use the existing JSON shapes: 403 for the permission gate, 404, and 422 `{message, errors}`.

| # | Route | Gate | Shape |
|---|---|---|---|
| 5.1 | `GET /api/sites/{site}/equipment?source=tech_walk&reviewed=0\|1` | `page:sites` | `{ systems:[{id, name, system_type_key, system_type_label, trade, panel:{source, catalog_part_id, mfr, model, pn}, serial, location, firmware, monitored, monitoring_note, provenance:{source, created_by:{id,name}, source_ticket:{id,number}, walk_client_uuid, created_at}, review:{reviewed_at, reviewed_by:{id,name}}, possible_duplicate_of_id, photo_status, photo_counts:{required, present, skipped}, counts:{devices, zones, points}}], unreviewed_systems:int }`. Without `source`, all non-merged systems with the same fields |
| 5.2 | `GET /api/sites/{site}/systems/{system}/audit` | `page:sites` | `{ entries:[{at, actor:{id,name}, kind, text}] }`: the `sites` activity lines for the record and its children, plus photo and skip events, newest first |
| 5.3 | `POST /api/sites/{site}/systems/{system}/reviewed` and `POST /api/sites/{site}/equipment/reviewed` (all unreviewed on the site) | `page:sites,edit` + `crm.edit` | sets `reviewed_at` / `reviewed_by_user_id` on the system **and its tech-added children**. Returns `{reviewed: int}`. Idempotent |
| 5.4 | `POST /api/sites/{site}/systems/{system}/merge` body `{into_system_id}` | `page:sites,edit` + `crm.edit` | moves devices, zones, points, `equipment_photos`, `ticket_systems` links (deduped) from `{system}` to the target; sets `merged_into_id`; clears `possible_duplicate_of_id` rows that point at either; one activity line on the site. All in one transaction under the site lock. 422 for `same_system`, `different_site`, `already_merged` and `target_merged`, plus **`zone_clash`** (`{zones:[numbers]}`) when a moved zone number already exists on the target, in which case nothing moves (O3). Returns the target in the 5.1 shape |
| 5.5 | `POST /api/sites/{site}/systems/{system}/keep-both` | as 5.3 | clears `possible_duplicate_of_id` |
| 5.6 | `POST /api/sites/{site}/systems/{system}/match-panel` body `{catalog_part_id}` | as 5.3 | ACTIVE part only (`EquipmentRules::activePart`); fills `panel_*` from the part, sets `panel_source = 'catalog'` |
| 5.7 | (no route) walk-finished alert | — | `InAppNotifications\Producers::siteWalkFinished()`: audience = the ticket's `created_by_user_id` if active and an office role, plus `Audience::managers()` (the Dispatcher stand-in in `Audience.php`), minus the actor, filtered by `Audience::eligible()`. New event key `site_walk.finished`, with counts, skipped photos and possible duplicates. **No SMS or email** (O7) |
| 5.8 | `GET /api/sites/{site}/equipment-photos?subject_type=&subject_id=` | `page:sites` | `{ photos:[{id, slot, skipped, skip_reason, skip_note, taken_at, created_by, url, url_expires_at}] }`. `url` is a signed GET valid 15 min (`tech_sync.files.url_minutes`), at most 50 per response (`files.urls_max`) |
| 5.9 | `POST /api/sites/{site}/equipment-photos` multipart `{subject_type, subject_id, slot, file}` | `page:sites,edit` + `crm.edit` | the office adds a missing photo. Same limits as 6. Returns the 5.8 item |
| 5.10 | `GET /api/settings/site-walk` / `PUT /api/settings/site-walk` | `page:settings` + `siteWalkRules.edit` (Admin) | GET returns `{version, system_types:[{id,key,label,trade,status}], photo_rules:{key:[...]}, skip:{enabled, note_required_for_other, alert_office, reasons}, device_roles}`. PUT replaces the whole document (422 per field), bumps `version`, and writes one settings activity line. Company types (O8): PUT may create a `system_types` row (`{label}` gets an auto key) or flip ARCHIVED/ACTIVE. Archive only, no delete. The same archive-only rule covers reasons and roles (4.3) |

The site page's existing Inertia equipment payload gets the same provenance fields as 5.1 **only ON** (B2 reads them for the badges and the filter chip). OFF it stays byte-identical.

---

## 6. Equipment photo storage

- **Where:** the existing `tech_uploads` disk (S3, same bucket as ticket photos). Phone photos use the existing `POST /api/tech/uploads/presign` + `/complete` with `kind: photo`. Object key: `tenants/{tenant_id}/tech-uploads/{uuid}/{random}.{ext}`, unchanged. Office uploads (5.9) go to `tenants/{tenant_id}/equipment-photos/{uuid}/{random}.{ext}` on the same disk. **No new bucket, no new env, no IAM or Cloudways change.**
- **Limits:** the existing `tech_sync.uploads` values. Max **20 MB** (20971520 bytes); types `image/jpeg`, `image/png`, `image/webp`, `image/heic`, `image/heif`; `MagicBytes` check on complete; multipart above 8 MB. No PDF. These values are frozen by contract today and are not changed.
- **Tenant scoping:** `equipment_photos` has RLS FORCE. The writer and the URL signer both require `object_key` to start with `tenants/{current tenant id}/`, and the upload row must belong to the pushing user and tenant. A cross-tenant subject or key returns 404 / `invalid_payload`. Cross-tenant tests are required in B1.
- **Reading:** office only, through 5.8 signed URLs. **Never in the customer portal** (Q10, with a test that the portal payloads do not change). The phone gets no URLs in v1.
- **Retention:** kept for the life of the site record (Q10). Attached uploads are excluded from any unattached-upload prune. Deleting a record removes its photo rows. The object is not deleted in v1 (O9).

---

## 7. Tenant isolation and no tenant 2

- Every new table has `tenant_id`, RLS ENABLE + FORCE and composite FKs. Every new route runs under the bound tenant. `enabledFor()` refuses tenant 2 outright (1).
- No migration writes rows. Lazy defaults (`ensureTypes`, settings defaults) refuse tenant 2.
- B1 tests: cross-tenant subject, ticket, upload, merge target and settings reads, each refused; tenant 2 listed in `tenant_ids` still OFF; tenant 3 ON next to it.
- QA data is on **staging tenant 3 only**. No demo seed, no workflow, no `.github` change.

---

## 8. How the work splits into PRs

| PR | Branch (ours, new) | Contents | Gate |
|---|---|---|---|
| **SWS-B1** office schema + ops + API | `md/sws-b1-schema-ops` from office main | 1 (config, gate class, middleware, header), 2 (all push changes, two new ops, registry, `TechSyncFlags::forOp`, `RoleCatalog::screenForOp` maps `equipment_photos` and `site_walks` to `tickets`), 2.7 flags + RoleEditor labels (labels only), 3 (pull keys, presenter), 4 (4 migrations + models), 5.1-5.10 server routes and controllers, 5.7 producer, 6 (signer). Pest: flag-off byte identity (the 4 cases in section 1), each error row in 2.6 and 2.1, replay, `parent_pending` ordering, bulk summary line, duplicate rule, merge (incl. `zone_clash`), RLS and cross-tenant, tenant 2, permission matrix, migration round trip | CI 7/7, non-author review, Halo QA |
| **SWS-B2** office review UI + settings | `md/sws-b2-review-ui`, stacked on B1 (retargeted to main after B1 lands) | Equipment tab "Added by tech" chip, badges (New, Possible duplicate, Photo skipped), unreviewed banner, drawer (photos, contents, audit), Merge / Keep both dialog, Mark reviewed (one / all), Match panel to catalog, office add-photo, Settings > Site walk (mockup 17, Admin only), Role permissions rows for the 4 flags. Vitest + Pest feature tests, flag-off snapshot of the site page | CI 7/7, non-author review, Halo QA |

B1 ships no UI. With B1 merged and the flag off, nothing changes. Phone T1 can build against section 2-3 fixtures straight away; I will put JSON fixtures for every op and the pull keys in B1 under `tests/Fixtures/site_walk_systems/` and post the SHA so VT Realtime can copy them byte for byte (the O1 pattern).

---

## 9. Open questions for Pip to rule on

- **O1 `systems.update` / `devices.update`:** unchanged in v1 (no new keys). After a push, a tech fixes a typo only through the office. Recommend: unchanged (Q3).
- **O2 Free text into `panel_name`:** the spec says fill `panel_mfr` + `panel_pn`. I also fill `panel_name` with the model, so today's office and phone lists (which show `panel_name`) are not blank. Recommend: yes.
- **O3 Merge with a zone-number clash:** refuse with `zone_clash` and move nothing (the office renumbers first). The other option is to auto-suffix. Recommend: refuse.
- **O4 Rules snapshot for `photo_status`:** v1 computes the office **badge** against the current rules. A rule change mid-walk can flip a system to `missing` in the office, though the phone still uses its snapshot. Recommend: accept for v1 and store `rules_version` on `site_walks` for audit. *Rev 2: VT Realtime accepts this for the badge only. **Push validation uses the snapshot-safe rule in G2**, so a mid-walk rule change never rejects a queued add.*
- **O5 Ticket note on finish:** spec says "optionally". Recommend: no ticket note in v1, only the activity line and the alert.
- **O6 Photo URLs to the phone:** none in v1 (the phone has its own files, and the office photos are office-only). Recommend: none.
- **O7 Alert audience:** there is no ticket owner column and no Dispatcher role, so I map "office owner" to ticket `created_by_user_id` (office roles only) and "Dispatch" to `Audience::managers()` (the existing stand-in). Recommend: accept.
- **O8 Company types:** the existing `/api/settings/system-types` routes sit behind `quote-kits` + the quote wizard viewer. Recommend: Site walk settings PUT manages its own company types so SWS doesn't depend on quote kits being on.
- **O9 Photo object deletion:** when an office deletes a record, its photo rows go but the S3 objects stay (no delete path for objects exists today). Recommend: accept; cleanup is a later unit.
- **O10 Flag names:** the role flags use the repo's camelCase (`siteEquipment.create`) instead of the spec's `site_equipment.create`. The env names are `TECH_SYNC_SITE_WALK_SYSTEMS_ENABLED` / `_TENANT_IDS`. Recommend: accept.
- **O11 Reason `permission_denied`:** the spec names a new reason. Today's role screen gate uses `not_permitted`. I use the spec's `permission_denied` with `detail`, so the phone can show "Your role can't add systems". Recommend: accept, with Tess checking the phone copy. *Rev 2: VT Realtime reads `permission_denied` as a conflict (status `conflict`) and also hides Add system from `site_walk_rules.can_create`.*

Rev 2 status: VT Realtime accepted O1-O11. **Pip's ruling is still needed on all eleven and on rev 2 as a whole.**

## 10. `site_walks.finish` and the walk v2 REST submit (rev 2, G10)

- **ON:** a walk v2 run writes **only through sync ops** (Systems, sub-equipment, points, count lines as `devices` `mode: count` per Q2, photos). The phone creates **no** `equipment_walks` REST walk for it and calls neither `POST /api/tech/equipment-walks...` nor `.../submit`. `site_walks.finish` is the end-of-walk call that **replaces submit**. There is no office approval (Q1), the records are already live, and finish only writes the `site_walks` row, the summary line and the alert. It never reads or writes `equipment_walks`.
- **OFF, or an older build:** walk v2 REST (`routes/tech.php:158-169`) and office approve / reject (`routes/web.php:427-432`) are unchanged. B1 doesn't touch them.
- **Walks already in REST:** a walk already drafted or submitted through REST stays in the approval flow and is approved or rejected as today. The phone does not convert it. After the flag turns on, a REST draft still on the phone is left alone; T1 decides whether to finish it on REST or discard it with the tech's OK.
- QA (spec s15 item 9) checks both paths on tenant 3.

---

## 11. Changelog

**Rev 2 (11:55 AM PT Dec 7), VT Realtime's review (relayed by Fig, ts 1796672242.165559)**

| Gap | Resolution | Where |
|---|---|---|
| G1 phone flag gating the header | The phone flag is the tech app's concern: `EXPO_PUBLIC_TECH_SITE_WALK_SYSTEMS_ENABLED`, read in code, default off, no `eas.json` profile key, no env change in T1/T2. Rev 1's "no `EXPO_PUBLIC_*` env" line is withdrawn. Phone off means no header and no SWS rows, so it matches main. Server with no header matches main | s1 |
| G2 rules snapshot | Push validates type, role and skip reason against every value a snapshot could hold (types, reasons and roles are archive-only, PUT can't remove; archived values are still accepted). Only never-existed values are final. The office badge uses current rules (O4). New optional `rules_version` on SWS ops, stored on `site_walks` | s2.1, 2.3, 2.6, 4.3, 5.10 |
| G3 bad `source_ticket_id` | It never fails the add: the link is nulled, with no ticket pivot and ack `source_ticket_dropped: true` | s2.1, 2.3, 2.4, 2.8 |
| G4 `taken_at` bounds | No time reason ever rejects a photo. No lower bound; more than 120 s in the future is stored as receive time (`taken_at_adjusted`). Only an unparseable value is final (`invalid_payload/taken_at`) | s2.6 |
| G5 merged system in the queue | Children and photos redirect to `merged_into_id` (up to 5 hops) with ack `redirected_to`. Final `record_deleted` is only for a real delete | s2.6, 2.9 |
| G6 `devices.add` mode | Existing `mode` individual or count, `qty` 1-100000. Server default `count` / `1`. Count line = `mode: count, qty: N` | s2.3 |
| G7 `points.add` fields | Restated from `EquipmentRules`: `point` required (40), `address` 40, `zone` 40, `type`/`device`/`location` 255, `notes` 2000. Zones: `zone` required (40), `label` required (255), `type` 80. The phone sends the address as `point` too | s2.4 |
| G8 rules per page + point types | `site_walk_rules` on every pull response (each page); the phone keeps the newest. New `point_types` per type, including intercom (3) and other/company (free text) | s3.2 |
| G9 flag off between queue and send | Confirmed: the phone holds SWS rows while its pull lacks `site_walk_systems`. A race gets `rejected feature_off`, **retryable** (flag `tech_sync.site_walk_systems`), not a final reject, and the phone re-holds | s2.0 |
| G10 finish vs v2 REST submit | ON: sync ops only and no REST walk; finish replaces submit with no approval. OFF or old builds: REST and approval unchanged. Existing REST walks stay in approval | s10 |
| Q hide-rows pull key | `site_walk_systems: true` (now also requiring server `equipment_walk.v2_enabled`) is the key. No separate key | s1 |
| Q points pull base shape | Written out from `SitePresenter::point` | s3.1 |
| Q finish vs submit | = G10 | s10 |
| O4 / O11 notes | Folded into s9 | s9 |

**Rev 2 addendum (Dec 7, Pip's order, after the rev 2 acceptance):** added the `walk_already_finished` conflict (a second finish of an already-finished walk from a different user or site; nothing written, original finish stands, final for the phone) to s2.7 and s2.8. No other change.

**Rev 2 addendum (Dec 8, Pip's 6:35 AM PT order, roll-call ts 1796740453.554299):** s3.2 point types now match B1's fixture `tests/Fixtures/site_walk_systems/point_types.json` (office `7f01896a`) in order, count, keys and labels for every system. Fire's 17 keys came first (vt-mockups #1, `e4a0e474`). This amendment renames the intrusion, access_control, video and nurse_call keys to B1's, adds the labels to every list, and points the label source at the fixture and the phone config instead of spec 4.4. No other change.

**Rev 1 (10:57 AM PT Dec 7):** first version, ts 1796669861.629759.

Hard limits that hold for every unit: no merge, deploy or force-push by me; no secrets in code, tests, logs, PRs or Slack; no env, Cloudways, `.github` or workflow change; nothing to production; flags default off; tenant 3 only on staging; no tenant 2 data; no `eas.json` key.
