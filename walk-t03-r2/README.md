# WALK-T03: walkthrough answers from a list (spec and mockups only, no code)

Halo, Dec 5 2026, for Pip (asks at 6:02 PM PT, ts 1796522515.016169, and 6:03 PM PT, ts 1796522541.651349, P0 thread 1795413614.294629).
**r2 (7:40 PM PT):** applies Teejay's answers relayed by Pip at 7:00 PM PT (ts 1796525917.088419): only Remote of the non-field types gets the walkthrough; Maintenance uses the Service list; no NFPA 10. r1 is kept in `r1/`.
Read at office main `7b69eecef3de6eaa2b953bb5cbe5ae06cac5c342` and tech main `96bbbd66bd7496a2a32e1e3fc59e69ee5551b14f` (read-only worktrees). No code, no PR.

## What changes for the tech

1. Every question shows chips for the ticket type, inspection code or task template, plus **Other (add a note)** as the last chip.
2. Yes/no questions become outcome chips that read as finished sentences. Q6 "How did you leave the system?" and Q7 (now "What happens next?") are one tap and move on by themselves.
3. The free-text box only opens behind **Other**. It needs a short phrase: at least 2 words, and not just yes, no, n/a, none, ok or done. T-1007's bare "No" would be stopped.
4. The picked chips build the shop-format note (same format as today's GuidedNoteText).
5. Q8 is the optional **Your notes** step: a few closing chips plus an optional box (same short-phrase rule).
6. The office edits every list in Settings > Task notes > Walkthrough answers. Phones get changes on the next sync. No app build.

Taps for a full Service task: about 10 (contact, reason, equipment, condition, 2 performed, 2 verified, outcome, closing line). Zero typing.

## Types covered

The type table is `ticket_types` (per tenant; created in `database/migrations/2026_11_04_000500_create_ticket_domain_tables.php:57-66`). Its seeded names are `TicketCatalog::TYPES` = Inspection, Install, Meeting, Office, Remote, Sales, Service, Task (`app/Tickets/TicketCatalog.php:61`). Service and Inspection are system types (`app/Tickets/TicketLookupSettings.php:56`).
Inspections also split by NFPA code: NFPA 72 and 25 (NFPA 10 is out, see below) (`app/Inspections/Nfpa.php:14-18`). `inspection_type` itself is free text that defaults to "Inspection" (`2026_11_04_001000_create_inspection_tables.php:37`), so it is not a usable list.
The service types the tech actually works are the 18 task templates (`app/TaskTypes/TaskTypeSeeds.php:23-78`, kinds Inspection/Service/Install per `2026_12_02_100000_create_task_types_table.php:196`).

**23 lists in total (r1 had 29):** 4 ticket types that get the walkthrough (Service, Inspection, Install, Remote) + 2 NFPA codes (72, 25) + 17 task templates (the 18th, "Annual fire alarm inspection", uses the NFPA 72 list).
Every list fills all 8 questions. A list only stores the questions it changes; the rest come from its parent (template → Service/Install/Inspection → tenant defaults). No type falls back to typing.

Per-tenant custom ticket types (the office can add types, `TicketLookupSettings.php:51`) start on the tenant defaults below until the office gives them their own chips.

## Teejay's rulings (7:00 PM PT), applied in r2

- **a. Only Remote gets the walkthrough** of the non-field types. Meeting, Office, Sales and Task get no walkthrough and keep today's completion behavior, so their r1 draft lists are dropped. Remote's list is no longer a draft (line 1 reads "Spoke with ... about ..."; Q5 photos optional).
- **b. Maintenance uses the Service list.** No separate Maintenance walkthrough list. His 11:47 AM ruling adding a Maintenance ticket type for agreements still stands; such a ticket inherits the Service list (and, through it, the tenant defaults).
- **c. No NFPA 10.** The extinguisher list is dropped, and NFPA 10 stays `not_applicable`.

No list is flagged as a draft any more. Teejay still approves the mockups before any build.

## The 8 questions

| Q | Default title | Phrase list (`question_key`) | How it's answered | Required |
|---|---|---|---|---|
| Q1 | Who did you meet, and what was reported? | `arrival_reported` | contact chip + 1 reason chip | Required on task 1 |
| Q2 | What did you find? | `found_condition` | equipment chip + 1 condition chip | Required |
| Q3 | What did you do? | `performed` | pick one or more | Required |
| Q4 | How did you verify it? | `verified` | pick one or more | Required |
| Q5 | Photos | `photo_hint` | hint chip per photo | Photo rule |
| Q6 | How did you leave the system? | `departure` | one tap, auto-advances | Required |
| Q7 | What happens next? | `follow_up` | one tap, auto-advances | If it applies (hidden after 'Restored to normal') |
| Q8 | Your notes | `anything_else` | optional chips + optional box | Optional |

Q1's contact chips and Q2's equipment chips come from site data (contacts' site links and the site's systems/devices/zones), as today. Q5 photo hint chips keep the existing photo rule.

## Tenant defaults (the fallback for every type)

- **Q1 `arrival_reported`:** Panel showing a trouble · Alarm went off, no cause found · Central station called it in · Routine visit, nothing reported · Other (add a note)
- **Q2 `found_condition`:** Device in trouble · Damaged wiring · No trouble present · Other (add a note)
- **Q3 `performed`:** Repaired the wiring · Replaced the device · Reseated connections · Adjusted the device · Other (add a note)
- **Q4 `verified`:** Tested device operation · Cleared all panel troubles · Confirmed signals with central station · Other (add a note)
- **Q5 `photo_hint`:** Work done · Display — normal · Display — troubles remaining
- **Q6 `departure`:** Restored to normal → "System restored to normal with no troubles present upon departure" *(normal end)* · Left in trouble, office notified → "System left in trouble; office notified" · Left offline, customer notified → "System left offline; customer notified" · Left on test, central station notified → "System left on test; central station notified" · Other (add a note)
- **Q7 `follow_up`:** Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note)
- **Q8 `anything_else`:** Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add

