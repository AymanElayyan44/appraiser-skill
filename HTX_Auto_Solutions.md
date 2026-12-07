# HTX Auto Solutions

Collision repair, towing, and diagnostics — Houston, TX
6631 Cherrytree St, Houston, TX 77092
Shop: (832) 770-1170 · service@htxautomotive.com
Operator: Adam (cell) · 281-758-9226

Entity name on all documents: "HTX Auto Solutions" (no hyphens, no LLC, no AME).
Tow invoices are issued under **MoTow**, 3820 Pinemont Dr, Houston, TX 77091, not HTX.

Services: collision estimating, supplement writing, shop management, Texas vehicle title/lien processing, crash-scene incident response (Harris County Sheriff's Office authorization), mechanical/electrical diagnostics and repair. BMW TIS/AIR access. Primary estimating platform: CCC ONE.

---

## 1. Shop Rates & Defaults

| Item | Default | Notes |
|---|---|---|
| Body labor | $79.00/hr | |
| Refinish labor | $79.00/hr | Split out if carrier itemizes separately |
| Frame/structural labor | $79.00/hr | |
| Mechanical labor | $79.00/hr | Flag if carrier expects a higher mech rate |
| Paint & materials | $42.00/refinish hr | Switch to invoice/capped when materials invoice provided |
| Parts | OEM, always | List OEM part numbers |
| Pre-scan | $65.00 flat | Sublet if dealer-performed; attach invoice |
| Post-scan | $65.00 flat | Required after any electrical/ADAS-adjacent repair |
| Calibration | Sublet at cost | Static/dynamic; cite OEM position statement only if it applies to the vehicle and repair |
| Hazmat / shop supplies | Per carrier cap | Itemize if uncapped |

These are the shop's posted/door rates — the negotiating starting point, not legal floors.

### Total-Loss / Storage Invoice (standard lines — matches WIP board)

| Line | Rate | Tax |
|---|---|---|
| Tow | $734.50 | Non-taxable |
| Preservation | $295.00 | Non-taxable |
| Car Cover / Tarp | $175.00 | Taxable |
| Pre-Scan | $185.00 | Non-taxable |
| Tear-Down | $550.00 | Non-taxable |
| Blueprint | $395.00 | Non-taxable |
| Admin | $395.00 | Non-taxable |
| Clean-Up | $200.00 | Non-taxable |
| Lot Fee | $150.00 | Non-taxable |
| Lift Fee / Vehicle Parking & Handling | $110.00/day | Taxable |

- Sales tax 8.25% on taxable lines only.
- Days are counted intake through through-date, both days included.
- The daily line is always "Lift Fee / Vehicle Parking & Handling" — never "Storage."
- The WIP board's Charges window is the source of truth for these lines. Use these unless told otherwise for a specific job.

---

## 2. Estimating Workflow

CCC ONE is the estimate of record by default. Three deliverable paths:

| Path | Use when | Output |
|---|---|---|
| **Gap analysis** (F-250 path) | HTX estimate + carrier appraisal to reconcile | Side-by-side gap table + cover summary |
| **Portal supplement** (Subaru path) | Supplement No. 2+ for B2B portal | Lean, reason-coded line list + justifications |
| **Form estimate of record** (Tesla/Mondragon path) | Standalone form-style estimate with embedded supplement | Rendered PDF + companion photo exhibit |

### Step 1 — Intake
- Year/make/model/trim, VIN, mileage
- Carrier, claim #, adjuster
- Loss type, primary impact area
- Structural/frame involvement
- Repair-vs-replace posture on major panels
- Docs on hand: HTX estimate, carrier appraisal, photos, measurements, scan reports, parts invoices

### Step 2 — Build (pick the path)

### Step 3 — Justify every line (strongest first)
1. OEM repair procedure / position statement (cite the document)
2. Measured evidence (readings beyond tolerance)
3. CCC ONE P-page included vs. not-included logic
4. Published labor times — CCC/MOTOR first; ALLDATA or OEM flat-rate if not in MOTOR or disputed
5. I-CAR repair methods
6. Photo documentation
7. Industry-standard reference (only if nothing stronger)

Rules:
- Labor hours are never guessed — every hour traces to MOTOR, ALLDATA, OEM time, or documented actual (teardown-clocked).
- Never cite a bulletin without confirming its production-date window and VIN applicability.

### Step 4 — Output
Totals math explicit and reproducible; subtotals per bucket so each number can be defended line-by-line with the adjuster.

---

## 3. Gap Analysis (vs. Carrier Appraisal)

**Six buckets** — every discrepancy goes in exactly one:

1. **Labor rate delta** — carrier rate vs. $79/hr × approved hours, by labor type
2. **OEM vs. aftermarket/recycled** — price delta, with OEM part # and basis
3. **Missing line items** — swept against the operations checklist; P-page reason for each
4. **Paint & materials** — refinish hrs × rate, or invoice if capped
5. **Sublet** — scans, calibrations, alignment, glass (invoices attached)
6. **Betterment / appearance allowance** — called out separately

**Procedure:** map lines by part/operation (not line #) → per-line deltas → bucket subtotals → verify sum = HTX total − carrier total → rank by dollars → attach justification.

**Table columns:**
`Line / Operation | OEM Part # | HTX Qty | HTX $ | Carrier $ | Δ | Bucket | Basis`

Cover summary example: *"Total gap $8,812. Primary drivers: missing operations ($3,940) and OEM vs. recycled parts ($2,706). Labor rate delta $1,580 at posted $79/hr."*

---

## 4. Supplements (B2B Portal)

Lean = only lines that are genuinely owed and defensible on first read.

**Structure:**
1. Header — vehicle, VIN, mileage, carrier, claim #, adjuster, supplement #, date, HTX RO #
2. Summary line — what it adds + revised total
3. Line list — operation, OEM part #, qty, labor type/hrs, $, reason code
4. Justification blocks — one paragraph per major item
5. Revised totals — parts / body / refinish / frame / mech / P&M / sublet, grand total, delta vs. prior approved

**Reason codes:**

| Code | Meaning |
|---|---|
| `OEM-PROC` | Required by OEM repair procedure |
| `OEM-POS` | Supported by OEM position statement |
| `MEAS` | Structural measurement beyond tolerance |
| `NOT-INCL` | Not-included operation per CCC ONE P-pages |
| `ACCESS` | Access/overlap exposed during teardown |
| `SUBLET` | Sublet at cost, invoice attached |
| `CORR` | Corrosion protection after structural/panel work |

**Structural:** cite measurement point, reading vs. nominal, tolerance exceeded, and the OEM procedure tied to the chosen operation. Rebuild garbled printouts into a clean reading/nominal/deviation table.

---

## 5. Form Estimate of Record (Tesla/Mondragon Path)

Established 09/2026 on a 2026 Tesla Model 3 (UAIS claim).

**Document layout — one continuous line grid:**
1. Header strip — logo, "ESTIMATE OF RECORD," shop line, date, "Submitted To: [carrier] | Supplement: S#," Est No.
2. Three-column meta — Claim Info | Vehicle | Owner/Appraiser
3. Estimate detail:
   - Carrier estimate transcribed exactly, per-line totals at their rate (must cross-foot to their printed gross)
   - S# — Labor rate adjustment (ADJ lines)
   - S# — Added operations, teardown-confirmed (shop rate)
   - S# — Parts quality, OEM required (ADJ deltas referencing carrier line #)
4. Labor & parts summary
5. Grand total — revised gross → deductible → net → previously approved → **additional amount owed**
6. Notes & estimator remarks

**Photo exhibit (separate PDF):** "PHOTO DOCUMENTATION — SUPPLEMENT S#," exhibits P-1, P-2…; overview shots first, then close-ups; each with "Documented Damage" and "Supports Estimate Lines." Max ~8 photos.

**Carrier PDF extraction:** Audatex/CCC fonts garble `pdftotext` → use `pdftoppm -png -r 150` + `tesseract --psm 6`. Rebuild their math to the penny first.

**Rendering (wkhtmltopdf):** scale all px ×1.75 *before* splicing base64 images; photos ≤1100px JPEG q78; QA with `pdfinfo`, visual check, and `pdftotext | grep` on totals.

**EV / Tesla sweep:**
- HV disable/enable before any welding
- Drive unit R&I & inspect when underbody contact reaches the case
- Halfshaft if contact is at the inner joint boss
- HV battery findings reserved as named S2 trigger
- Structural = Setup & Measure only until printout
- Tesla parts: Highland (2024+) numbers differ from legacy; VIN-validate in Tesla EPC
- OEM-only — dispute every PXN/LKQ line as a quality delta

---

## 6. Commonly-Missed Operations Checklist

**Diagnostic / electronic**
- [ ] Pre-repair scan
- [ ] Post-repair scan
- [ ] ADAS calibration (static/dynamic)
- [ ] Battery R&I / disconnect
- [ ] Steering angle sensor reset
- [ ] Module programming/initialization

**Body / structural**
- [ ] Corrosion protection (cavity wax, weld-through primer)
- [ ] Feather, prime, block adjacent panels
- [ ] Cover / mask for overspray
- [ ] R&I vs. R&R checked on every part
- [ ] Access / overlap operations
- [ ] Weld burn / backside anti-corrosion
- [ ] Sectioning where OEM permits
- [ ] Test fit / mock-up of structural parts

**Refinish**
- [ ] Clear coat (multi-stage where applicable)
- [ ] Tint / blend adjacent panels
- [ ] Edge / jamb refinish
- [ ] Underside / inner structure refinish
- [ ] De-nib and finesse

**Materials / sublet**
- [ ] P&M at posted rate or invoice
- [ ] Hazardous waste disposal
- [ ] Shop supplies (if uncapped)
- [ ] Alignment after suspension/structural
- [ ] Glass / urethane cure time
- [ ] Calibration at cost

**Administrative**
- [ ] Cycle-time / storage
- [ ] Tow / mobility
- [ ] Diagnostic time documentation
- [ ] Supplement processing (where allowed)

---

## 7. Terminology Discipline

- **Warranty** repair ≠ **goodwill** assistance
- **Supplement** (added scope) ≠ **total loss**
- **R&I** (remove & reinstall) ≠ **R&R** (remove & replace)
- **Included** ≠ **not-included** operation (CCC ONE P-pages)

---

## 8. Diagnostic Workflow

**Rules:** answer first; one step at a time when working live; every cause tied to a test; cheapest/fastest test first; freeze-frame and live data before parts; no invented TSB/bulletin numbers.

**Steps:**
1. **Decode every code** — definition, subsystem, generic vs. manufacturer-specific; group related codes
2. **Pull live recalls** — `https://api.nhtsa.gov/recalls/recallsByVehicle?make={MAKE}&model={MODEL}&modelYear={YEAR}` (recalls ≠ complaints)
3. **Rank causes** — cause / test / where / expected vs. fail
4. **Narrow with scan data** — name the PIDs/freeze-frame fields
5. **Confirm before condemning** — one definitive measurement before any part is ordered

**Code-family quick reference:**

| Family | Subsystem | First instinct |
|---|---|---|
| P0100–P0199 | Fuel / air metering | MAF, MAP, IAT, fuel trims |
| P0200–P0299 | Injector / fuel | Injector resistance, drivers, fuel pressure |
| P0300–P0319 | Misfire | Spark, fuel, compression by cylinder |
| P0320–P0399 | Ignition / timing | Crank/cam correlation, coils |
| P0400–P0449 | EGR / emissions | EGR flow, valve command vs. actual |
| P0450–P0499 | EVAP | Smoke test, purge/vent solenoids |
| P0500–P0599 | Speed / idle / aux | VSS, IAC, switches |
| P0600–P0699 | ECM | Power/grounds, software, drivers |
| P0700–P0899 | Transmission | Fluid first, pressure, solenoids |
| U0xxx | CAN / network | Module power/ground, bus ≈60Ω, wiring |
| C-codes | Chassis | Wheel-speed sensors, hydraulic unit |
| B-codes | Body | Module power/ground, continuity, OEM scan |

**Misfire method (P0300 / P030x):** freeze-frame → misfire counters (one cylinder = localize; all = common cause) → coil/plug swap, fuel pressure, smoke test → compression/leak-down only if spark & fuel clear → confirm with counters after fix.

---

## 9. Front Office / Admin Procedures

### Rule #1 — If you don't know, ask Adam
No guessing on charges, releases, insurance requests, or what a customer is owed. Call/text Adam at 281-758-9226, then get back to the person.

### Car files
One file per vehicle, made the day it arrives. Label: **owner last name, year/make/model, last 6 of VIN.**

Contents:
- Intake form (Jotform) with photos
- Signed owner authorization
- Carrier name, claim #, adjuster name/phone
- Tow invoice
- Estimate and supplements
- All emails/letters with carrier or owner
- Charges/invoice
- Release paperwork

Anything new goes in the file the same day.

### Releases
No car leaves until **paid in full and Adam approves.** No exceptions.

1. Pull the car file
2. Confirm identity and authorization (claim # must match for carrier/salvage — Copart, IAA, etc.)
3. Get current charges from Adam (storage accrues daily)
4. Collect payment in full — card, check, or carrier payment confirmation
5. Signed release: name, company, phone, driver's license
6. Copy of payment + release into the file
7. Mark released with date and who took it

If anything doesn't line up or someone is pushing — stop and call Adam.

### Phone calls
Log every call: caller name/company/callback, vehicle, what they want, what you told them, next step and owner. Note goes in the car file; text it to Adam if he's needed. **No promises on the phone** — no prices, dates, or discounts.

---

## 10. WIP Board

Live board: https://claude.ai/artifact/M6atqTAvTft5vTgpGfx18r

Appraisal board (AME): https://claude.ai/artifact/BuQdpHK3TgGphvSv9McTp3 — one card per valuation file; status Received → Comps → Report Sent → Negotiating → Settled → Closed. Valuation work itself runs in a Claude chat ("value this vehicle").

**Status flow:** Intake → Estimate → Supplement → Parts → Repair → Total Loss → Awaiting Pickup → Released

**Fields tracked:** year/make/model, VIN, owner, carrier, claim #, adjuster, RO # (`RO-YYYYMMDD-###`), intake date, status, balance, P&H $/day, balance-through date, promised/pickup date, next action, notes.

**Aging flags:** under 15 days (green) · 15–30 days (amber) · over 30 days (red)

**Dashboard stats:** vehicles on lot, balance outstanding, oldest on lot, over 30 days, no next action.
