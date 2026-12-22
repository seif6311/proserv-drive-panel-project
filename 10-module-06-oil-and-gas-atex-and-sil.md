# Module 6 — Oil & Gas Industry Fundamentals, ATEX/IECEx & Functional Safety (Priority 2)

> **Why Module 6 Matters:** Your background is water/wastewater. Proserv doesn't expect a graduate controls engineer to be a petroleum engineer, **but** you MUST speak the language of upstream/midstream facilities, hazardous areas (ATEX/IECEx), ESD/F&G, and SIL/HAZOP confidently—especially for onshore/offshore commissioning!

---

## 1. Industry Value Chain & Facility Types

| Sector | What Happens | Automation & Proserv Relevance |
| :--- | :--- | :--- |
| **Upstream (E&P)** | Drilling, wellheads, subsea trees, production platforms/FPSOs, initial 3-phase separation (oil/gas/water) | Subsea controls (**Artemis 2G / ACT / MDIS**), **WHCP**, subsea sampling (**SSC**), allocation & export metering |
| **Midstream** | Gathering pipelines, compressor/pump stations, gas processing plants, LNG/oil terminals, tank farms, tanker loading (CALM buoys, FSUs) | **Fiscal & custody transfer metering skids** (Cumbernauld core!), proving, pipeline leak/uncertainty monitoring |
| **Downstream** | Refineries, petrochemical plants, fuel distribution terminals | Custody transfer truck/ship loading skids, analyzers |

---

## 2. Hydrocarbon Production Path (Wellhead → Export Metering)

```
[Reservoir] ─► [Subsea / Surface Christmas Tree (Valves/Choke)] ─► [Production Manifold]
                                                                            │
   ┌─── Produced Water ──► [Water Treatment / Magmeter] ──► Overboard/Reinject
   │
   ▼
[3-Phase Separator] ─── Gas ──► [Scrubber / Dehydration / Compression] ─► [Gas Export Metering Skid]
   │
   └─── Crude Oil ────► [Desalter / Stabiliser / Surge Tank] ───────────► [Oil Export Metering + Prover]
```

- **Wellhead & Christmas Tree:** Assembly of master, wing, swab, and choke valves mounted atop the well. Controlled by a **Wellhead Control Panel (WHCP)** (topside) or **Subsea Control Module (SCM)** + **Master Control Station (MCS)** (subsea).
- **Production Manifold:** Combines flow from multiple wells into production or test headers (where individual wells are routed to a test separator/MPFM to measure well allocation).
- **3-Phase Separator:** Gravity vessel splitting **Gas** (top), **Crude Oil** (middle, over weir), and **Produced Water** (bottom). *Controls focus:* Level PID (oil & water interface via GWR/DP), Pressure PID (gas back-pressure valve), `LSHH`/`LSLL`/`PSHH` ESD trips.
- **Flow Assurance:** Preventing blockages in pipelines/subsea umbilicals—**hydrates** (ice-like gas-water crystals → methanol/MEG injection skids), **wax/paraffin**, **asphaltenes**, **scale**, and **slugging** (liquid waves hitting separators/turbines!). *Proserv's subsea sampling directly informs flow assurance chemical dosing!*

---

## 3. Safety Systems: ESD, F&G, HAZOP & SIL (IEC 61508 / IEC 61511)

### 3.1 Layers of Protection (Why BPCS Is Separate from SIS/ESD!)
1. **BPCS (Basic Process Control System — PLC / DCS):** Normal control loops, operator HMI, process alarms.
2. **SIS / ESD (Safety Instrumented System — Emergency Shutdown):** Independent safety PLC (e.g., Triconex, HIMA, Siemens S7-1500F / F-CPU) or hardwired safety relays. **Rule:** Never combine safety shutdown logic inside the normal non-safety BPCS PLC as the sole protection! ESD sensors (`PSHH`, `LSHH`) and Shutdown Valves (**SDV** / **BDV** blowdown) run **fail-safe `24 VDC NC` de-energize-to-trip**.
3. **F&G (Fire & Gas System):** Optical flame detectors, catalytic/IR flammable gas (`LEL`), and toxic $\text{H}_2\text{S}$ detectors triggering alarms, deluge, HVAC dampers, and ESD escalation.

### 3.2 HAZOP & SIL (Safety Integrity Level)
- **HAZOP (Hazard and Operability Study):** Multidisciplinary workshop scanning every P&ID node using guidewords (`MORE FLOW`, `NO FLOW`, `HIGH PRESSURE`, `REVERSE FLOW`) to identify hazards and decide whether a **SIF (Safety Instrumented Function)** is required.
- **SIL 1, SIL 2, SIL 3, SIL 4 (IEC 61508 / 61511):** Quantifies the **Probability of Failure on Demand ($PFD_{\text{avg}}$)** and **Risk Reduction Factor ($RRF = 1 / PFD_{\text{avg}}$)** of a complete **Sensor + Logic Solver + Final Element** loop:

