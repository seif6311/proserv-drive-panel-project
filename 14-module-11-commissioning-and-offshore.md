# Module 11 — Installation, Commissioning & Offshore Work (Priority 3)

> **Why Module 11 Matters:** The Graduate Development section highlights *"installation and commissioning, onshore and offshore customer-site work, and BOSIET & MIST certifications"*. Demonstrating safety-first field maturity sets you apart immediately from purely academic applicants.

---

## 1. FAT vs. SAT vs. Commissioning Sequence

| Stage | Where | What Is Verified | What CANNOT Be Fully Proven Until SAT |
| :--- | :--- | :--- | :--- |
| **Pre-FAT** | Cumbernauld Workshop | Internal panel wiring, software compile, simulated logic & HMI bugs | — |
| **FAT (Factory Acceptance Test)** | Cumbernauld (Client witnesses) | 100% physical panel I/O via simulators, C&E trips, SCADA screens/alarms, redundancy failover, Valid8™ math, DCS ICD simulation | Real field cable lengths/EMI, actual process fluids ($P, T, \rho$), live valve stroke mechanics, platform DCS live network/firewalls |
| **Pre-Commissioning ("Cold")** | Site / Offshore | Mechanical installation, cable glanding (ATEX Ex d/e inspections!), continuity, **meggering (electronics disconnected!)**, cold loop checks | Live power & energized valve stroking |
| **Commissioning & SAT ("Hot")** | Site / Offshore | Energize panel, **5-point loop checks** from *actual field instrument* to SCADA, stroke MOVs/SDVs (`ZSO/ZSC`), live hydrocarbon proving, **Site Acceptance Test (SAT)** sign-off | — |

### How a 5-Point Loop Check Works in Practice
1. Obtain Permit-to-Work (PTW). Verify field tag matches schematic & I/O list.
2. Disconnect/isolate loop safely; simulate or apply `0%, 25%, 50%, 75%, 100%` (`4, 8, 12, 16, 20 mA`) at the **field transmitter terminals** using a Fluke 789 calibrator (or apply physical pressure with a hand pump!).
3. Radio the control-room engineer to confirm **exact engineering value, alarm trip points (`HI/HI-HI/LO/LO-LO`), and wire-break fault (`< 3.6 mA`)** appear accurately on both PLC and SCADA.
4. Initial and date the **Loop Check Sheet**; mark any field wiring differences in **Red Ink ("Redlines")** immediately!

---

## 2. Site Safety Governance: PTW, LOTO, Risk Assessments & Toolbox Talks

- **Permit-to-Work (PTW):** Formal written authorization defining exact equipment, isolation boundaries, gas testing, and time window before touching live industrial or Zone 1/2 systems. *(Cold Work vs. Hot Work — opening a live `Ex d` enclosure or using non-Ex test gear like a laptop in Zone 1/2 requires a **Hot Work Permit + continuous gas monitoring**!)*
- **LOTO (Lockout / Tagout):** Physically isolating electrical breakers, hydraulic/pneumatic supplies, and process valves using personal padlocks + tags, followed by **"Try / Test for Dead"** before touching conductors.
- **Risk Assessment & Toolbox Talk (TBT):** Pre-task team briefing reviewing specific hazards (stored pressure, $\text{H}_2\text{S}$, dropped objects, electrical shock, weather/deck motion) and exact emergency stop roles before starting each shift.

---

## 3. Offshore Certifications & Realistic Graduate Offshore Scope

### BOSIET & MIST (Explicitly Named in Proserv Job Spec!)
- **BOSIET (Basic Offshore Safety Induction and Emergency Training — OPITO):** Mandatory offshore survival qualification covering:
  - **HUET (Helicopter Underwater Escape Training)** + **CA-EBS** (Compressed Air Emergency Breathing System)
  - Sea survival & life-raft drills
  - Basic offshore firefighting & self-rescue
  - Offshore first aid / abandonment procedures
  *(Paired with an **OGUK / OEUK Offshore Medical** fitness certificate!)*
- **MIST (Minimum Industry Safety Training — OPITO):** Standardized UK North Sea safety awareness covering:
  - Offshore hazard identification, Risk Assessment, **PTW & Isolation (LOTO)**
  - Dropped objects, manual handling, working at height, confined spaces
  - Hazardous substances ($\text{H}_2\text{S}$, hydrocarbons, nitrogen asphyxiation) & safety culture.

### What a Graduate Automation Engineer Actually Does Offshore
You are **never** sent offshore alone to improvise on critical ESD systems on Day 1! Initially alongside a senior Proserv commissioning/service engineer, you will:
- Sit in the **Control Room / Metering Rack Room** monitoring SCADA/PLC/Flow Computer screens while field instrument techs simulate loops or stroke valves over VHF radio.
- Execute hardware/software SAT punch-list checks, backup PLC/SCADA configs before changes, verify Valid8™ check-calculation reports, and capture redline markups.
- Assist with health checks, filter/terminal inspections in safe-area panels, and clear daily customer handover logs.
- *Golden Offshore Rule:* Ask twice before flipping any breaker or downloading any PLC change—an accidental production trip offshore costs hundreds of thousands of pounds per hour and risks helicopter/POB (Persons on Board) disruption!