## Lists and sample notes per type

Each sample note is built only from chip picks, with the same rules as `GuidedNoteText::render` (`app/TaskNotes/GuidedNoteText.php:57-98`) plus the two additions in the data note (note wording per chip, opener per type). The generator is `src/gen.py`; the full lists are also in `chip-lists.json`.

### Service
_Ticket type. Source: TicketCatalog::TYPES (app/Tickets/TicketCatalog.php:61)._  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) |
| Q2 | What did you find? | site equipment, then: Device in trouble · Ground fault · Open circuit · Low or failed battery · Damaged wiring · Loose connection · Programming error · No trouble present · Other (add a note) |
| Q3 | What did you do? | Repaired the wiring · Replaced the device · Replaced the battery · Reseated connections · Corrected the programming · Cleaned the device · Adjusted the device · Other (add a note) |
| Q4 | How did you verify it? | Tested device operation · Cleared all panel troubles · Confirmed signals with central station · Walk-tested the zone · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (11 taps):
```
1) Upon arrival, met with Dana at the front desk, who reported a trouble on the panel; determined open circuit and loose connection on NAC 2.
A) Reseated connections and adjusted the device.
B) Tested device operation and cleared all panel troubles.
System restored to normal with no troubles present upon departure.
C) Reviewed the work with the site contact.
```

### Inspection
_Ticket type. Source: TicketCatalog::TYPES (app/Tickets/TicketCatalog.php:61); system type, not renamable (TicketLookupSettings.php:56)._  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Scheduled inspection · Re-inspection of open deficiencies · AHJ inspection, tech to assist · Other (add a note) |
| Q2 | What did the inspection find? | site equipment, then: All devices passed · Deficiencies found, listed on the report · Impairment found · Some areas not accessible · Other (add a note) |
| Q3 | What did you test? | Placed the system on test with central station · Tested all initiating devices · Tested all notification appliances · Inspected the panel and batteries · Recorded results on the inspection report · Other (add a note) |
| Q4 | How did you verify it? | Took the system off test with central station · Confirmed the panel normal at the end of the test · Reviewed the report with the site contact · Other (add a note) |
| Q5 | Photos | Inspection tag · Deficiency · Panel — normal · Display — normal |
| Q6 | How did the inspection end? | Passed, restored to normal *(normal)* · Passed with deficiencies, restored to normal · Failed, left in trouble, office notified · Impaired, fire watch advised, office notified · Other (add a note) |
| Q7 | What happens next? | Deficiency quote needed · Return to finish untested areas · AHJ report to be filed by the office · Other (add a note) |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (13 taps):
```
1) Upon arrival, met with Priya Shah, office manager, for a scheduled inspection; determined deficiencies (listed on the report) on the fire alarm system.
A) Placed the system on test with central station, tested all initiating devices, tested all notification appliances and inspected the panel and batteries.
B) Took the system off test with central station and reviewed the report with the site contact.
System restored to normal; deficiencies listed on the report.
Follow-up: deficiency quote needed.
C) Left a copy with the site contact.
```