| SIL Level | $PFD_{\text{avg}}$ (Low Demand) | Risk Reduction Factor ($RRF$) | Typical Oil & Gas Example |
| :---: | :---: | :---: | :--- |
| **SIL 1** | $10^{-1}$ to $10^{-2}$ (`0.1–0.01`) | `10 – 100` | Basic tank overfill protection (`LSHH` → close inlet) |
| **SIL 2** | $10^{-2}$ to $10^{-3}$ | `100 – 1,000` | Separator `PSHH` ESD shutdown, fire/gas trip |
| **SIL 3** | $10^{-3}$ to $10^{-4}$ | `1,000 – 10,000` | **HIPPS** (High Integrity Pressure Protection System — e.g., Proserv subsea HIPPS!), boiler burner management |
| **SIL 4** | $10^{-4}$ to $10^{-5}$ | `10,000 – 100,000` | Nuclear/rail; generally avoided in oil & gas (redesign process instead!) |

*Interview Tip:* A SIL rating applies to the **entire loop** (Sensor + Logic Solver + Valve/Solenoid), NOT just buying a "SIL 3 PLC"! Often requires `1oo2` or `2oo3` (2-out-of-3) voting transmitters + redundant SDVs + periodic **Proof Testing**.

---

## 4. Hazardous Areas: ATEX / IECEx & Equipment Selection

Oil & gas facilities contain explosive gas/vapour atmospheres (**Fire Triangle:** Fuel + Oxygen + **Ignition Source** [spark or hot surface]). Automation engineers eliminate the ignition source!

### 4.1 Hazardous Zone Classification (Gas/Vapour — EN/IEC 60079-10)
- **Zone 0:** Explosive atmosphere present **continuously or for long periods** (`> 1000 hrs/yr`, e.g., inside a crude tank vapour space).
- **Zone 1:** Explosive atmosphere **likely to occur during normal operation** (`10–1000 hrs/yr`, e.g., around wellheads, separator drains, sample points, metering skids).
- **Zone 2:** Explosive atmosphere **not likely in normal operation**, and if it occurs, persists only briefly (`< 10 hrs/yr`, e.g., surrounding outdoor process areas).
- **Safe Area (Non-Hazardous):** Pressurized/purged control room or electrical equipment room (where Proserv metering control panels typically sit!).

### 4.2 Protection Concepts Every Controls Engineer Must Know

| Marking | Protection Concept | How It Prevents Ignition | Typical Use & Permitted Zones |
| :---: | :--- | :--- | :--- |
| **Ex i** (`ia` / `ib`) | **Intrinsic Safety** | Limits electrical **energy** ($V, I, L, C$) so neither a spark nor thermal heat can ignite gas—even under fault conditions! | Field transmitters (`4–20 mA`, RTD, switches, HART) via **IS Barriers** in Safe Area. **`Ex ia`** allowed in **Zone 0/1/2** (2 faults safe); **`Ex ib`** Zone 1/2. |
| **Ex d** | **Flameproof / Explosionproof** | Heavy machined housing **contains an internal explosion** and cools escaping gases through precision flamepaths so surrounding gas cannot ignite | Flowmeter electronics, Gas Chromatographs, MOV actuators, junction boxes in **Zone 1 / Zone 2**. *(Never open live without Hot Work Permit!)* |
| **Ex e** | **Increased Safety** | Prevents arcs, sparks, and hot spots on non-sparking parts (extra creepage/clearance, certified terminals) | Terminal junction boxes, motors in **Zone 1 / Zone 2**. |
| **Ex n / Ex ec** | **Non-Sparking** | Normal operation produces no arcs/hot surfaces | **Zone 2 only** (cheaper remote I/O or lights). |
| **Ex p** | **Pressurized / Purged** | Maintains positive clean air/inert gas overpressure inside enclosure to keep flammable gas out | Large analyzer shelters, non-Ex IPCs/panels located in Zone 1/2. |

### 4.3 Temperature Class (`T1–T6`) & Gas Group (`IIA, IIB, IIC`)
- **Gas Group:** `IIA` (Propane/Methane — easiest to ignite? No, *hardest* / highest MIE) → `IIB` (Ethylene) → **`IIC`** (Hydrogen / Acetylene — lowest ignition energy, most stringent!). Equipment marked `IIC` covers `IIA` and `IIB`.
- **Temperature Class:** Equipment max surface temperature must stay **below the gas Auto-Ignition Temperature (AIT)**: `T4 (≤ 135 °C)` covers most hydrocarbons; **`T6 (≤ 85 °C)`** is strictest.

### 4.4 How Intrinsic Safety Works in Practice (Zener vs. Galvanic Isolator + Entity Parameters!)
- **Zener Barrier (Passive):** Shunts excess voltage via Zener diodes + limits current via resistor to a **dedicated high-integrity IS Earth (`< 1 Ω`)**. Cheap, *but* drops significant voltage and requires strict earth maintenance.
- **Galvanic Isolator (Active — Modern Standard):** Uses internal optocouplers/transformers to separate safe-area power from field-area loop—**requires NO dedicated IS Earth**, blocks ground loops, and handles active/passive loop power cleanly!
- **IS Entity Calculation (Must Check for Zone 0/1 Loops!):**
  Every cable adds capacitance ($C_c$) and inductance ($L_c$). Safe loop requires:
  $$U_o \le U_i, \quad I_o \le I_i, \quad P_o \le P_i, \quad C_o \ge C_i + C_{\text{cable}}, \quad L_o \ge L_i + L_{\text{cable}}$$
  *(where $o$ = barrier output max, $i$ = field instrument input max—and always segregate **Blue IS cables/trunking** `≥ 50 mm` from non-IS wiring!)*
