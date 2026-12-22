# Module 9 — Control System Design & Engineering Lifecycle (Priority 2)

> **Why Module 9 Matters:** Proserv's **Projects** rotation takes customer requirements from concept through design, panel build, FAT, SAT, and handover. Knowing how **FDS, Control Philosophy, I/O Lists, Cause & Effect (C&E) Matrices, FAT, SAT, and MOC** fit together proves you can work inside disciplined oil & gas engineering teams from Day 1.

---

## 1. End-to-End Automation Project Lifecycle (V-Model)

```
 [1. Client URS / FEED / P&IDs] ──────────────────────────► [8. Site Acceptance Test (SAT) & Handover]
        │                                                                    ▲
        ▼                                                                    │
 [2. Control Philosophy + FDS + C&E Matrix] ──────────► [7. Factory Acceptance Test (FAT) & iFAT]
        │                                                        ▲
        ▼                                                        │
 [3. I/O List + Instrument List + Architecture] ──► [6. Internal Pre-FAT / Loop Simulation]
        │                                              ▲
        ▼                                              │
 [4. Panel Schematics & BOM] ──► [5. Build + PLC/Flow Comp/SCADA Software]
```

---

## 2. Core Engineering Documents (Purpose & Contents)

| Document | Purpose | Typical Contents |
| :--- | :--- | :--- |
| **URS / Basis of Design** | Client's commercial/process requirements | Fluid specs, design $P/T$, uncertainty targets (`±0.25%`), ATEX zones, preferred PLC/SCADA vendors |
| **P&ID** | Master process & instrumentation map | Piping, vessels, valves (`MOV/SDV`), transmitters (`PIT/FIT`), fail actions (`FC/FO`), safety boundaries |
| **Control Philosophy / Narrative** | Plain-English description of *how the plant operates* | Normal startup/shutdown, stream switching rules, Duty/Standby alternation, prover sequence, failure modes |
| **FDS (Functional Design Specification)** | Detailed engineering translation of Control Philosophy into **testable software specs** | Exact state machine steps, alarm setpoints & delays, HMI screen layouts, Modbus/OPC UA register maps, PID loops, report formats |
| **Cause & Effect (C&E) Matrix** | Tabular grid mapping **Causes (Inputs/Trips)** on rows to **Effects (Outputs/Actions)** on columns | E.g., `PAHH-101` (Row) → Close `SDV-101` + Trip `P-101A/B` + Alarm HMI (`X` at intersections); distinguishes Process Trips vs ESD |
| **I/O List & Instrument List** | Master database of every physical & soft signal | Tag ID, P&ID Ref, Signal Type (`4–20 mA+HART`, `24V DI NC`), Range (`0–100 barg`), Fail State, IS Barrier Ref, PLC Rack/Slot/Channel |
| **ICD (Interface Control Document)** | Contract between two subsystems (e.g., Proserv Metering Panel ↔ Client DCS) | IP addresses, subnet, protocol (Modbus TCP / OPC UA / MDIS), exact register/node table, scaling, byte order, heartbeat rules |
| **FAT / SAT Procedures** | Step-by-step witness test scripts with Pass/Fail sign-off boxes & Punch-List | Hardware cold/hot checks, 100% I/O simulation, C&E matrix verification, alarms, comms failover, reports |
| **Redlines & As-Built Dossier + MOC** | Post-commissioning reality captured accurately | Redlined schematics/P&IDs updated to **As-Built**; any post-FAT change governed by **Management of Change (MOC)** |

---

## 3. Complete Walkthrough Example: 2-Stream Liquid Metering Skid Project

1. **Kickoff & URS Review:** Client specifies a `2-Stream Turbine Export Skid + Bidirectional Pipe Prover` for North Sea crude, requiring `±0.25%` fiscal uncertainty, Siemens S7-1500 PLC, Emerson S600+ Flow Computers, Ignition SCADA + Proserv **Valid8™**, and Modbus TCP link to Platform DCS.
2. **Design Freeze (Documents):** Projects team produces **Architecture Drawing**, **I/O List** (`80 DI, 40 DO, 24 AI, 8 Dual-Pulse`), **C&E Matrix** (e.g., Prover High-DP trips prover run, Station ESD isolates inlet/outlet), **Control Philosophy / FDS**, and **DCS ICD**. Client reviews & approves (`Rev A` → `Rev B Approved for Design`).
3. **Hardware & Panel Build (Cumbernauld Hardware Team):** Electrical schematics issued; panel built with `N+1` `24 VDC` PSUs, selective electronic fuses, MTL galvanic IS barriers, `S7-1500`, `2× S600+`, SCALANCE managed switches, and disconnect knife terminals.
4. **Software Development:**
   - PLC coded using standard `FB_MOV`, `FB_AnalogHART`, `FB_ProverSeq` (`CASE` state machine), `MB_CLIENT` polling S600+, and `OB82/OB86`.
   - S600+ configured with turbine $K$-factors, API MPMS Ch. 11.1 tables, and dual-pulse ISO 6551 Level A alarms.
   - Ignition SCADA + Valid8™ configured with ISA-101 screens, ISA-18.2 alarms, and live calculation verification.
5. **Pre-FAT & Witnessed FAT (Cumbernauld Bay):** Inject `4–20 mA` & dual-pulse signals into every terminal, toggle every `DI`, verify every C&E trip, pull network cables to prove failover/watchdogs, and verify Valid8™ Pass/Fail. Resolve **Category A** (safety/blocking) punch-list items before shipping!
6. **SAT, Commissioning & Handover:** Install on site/platform, execute live loop checks to field transmitters, perform live hydrocarbon proving, sign off **SAT**, issue **As-Built** drawings/backups, and transition into **Proserv Service & 24/7 Support**.