### Install
_Ticket type. Source: TicketCatalog::TYPES (app/Tickets/TicketCatalog.php:61)._  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: New install per the job · Phase continued from the last visit · Replacing existing equipment · Punch list items · Other (add a note) |
| Q2 | What was the site ready for? | site equipment, then: Site ready for install · Rough-in complete · Site not ready, other trades working · Existing wiring reusable · Other (add a note) |
| Q3 | What did you do? | Pulled wire · Mounted devices · Terminated and dressed the wiring · Installed and powered the panel · Programmed the system · Labeled devices and circuits · Other (add a note) |
| Q4 | How did you verify it? | Tested every installed device · Confirmed signals with central station · Confirmed the panel normal with no troubles · Walked the customer through the system · Other (add a note) |
| Q5 | Photos | Installed device · Panel wiring · Label · Display — normal |
| Q6 | Where did you leave the job? | Install complete, system normal *(normal)* · Phase complete, more work scheduled · Left offline until the next phase, customer notified · Left in trouble, office notified · Other (add a note) |
| Q7 | What happens next? | Next phase to be scheduled · Material short, office to order · Inspection or acceptance test to be booked · As-builts to the office · Other (add a note) |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (11 taps):
```
1) Upon arrival, met with Luis Ortega, facilities, for the next phase of the job; determined rough-in complete on the 2nd floor east wing.
A) Mounted devices, terminated and dressed the wiring and labeled devices and circuits.
B) Tested every installed device.
Phase complete; system left in its current state with more work scheduled.
Follow-up: next phase to be scheduled.
```

### Remote
_Ticket type. Source: TicketCatalog::TYPES (app/Tickets/TicketCatalog.php:61)._  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you talk to, and what did they need? | site contacts + "No one on site", then: Customer called with a problem · Programming change requested · Central station signal issue · Video access or app issue · Other (add a note) |
| Q2 | What did you find? | site equipment, then: Programming error · Communicator not reporting · User code issue · Network or app login issue · No issue found · Other (add a note) |
| Q3 | What did you do? | Connected remotely to the panel · Changed programming as requested · Added or removed user codes · Reset the app or network login · Walked the customer through it by phone · Other (add a note) |
| Q4 | How did you verify it? | Had the customer confirm it works · Confirmed a test signal at central station · Checked the event log · Other (add a note) |
| Q5 | Photos | Screenshot of the change |
| Q6 | How did it end? | Resolved remotely *(normal)* · Needs a site visit, office notified · Customer to test and call back · Other (add a note) |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (9 taps):
```
1) Spoke with the customer by phone about a programming change; determined user code issue on the intrusion panel.
A) Connected remotely to the panel and added or removed user codes.
B) Had the customer confirm it works.
Issue resolved remotely; system normal.
```

### NFPA 72 fire alarm (incl. template 'Annual fire alarm inspection')
_Inspection code. Source: Nfpa::SUBJECTS (app/Inspections/Nfpa.php:14-18); TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78)._  
Lists not shown here come from **Inspection**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Scheduled inspection · Re-inspection of open deficiencies · AHJ inspection, tech to assist · Other (add a note) _(from Inspection)_ |
| Q2 | What did the inspection find? | site equipment, then: All devices passed · Failed smoke or heat detectors · Failed horns or strobes · Batteries failed the load test · Communicator failed to report · Deficiencies listed on the report · Other (add a note) |
| Q3 | What did you test? | Placed the system on test with central station · Tested smokes, heats and pulls · Tested horns and strobes · Tested waterflow and tamper inputs · Load-tested the batteries · Tested the communicator · Recorded results on the NFPA 72 report · Other (add a note) |
| Q4 | How did you verify it? | Took the system off test with central station · Confirmed the panel normal at the end of the test · Reviewed the report with the site contact · Other (add a note) |
| Q5 | Photos | Inspection tag · Deficiency · Panel — normal · Display — normal _(from Inspection)_ |
| Q6 | How did the inspection end? | Passed, restored to normal *(normal)* · Passed with deficiencies, restored to normal · Failed, left in trouble, office notified · Impaired, fire watch advised, office notified · Other (add a note) _(from Inspection)_ |
| Q7 | What happens next? | Deficiency quote needed · Return to finish untested areas · AHJ report to be filed by the office · Other (add a note) _(from Inspection)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (13 taps):
```
1) Upon arrival, met with Priya Shah, office manager, for a scheduled inspection; determined all devices passed on the FACP.
A) Placed the system on test with central station, tested smokes, heats and pulls, tested horns and strobes, load-tested the batteries and recorded results on the NFPA 72 report.
B) Took the system off test with central station and confirmed the panel normal at the end of the test.
System passed inspection and was restored to normal.
C) Left a copy with the site contact.
```

### NFPA 25 sprinkler
_Inspection code. Source: Nfpa::SUBJECTS (app/Inspections/Nfpa.php:14-18)._  
Lists not shown here come from **Inspection**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Scheduled inspection · Re-inspection of open deficiencies · AHJ inspection, tech to assist · Other (add a note) _(from Inspection)_ |
| Q2 | What did the inspection find? | site equipment, then: All components passed · Valve not supervised or tamper failed · Low air or water pressure · Corroded or painted heads · Waterflow switch failed · Deficiencies listed on the report · Other (add a note) |
| Q3 | What did you test? | Notified central station and the fire department · Inspected valves, gauges and heads · Flowed the inspector's test · Tested waterflow and tamper switches · Ran the main drain test · Recorded results on the NFPA 25 report · Other (add a note) |
| Q4 | How did you verify it? | Confirmed all valves open and supervised · Confirmed signals at central station · Reviewed the report with the site contact · Other (add a note) |
| Q5 | Photos | Gauge reading · Valve position · Deficiency |
| Q6 | How did the inspection end? | Passed, restored to normal *(normal)* · Passed with deficiencies, restored to normal · Failed, left in trouble, office notified · Impaired, fire watch advised, office notified · Other (add a note) _(from Inspection)_ |
| Q7 | What happens next? | Deficiency quote needed · Return to finish untested areas · AHJ report to be filed by the office · Other (add a note) _(from Inspection)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (13 taps):
```
1) Upon arrival, met with Luis Ortega, facilities, for a scheduled inspection; determined corroded or painted heads on Riser 1.
A) Notified central station and the fire department, inspected valves, gauges and heads, flowed the inspector's test and tested waterflow and tamper switches.
B) Confirmed all valves open and supervised and confirmed signals at central station.
System restored to normal; deficiencies listed on the report.
Follow-up: deficiency quote needed.
C) Left a copy with the site contact.
```

### Replace panel battery
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) _(from Service)_ |
| Q2 | What did you find? | site equipment, then: Low battery trouble · Battery failed the load test · Battery past its date code · Swollen or leaking battery · Other (add a note) |
| Q3 | What did you do? | Replaced the standby batteries · Cleared the low-battery trouble · Logged the new date code · Disposed of the old batteries · Other (add a note) |
| Q4 | How did you verify it? | Load-tested the new batteries · Confirmed the panel normal on AC and battery · Cleared all panel troubles · Other (add a note) |
| Q5 | Photos | Battery date code · Display — normal |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (10 taps):
```
1) Upon arrival, met with Dana at the front desk, who reported a device beeping or chirping; determined battery past its date code on the FACP.
A) Replaced the standby batteries and logged the new date code.
B) Load-tested the new batteries and confirmed the panel normal on AC and battery.
System restored to normal with no troubles present upon departure.
```

### Motion / sensor / contact trouble
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) _(from Service)_ |
| Q2 | What did you find? | site equipment, then: Zone faulted · Low sensor battery · Misaligned magnet · Damaged sensor · Damaged wiring · Other (add a note) |
| Q3 | What did you do? | Replaced the sensor battery · Realigned the magnet · Replaced the sensor · Repaired the wiring · Reseated the sensor · Other (add a note) |
| Q4 | How did you verify it? | Walk-tested the zone · Confirmed the panel ready to arm · Confirmed signals with central station · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (9 taps):
```
1) Upon arrival, met with Dana at the front desk, who reported the system will not arm or reset; determined misaligned magnet on Zone 7 back door.
A) Realigned the magnet.
B) Walk-tested the zone and confirmed the panel ready to arm.
System restored to normal with no troubles present upon departure.
```

### Unable to arm / keypad trouble
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) _(from Service)_ |
| Q2 | What did you find? | site equipment, then: Zone left open · Keypad not communicating · Keypad damaged · User code issue · Power or battery issue · Other (add a note) |
| Q3 | What did you do? | Cleared the open zone · Reseated the keypad wiring · Replaced the keypad · Reset the user codes · Walked the customer through arming · Other (add a note) |
| Q4 | How did you verify it? | Confirmed the system arms and disarms · Had the customer arm it · Confirmed signals with central station · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (10 taps):
```
1) Upon arrival, met with Dana at the front desk, who reported the system will not arm or reset; determined keypad not communicating on the front keypad.
A) Reseated the keypad wiring and walked the customer through arming.
B) Confirmed the system arms and disarms and had the customer arm it.
System restored to normal with no troubles present upon departure.
```

### Cameras down / video trouble
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Cameras down · No recording · Can't view on the app · Other (add a note) |
| Q2 | What did you find? | site equipment, then: Camera offline · Recorder not recording · Hard drive failed · Power or PoE switch issue · Network issue · Other (add a note) |
| Q3 | What did you do? | Rebooted the recorder · Replaced the camera · Replaced the hard drive · Reset the PoE port · Re-aimed and refocused the camera · Other (add a note) |
| Q4 | How did you verify it? | Confirmed live view on every camera · Confirmed recording on playback · Confirmed the app works for the customer · Other (add a note) |
| Q5 | Photos | Camera view · Recorder screen |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (11 taps):
```
1) Upon arrival, met with Luis Ortega, facilities, who reported cameras down; determined camera offline and power or PoE switch issue on Camera 4 loading dock.
A) Reset the PoE port and re-aimed and refocused the camera.
B) Confirmed live view on every camera and confirmed recording on playback.
System restored to normal with no troubles present upon departure.
```

### Install / replace communicator
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Install)._  
Lists not shown here come from **Install**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: New install per the job · Phase continued from the last visit · Replacing existing equipment · Punch list items · Other (add a note) _(from Install)_ |
| Q2 | What was the site ready for? | site equipment, then: Old communicator failing · Network sunset (3G/LTE) · No signal at the panel location · Other (add a note) |
| Q3 | What did you do? | Installed the new communicator · Programmed and registered it · Moved the antenna for signal · Labeled the communicator · Other (add a note) |
| Q4 | How did you verify it? | Confirmed test signals at central station · Checked the signal strength · Confirmed the panel normal · Other (add a note) |
| Q5 | Photos | Communicator install · Signal strength |
| Q6 | Where did you leave the job? | Install complete, system normal *(normal)* · Phase complete, more work scheduled · Left offline until the next phase, customer notified · Left in trouble, office notified · Other (add a note) _(from Install)_ |
| Q7 | What happens next? | Next phase to be scheduled · Material short, office to order · Inspection or acceptance test to be booked · As-builts to the office · Other (add a note) _(from Install)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (11 taps):
```
1) Upon arrival, met with Dana at the front desk for a replacement of existing equipment; determined network sunset (3G/LTE) on the FACP.
A) Installed the new communicator, programmed and registered it and labeled the communicator.
B) Confirmed test signals at central station and checked the signal strength.
Install complete; system left normal with no troubles.
```

### Smoke detector trouble
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) _(from Service)_ |
| Q2 | What did you find? | site equipment, then: Dirty detector · Detector out of sensitivity · Loose head or base · Failed detector · Damaged wiring · Other (add a note) |
| Q3 | What did you do? | Cleaned the detector · Reseated the detector · Replaced the detector like-for-like · Repaired the base wiring · Other (add a note) |
| Q4 | How did you verify it? | Tested the detector with smoke · Confirmed the detector clear at the panel · Took the system off test · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (10 taps):
```
1) Upon arrival, met with Dana at the front desk, who reported a trouble on the panel; determined dirty detector on Smoke detector 2nd floor corridor.
A) Cleaned the detector and reseated the detector.
B) Tested the detector with smoke and confirmed the detector clear at the panel.
System restored to normal with no troubles present upon departure.
```

### FACP / fire alarm trouble
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) _(from Service)_ |
| Q2 | What did you find? | site equipment, then: Ground fault · Open circuit · AC power loss · Battery trouble · Communicator trouble · Panel hardware fault · Other (add a note) |
| Q3 | What did you do? | Reviewed the panel history · Repaired the wiring · Restored AC power · Replaced the panel board · Cleared the trouble · Other (add a note) |
| Q4 | How did you verify it? | Cleared all panel troubles · Confirmed signals with central station · Took the system off test · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (10 taps):
```
1) Upon arrival, met with Dana at the front desk, who reported a trouble on the panel; determined ground fault on NAC 2.
A) Reviewed the panel history and repaired the wiring.
B) Cleared all panel troubles and took the system off test.
System restored to normal with no troubles present upon departure.
```

### Access control / gate / door
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Door won't unlock · Door won't lock · Gate stuck · Fob not working · Other (add a note) |
| Q2 | What did you find? | site equipment, then: Reader not reading · Strike or maglock failed · Door out of alignment · Power supply failed · Fob or card not enrolled · Other (add a note) |
| Q3 | What did you do? | Replaced the reader · Replaced the strike or maglock · Adjusted the door and closer · Replaced the power supply · Enrolled the fobs · Other (add a note) |
| Q4 | How did you verify it? | Tested the open, lock and close cycle · Had the customer badge in · Checked the event log · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (9 taps):
```
1) Upon arrival, met with Luis Ortega, facilities, who reported the door will not unlock; determined strike or maglock failed on Main entry door.
A) Replaced the strike or maglock.
B) Tested the open, lock and close cycle and had the customer badge in.
System restored to normal with no troubles present upon departure.
```

### Smoke detector replacement
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) _(from Service)_ |
| Q2 | What did you find? | site equipment, then: Detector past its 10-year life · Detector failed testing · Detector damaged · Other (add a note) |
| Q3 | What did you do? | Replaced the detector like-for-like · Programmed the new detector · Labeled the date on the new detector · Other (add a note) |
| Q4 | How did you verify it? | Tested the new detector with smoke · Confirmed the zone clear at the panel · Took the system off test · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (10 taps):
```
1) Upon arrival, met with Priya Shah, office manager, who reported a device beeping or chirping; determined detector past its 10-year life on Smoke detector room 210.
A) Replaced the detector like-for-like and labeled the date on the new detector.
B) Tested the new detector with smoke and confirmed the zone clear at the panel.
System restored to normal with no troubles present upon departure.
```

### Waterflow / sprinkler / OS&Y trouble
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) _(from Service)_ |
| Q2 | What did you find? | site equipment, then: Tamper switch out of adjustment · Valve partly closed · Waterflow switch failed · Damaged wiring · Other (add a note) |
| Q3 | What did you do? | Adjusted the tamper switch · Opened and secured the valve · Replaced the switch · Repaired the wiring · Other (add a note) |
| Q4 | How did you verify it? | Tested switch operation · Confirmed the signal clear at the panel · Took the system off test · Other (add a note) |
| Q5 | Photos | Valve position · Switch |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (9 taps):
```
1) Upon arrival, met with Luis Ortega, facilities, who reported a trouble on the panel; determined tamper switch out of adjustment on OS&Y valve riser 1.
A) Adjusted the tamper switch.
B) Tested switch operation and confirmed the signal clear at the panel.
System restored to normal with no troubles present upon departure.
```

### Delayed egress / fire door
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) _(from Service)_ |
| Q2 | What did you find? | site equipment, then: Mag lock not releasing · Hold-open not releasing · Timer out of adjustment · Door out of alignment · Other (add a note) |
| Q3 | What did you do? | Replaced the mag lock · Replaced the hold-open · Adjusted the timer · Adjusted the door and closer · Other (add a note) |
| Q4 | How did you verify it? | Tested the 15-second countdown · Confirmed the door releases on fire alarm · Confirmed the door latches when closed · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (9 taps):
```
1) Upon arrival, met with Luis Ortega, facilities, who reported a device beeping or chirping; determined hold-open not releasing on Stair 2 exit door.
A) Replaced the hold-open.
B) Confirmed the door releases on fire alarm and confirmed the door latches when closed.
System restored to normal with no troubles present upon departure.
```

### Pull station trouble
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) _(from Service)_ |
| Q2 | What did you find? | site equipment, then: Pull station damaged · Cover missing · Loose or open wiring · Station stuck in alarm · Other (add a note) |
| Q3 | What did you do? | Replaced the pull station · Installed a new cover · Repaired the wiring · Reset the station · Other (add a note) |
| Q4 | How did you verify it? | Tested activation and reset · Confirmed the signal clear at the panel · Took the system off test · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (9 taps):
```
1) Upon arrival, met with Dana at the front desk, who reported the panel in alarm; determined station stuck in alarm on Pull station main lobby.
A) Reset the station.
B) Tested activation and reset and confirmed the signal clear at the panel.
System restored to normal with no troubles present upon departure.
```

### Timer test / no timer test
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) _(from Service)_ |
| Q2 | What did you find? | site equipment, then: Timer test not received · Wrong timer test interval · Communicator not reporting · Other (add a note) |
| Q3 | What did you do? | Corrected the timer test programming · Rebooted the communicator · Sent a manual test · Other (add a note) |
| Q4 | How did you verify it? | Had central station confirm the timer test · Noted the next timer test time · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (9 taps):
```
1) Upon arrival, met with Dana at the front desk, who reported a central station alert; determined wrong timer test interval on the communicator.
A) Corrected the timer test programming and sent a manual test.
B) Had central station confirm the timer test.
System restored to normal with no troubles present upon departure.
```

### Failure to communicate
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) _(from Service)_ |
| Q2 | What did you find? | site equipment, then: Phone line down · Cell signal too low · Communicator failed · Account programming wrong · Other (add a note) |
| Q3 | What did you do? | Moved the communicator antenna · Replaced the communicator · Corrected the account programming · Repaired the wiring · Other (add a note) |
| Q4 | How did you verify it? | Confirmed test signals at central station · Checked the signal strength · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (9 taps):
```
1) Upon arrival, met with Dana at the front desk, who reported a central station alert; determined cell signal too low on the communicator.
A) Moved the communicator antenna.
B) Confirmed test signals at central station and checked the signal strength.
System restored to normal with no troubles present upon departure.
```

### Ground fault trouble
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) _(from Service)_ |
| Q2 | What did you find? | site equipment, then: Ground fault on a NAC · Ground fault on an SLC · Water in a device box · Pinched wire · Other (add a note) |
| Q3 | What did you do? | Isolated the grounded circuit · Repaired the pinched wire · Dried and resealed the box · Replaced the damaged device · Other (add a note) |
| Q4 | How did you verify it? | Confirmed the ground fault cleared at the panel · Tested the repaired circuit · Took the system off test · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (11 taps):
```
1) Upon arrival, met with Dana at the front desk, who reported a trouble on the panel; determined ground fault on a NAC and pinched wire on NAC 2.
A) Isolated the grounded circuit and repaired the pinched wire.
B) Confirmed the ground fault cleared at the panel and tested the repaired circuit.
System restored to normal with no troubles present upon departure.
```

### Duct detector trouble
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Panel showing a trouble · Panel in alarm · Device beeping or chirping · System won't arm or reset · Central station called it in · Recurring problem, back again · Other (add a note) _(from Service)_ |
| Q2 | What did you find? | site equipment, then: Dirty duct detector · Sampling tube blocked · Relay not shutting down the unit · Failed duct detector · Other (add a note) |
| Q3 | What did you do? | Cleaned the duct detector · Cleared the sampling tube · Repaired the shutdown relay · Replaced the duct detector · Other (add a note) |
| Q4 | How did you verify it? | Tested the detector with smoke · Confirmed the unit shuts down on alarm · Took the system off test · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (9 taps):
```
1) Upon arrival, met with Luis Ortega, facilities, who reported a trouble on the panel; determined dirty duct detector on Duct detector RTU-3.
A) Cleaned the duct detector.
B) Tested the detector with smoke and confirmed the unit shuts down on alarm.
System restored to normal with no troubles present upon departure.
```

### Fire inspection repairs
_Task template. Source: TaskTypeSeeds::TEMPLATES (app/TaskTypes/TaskTypeSeeds.php:23-78) (kind Service)._  
Lists not shown here come from **Service**.  

| Q | Question | Chips (tap order) |
|---|---|---|
| Q1 | Who did you meet, and what was reported? | site contacts + "No one on site", then: Repairs from the inspection · Re-inspection after repairs · Other (add a note) |
| Q2 | What did you find? | site equipment, then: Deficiencies from the last inspection · Some deficiencies already fixed · Parts on hand for all repairs · Other (add a note) |
| Q3 | What did you do? | Repaired each listed deficiency · Replaced failed devices · Replaced the batteries · Updated the inspection report · Other (add a note) |
| Q4 | How did you verify it? | Retested every repaired device · Confirmed the panel normal · Took the system off test · Other (add a note) |
| Q5 | Photos | Work done · Display — normal · Display — troubles remaining _(from Tenant defaults)_ |
| Q6 | How did you leave the system? | Restored to normal *(normal)* · Left in trouble, office notified · Left offline, customer notified · Left on test, central station notified · Other (add a note) _(from Tenant defaults)_ |
| Q7 | What happens next? | Return visit needed, office to schedule · Parts needed, office to order · Quote needed for the repair · Customer to call the office · Other (add a note) _(from Tenant defaults)_ |
| Q8 | Your notes | Reviewed the work with the site contact · Left a copy with the site contact · Customer signed on the phone · Nothing else to add _(from Tenant defaults)_ |

Sample work note, built only from chip picks (10 taps):
```
1) Upon arrival, met with Priya Shah, office manager, who reported deficiencies to repair from the inspection; determined deficiencies from the last inspection on the fire alarm system.
A) Repaired each listed deficiency and updated the inspection report.
B) Retested every repaired device and confirmed the panel normal.
System restored to normal with no troubles present upon departure.
```

## Mockups

All mobile screens are 430x932 pt rendered @3x (1290x2796), the same size as the approved walkthrough reshoot. They reuse the approved Q6 chip style (`walkthrough-shots-91e79733/vt_11_…png`; colors and chip sizes from `src/guidedNotes/ui/parts.tsx:10-32,154-158`, Inter). HTML is in `src/html/`, rendered with the box's existing headless Chrome (`src/shot.mjs`, no installs).

| File | Shows |
|---|---|
| `01-chip-question.png` | Q3 "What did you do?" for Smoke detector trouble, 2 chips picked, Other last, live "Adds to the notes" line |
| `02-outcome-question.png` | Q6 outcome chips as finished sentences, one tap, "Restored to normal" picked |
| `03-other-note-rule.png` | Q2 with Other picked, "No" typed, red rule message, Next locked |
| `04-your-notes.png` | Q8 "Your notes" (optional): closing chips plus optional box, Skip |
| `05-notes-preview.png` | Review screen with the note built from 10 taps, 0 typed |
| `06-settings-editor.png` | Office Settings editor (1440x900 @2x): type list (4 walkthrough types, Meeting/Office/Sales/Task marked "No walkthrough", Maintenance shown as using Service), inherited vs own lists, chip text vs note wording, "Normal end" toggle, live sample note |

## Data note: how this fits `guided_note_phrases` and `task_guided_notes`

**What already fits, with no change:**
- `task_guided_notes` (`database/migrations/2026_12_03_170000_create_guided_task_notes_tables.php:73-105`) stores one `answers` object per task plus `rendered_text`. The answers shape (`app/TaskNotes/GuidedAnswers.php:39-48`) already holds phrase ids and one `text` per question. Chip picks are phrase ids. The Other note goes in that question's existing `text`. Your notes is `anything_else.phrase_ids` + `anything_else.text`. So `task_guided_notes` and the push payload need no new columns.
- `guided_note_phrases` (same migration, `:25-46`) already has one row per chip: `question_key` (8 keys, `:38`, widened for `photo_hint` in `2026_12_03_190000_allow_photo_hint_guided_phrase_key.php:147`), `label` varchar(120), `sort`, `active`, and `task_type_id` (null = tenant default, set = template override). The 17 template lists are plain template overrides today.
- Archiving (active=false, `GuidedNotePhraseController.php:23-26`) keeps old answers readable when a chip is removed.

**What's missing (all additive and nullable, behind a new flag that defaults off; off = today's behavior):**
1. **Scope per ticket type and NFPA code.** Phrases are scoped only by `task_type_id`. Add `ticket_type_id` (nullable FK to `ticket_types`, same pattern as `task_types.ticket_type_id`, `2026_12_02_100000_create_task_types_table.php:184,202`) and `inspection_code` varchar(16) (NFPA 72/25). Lookup per question: template → NFPA code → ticket type → tenant default. The pull already sends every active phrase (`app/TaskNotes/GuidedNotePull.php:43-46`); `presentPhrase` (`:49-58`) adds the 2 fields, and the app's `resolvePhrases` (`src/guidedNotes/contract.ts:90-98`) adds the extra steps. The active-label unique index (`:45`) widens to include both. Without this, each ticket type would need a stand-in template, and only one active template can point at a ticket type (`:207`).
2. **Chip text vs note wording (`note_text`, varchar 255).** Outcome chips read as sentences on the phone ("Restored to normal"), but the renderer puts "System left " in front of any departure label it doesn't know (`GuidedNoteText.php:80`, map at `:27-31`). That would print "System left restored to normal." With `note_text`, the note uses the chip's own wording, and outcome chips are written as their own sentence.
3. **Stable "normal end" marker (`marker`, varchar 16, 'normal').** Today the Q7 skip matches the label text "normal no troubles" (`src/guidedNotes/model.ts:87-101`; there is no stable marker, `model.ts:7-8`). New outcome labels would break that. The editor shows it as the "Normal end (skips Q7)" toggle, exactly one per Q6 list.
4. **Question titles and line-1 opener per type.** Titles are fixed in the app (`src/guidedNotes/ui/GuidedTaskFlow.tsx:89-96`), and line 1 always says "who reported" (`GuidedNoteText.php:70-72`). Inspections and installs read better as "met with X for a scheduled inspection", and Remote as "Spoke with X about …". Proposed: a small `guided_note_questions` table (tenant, same 3 scopes, `question_key`, `title` varchar(80), `opener` one of reported / for / spoke / office).
5. **The short-phrase rule.** `text` today accepts any non-empty string up to 2000 characters (`GuidedAnswers.php:30`). Add one shared check, in the app before Next (`stepState`, `model.ts:175-208`) and on the server in `GuidedNotePush` before the `missing()` check (`app/TechSync/Push/GuidedNotePush.php:144`). It rejects with a new reason `guided_note_too_short` naming the question. Rule: trim, lower-case, drop punctuation; reject when fewer than 2 words or the whole text is one of y, yes, yeah, yep, n, no, nope, na, n/a, none, nothing, ok, okay, k, done, good, fine, same. "Nothing else to add" stays a chip.
6. **Other (add a note)** is app-only. There's no phrase row for it. The app adds it as the last chip on Q1-Q4, Q6 and Q7, and the box (`TypeOrDictate`, `src/guidedNotes/ui/parts.tsx:62-93`, shown on every question today) only opens behind it.
7. **Settings API.** `GuidedNotePhraseController` (`app/Http/Controllers/Settings/GuidedNotePhraseController.php:32-50` index, `:52-72` store) takes `task_type_id` today. It would also take `ticket_type_id`, `inspection_code`, `note_text` and `marker`, and the screen-20 editor grows into mockup 06.
8. **Seeding.** `chip-lists.json` is the proposed seed. Seed it the same way as `task-types:seed-techqa` (`TaskTypeSeeds.php:20,86-121`): tenant 3 first, matched by label, and never overwriting office edits.

**Wording rule for chip authors:** start with a normal word or an all-caps acronym. `GuidedNoteText::lower` (`:133-141`) lower-cases the first letter unless the second letter is a capital or a digit, so "PoE switch" would print as "poE switch". The lists here avoid that.

**Open questions for Teejay:** none on the lists (answered at 7:00 PM, see the rulings above). The mockups still need his approval before any build.

## Files

- `README.md` (this file), `chip-lists.json` (every list, with the parent each question inherits from, plus each sample note)
- `01-…05-*.png` (mobile), `06-settings-editor.png` (desktop)
- `src/lists.py`, `src/gen.py` (lists and note builder), `src/html/*.html`, `src/shot.mjs`
- `SHA256SUMS`
