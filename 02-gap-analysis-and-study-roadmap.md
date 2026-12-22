# Part 2 — Top 10 Technical Areas, Background Assessment, Gap Analysis & Study Roadmap

---

## 1. The 10 Most Important Technical Areas for This Position (Ranked)

| Rank | Technical Area | Priority | Why Critical for Proserv Cumbernauld |
| :---: | :--- | :---: | :--- |
| **1** | **Industrial Communication Protocols** (Modbus RTU/TCP, OPC UA/DA, PROFINET, EtherNet/IP, MQTT, RS-485/232, TCP/IP) | **P1** | Core of "interfaces between SCADA software and electronic hardware" and integrating third-party flow computers, GCs, and site DCS. |
| **2** | **Metering Systems & Oil/Gas Flow Measurement** (Fiscal/custody transfer, flow computers, proving, P/T compensation, uncertainty) | **P1** | Cumbernauld is Proserv's Global Measurement Centre of Excellence (200+ delivered systems, Valid8™). |
| **3** | **SCADA, HMI & Data Acquisition** (Ignition, WinCC, eXLerate, PlantSCADA, tags, alarms, historians, redundancy) | **P1** | Job explicitly targets SCADA/UI development, data acquisition, and supervisory integration. |
| **4** | **PLC Programming & Control Logic** (Siemens S7-1200/1500, TIA Portal, FB/FC/DB/OB, SCL, interlocks, PID, fail-safe design) | **P1** | Directly aligns with your background and Proserv's confirmed Siemens/Rockwell control panels. |
| **5** | **Industrial Hardware, Panels & Signal Conditioning** (I/O types, 4–20 mA, HART, IS barriers, isolators, PSU/UPS, schematics) | **P1** | Essential for the Hardware department rotation and building/testing SCADA-to-hardware panels. |
| **6** | **Structured Troubleshooting & Service Diagnostics** (Live-system triage, Wireshark, loop checks, bug reproduction, RCA) | **P2** | Directly supports the Service rotation (bugs, comms loss, 24/7 support, health checks). |
| **7** | **Industrial Networking & OT Cybersecurity** (Subnetting, VLANs, NAT, firewalls, IEC 62443, safe patching, backups) | **P2** | Explicitly required for "security software updates", remote access, and legacy system maintenance. |
| **8** | **Oil & Gas Process & Hazardous-Area Safety** (Upstream/midstream, separators, ESD/F&G, ATEX/IECEx, SIL/HAZOP) | **P2** | Bridges your water/wastewater background into hydrocarbon energy environments. |
| **9** | **Engineering Lifecycle & Documentation** (Control philosophy, FDS, I/O lists, Cause & Effect, FAT/SAT, MOC) | **P2** | Core of the Projects rotation and client handover quality. |
| **10** | **Commissioning, Site Safety & Offshore Readiness** (Loop checks, PTW, LOTO, live cutovers, BOSIET/MIST) | **P3** | Crucial for Graduate Development onshore/offshore assignments and impressing interviewers with maturity. |

---

## 2. Assessment of Your Background & Honest Gap Matrix

### Assumptions Made (Explicitly Identified)
1. You have ~1 year of post-graduation industrial experience in water/wastewater and water hammer protection, with non-technical project duties alongside technical tasks.
2. You can read basic P&IDs and electrical schematics and write basic TIA Portal Ladder Logic (contacts, coils, timers, counters, basic HMI screens), **but** you have not yet mastered multi-instance FBs, SCL, PID tuning, industrial networking diagnostics, or oil & gas instrumentation.
3. Your IIoT solution (Siemens PLC → HMI / Node-RED → MQTT → InfluxDB → Grafana) works as a prototype/monitoring system, so we must ensure you can explain *industrial* protocols (OPC UA, Modbus, PROFINET) and *OT security/reliability* limitations alongside it—never overclaiming it as a SIL-rated or fiscal solution.

### Four-Tier Competency Classification

| Tier | Competencies | Your Current Status & Action |
| :--- | :--- | :--- |
| **A. Must Already Know (Baseline Automation Engineer)** | Basic electrical safety, AC vs 24 VDC control power, NO/NC contacts, fail-safe stop circuits, 4–20 mA vs 0–10 V basics, basic PLC scan cycle, timers/counters, reading simple P&IDs & terminal diagrams. | **Verify & Solidify:** You likely know parts of this, but any shakiness on 4–20 mA loop math, sinking/sourcing, or scan cycle race conditions will be exposed quickly in an interview. |
| **B. Expected of a Graduate Controls Engineer** | FB vs FC vs DB vs OB in TIA Portal, structured state machines, PID basics, SCADA vs HMI vs PLC roles, Modbus RTU/TCP & RS-485 basics, TCP/IP & subnetting, FAT vs SAT, I/O list & FDS purpose, structured troubleshooting. | **Primary Focus (P1/P2):** Strengthen deeply through Modules 1–4, 7–10, and Exercises 1–5. |
| **C. Distinguishes an Exceptional Candidate** | Understanding *why* fiscal metering uses dedicated flow computers + Valid8™-style verification, dual-pulse fidelity, P/T/density compensation, ATEX/IS galvanic isolation, IEC 62443 OT patching without rebooting live plants, MDIS/OPC UA, and Proserv's brownfield live-cutover ethos. | **Competitive Edge (P1/P3):** Master through Modules 4, 5, 6, 8, and Proserv-specific synthesis. |
| **D. Learned During This Programme (Not Expected Prior to Day 1)** | Deep petroleum engineering, advanced AGA-8/ISO 5167 equation derivations, vendor-specific flow computer configuration mastery (Flow-X/S600+), subsea hydraulic/SEM circuit design, full HAZOP chairmanship. | **Conceptual Fluency Only:** Know the purpose, interfaces, and engineering vocabulary—never bluff deep expertise. |

### Your Top 7 Critical Knowledge Gaps to Close
1. **Protocol Internals & Hardware-to-SCADA Bridging:** Moving beyond "Node-RED reads a PLC" to exact Modbus register types, endianness, RS-485 physics, OPC UA client/server security, and PROFINET RT.
2. **Fiscal & Custody Transfer Metering:** Understanding flow computers, turbine/ultrasonic/Coriolis/DP orifice meters, proving, and uncertainty—vital for Cumbernauld.
3. **TIA Portal Architecture Discipline:** Moving from flat Ladder networks in OB1 to modular FBs, UDTs, SCL, state machines, and hardware fault OBs.
4. **Oil & Gas Process & Hazardous Areas:** Translating water pumps/surge vessels into separators, wellheads, ESD/C&E matrices, ATEX Zones, Intrinsic Safety (Ex i), and SIL 1–3.
5. **OT Networking & Safe Legacy Support:** Subnetting, VLANs, 1:1 NAT, firewalls, and patching legacy Windows SCADA without risking production.
6. **Live Troubleshooting Methodology:** Diagnosing comms, analog drift, and software bugs methodically with multimeters, loop calibrators, Wireshark, and read-only PLC watch tables.
7. **Commercial/Commissioning Rigor:** FAT vs SAT, PTW/LOTO, redlining, and live-cutover risk control.

---

## 3. ADJUSTED 4-DAY INTERVIEW SPRINT PLAN (Target: Thursday, 10 Dec 2026)

> **Time Remaining:** ~3.5 days (Sunday Night 6 Dec → Wednesday Night 9 Dec, Interview Thursday 10 Dec).
> **Strategy:** Replace the 21-day leisurely pace with a high-yield **3–4 hrs/day Combat Sprint**. We cover every required module *without skipping core engineering depth*, then spend Wednesday heavily on **STAR stories, Proserv-specific Q&A, and live Interactive Mock Interviews** because verbal delivery under pressure wins offers!

### Day-by-Day Countdown Schedule

| Window | Time | Modules / Activities | Mandatory Outcome ("Lock This In") | Status |
| :--- | :---: | :--- | :--- | :---: |
| **Sun Night (6 Dec)** | 1.5–2h | Consolidate **Proserv Research + Module 4 (Comms) + Module 5 (Metering) + Module 3 (SCADA)** | Recite Cumbernauld's role, Valid8™/AEGIS/TIACS, RS-485 120Ω, Modbus `CDAB` float, OPC UA vs DA, Flow Computer vs PLC split. | `[ ]` |
| **Mon (7 Dec)** | 3.5h | **Part 3: Module 1 (Fundamentals: 4–20 mA, Sensors, Valves, Earthing, P&IDs) + Module 2 (Siemens S7-1200/1500, FB/FC/DB/OB, State Machines, PID, Fail-Safe)** | Do `4–20 mA ↔ 0..27648` math cold; explain FB vs FC vs DB, OB1/OB30/OB82/OB86, scan cycle, fail-safe DI/DO, and write a pump/valve state machine. | `[ ]` |
| **Tue (8 Dec)** | 4.0h | **Part 4 & 5: Module 7 (Hardware/IS Barriers) + Module 6 (Oil & Gas/ATEX/SIL) + Module 8 (OT Networking/Cybersecurity) + Modules 9–11 (FDS/C&E/FAT/SAT, Troubleshooting, BOSIET/MIST)** | Explain Zone 1 Ex i loop, SIL 1–3, subnet/VLAN/1:1 NAT, safe legacy Windows patching, live read-only troubleshooting, FAT vs SAT, PTW/LOTO. | `[ ]` |
| **Wed (9 Dec)** | 4.0h | **Part 6 (Transferable Water/IIoT Story, STARs, Q-Bank, Proserv Answers) + Part 7 (Live Interactive Mock Interviews!)** | Drill 5 STAR answers; complete rapid-fire Q&A + 2 full scored mock rounds (Technical + Behavioural/Proserv). | `[ ]` |
| **Thu AM (10 Dec)** | 45m | **Pre-Interview Warmup Only (NO cramming new topics!)** | Review 1-page cheat sheet: Proserv facts, FRESH values, 5 STAR bullets, 4 smart questions to ask the panel. | `[ ]` |

---

### Original 21-Day Baseline Reference Plan (Archived for Post-Interview Deepening)

### Phase 1 — Priority 1 Core Technical Foundations (Days 1–10 | 30 Hours)

| Day | Module / Topic | Learning Objective ("Understand by End") | Practical Exercise & Interview Drill | Status |
| :---: | :--- | :--- | :--- | :---: |
| **1** | **Proserv Deep-Dive & Module 4A:** Serial (RS-232/485), TCP/IP, UDP, Modbus RTU | Explain Proserv Cumbernauld's role; wire RS-485 properly; decode Modbus RTU frames & function codes (`01–06, 15, 16`) | Map 10 analog/digital tags to 4xxxx/3xxxx/0xxxx/1xxxx addresses; answer 5 protocol Qs | `[ ]` |
| **2** | **Module 4B:** Modbus TCP, PROFINET, PROFIBUS, EtherNet/IP, OPC DA vs UA, MQTT | Compare deterministic fieldbus vs SCADA/IIoT protocols; explain OPC UA information models & security; handle endianness | **Exercise 2:** Integrate Modbus TCP Flow Computer with S7-1500 (`MB_CLIENT` + float swap) | `[ ]` |
| **3** | **Module 5A:** Metering Fundamentals & Flowmeter Technologies | Contrast process vs fiscal metering; explain Orifice DP, Coriolis, Ultrasonic, Turbine, Mag, Vortex principles & selection | Calculate DP flow scaling ($Q \propto \sqrt{\Delta P}$) & explain Coriolis mass vs volume | `[ ]` |
| **4** | **Module 5B:** Flow Computers, Proving, Compensation & Proserv Valid8™ | Explain P/T/Z compensation, flow computer architecture, meter proving, dual-pulse fidelity, and calculation verification | Sketch a 2-stream fiscal metering skid architecture (Instruments → FC/PLC → SCADA) | `[ ]` |
| **5** | **Module 3:** SCADA, HMI & Visualisation (Ignition, WinCC, eXLerate, TIACS) | Distinguish PLC/HMI/SCADA/DCS; design tag/alarm/historian/redundancy architectures; explain OPC UA/Modbus polling | **Exercise 3:** Design SCADA architecture & screen hierarchy for a metering skid | `[ ]` |
| **6** | **Module 1:** Automation Fundamentals, 4–20 mA, Sensors, Valves, Earthing | Master 4–20 mA loop math, 2/3/4-wire transmitters, Pt100 RTD vs TC, positioners, shielding/single-point earthing | Convert mA ↔ engineering units ↔ Siemens `0..27648` raw counts; diagnose ground loops | `[ ]` |
| **7** | **Module 2A:** Siemens S7-1200/1500 Architecture, Scan Cycle, FB/FC/DB/OB | Explain deterministic scan cycle, PII/PIQ, OB1/OB30/OB82/OB86, FB vs FC, UDTs, IEC timers/counters | **Exercise 1:** Design tank monitoring & control system in modular FB + DB structure | `[ ]` |
| **8** | **Module 2B:** State Machines, Interlocks, PID, Fail-Safe & Diagnostics | Write clean SCL/LAD state machines, pump alternation, anti-chatter, PID (`PID_Compact`), fail-safe logic | **Exercise 5:** Pump/valve control sequence with permissives, interlocks & alarm latching | `[ ]` |
| **9** | **Module 7:** Industrial Hardware, Panels, IS Barriers, Gateways, UPS | Select PSUs, relays, isolators, switches, gateways, IPCs, RTUs; read multi-page panel wiring schematics | Design BOM & power/signal marshalling block diagram for a metering control panel | `[ ]` |
| **10** | **Phase 1 Consolidation & Review** | Recall all P1 concepts without notes; close weak spots from Days 1–9 | Timed written drill: 12 P1 technical questions + architecture sketch | `[ ]` |

### Phase 2 — Priority 2 Supporting Engineering & Operations (Days 11–16 | 18 Hours)

| Day | Module / Topic | Learning Objective ("Understand by End") | Practical Exercise & Interview Drill | Status |
| :---: | :--- | :--- | :--- | :---: |
| **11** | **Module 6:** Oil & Gas Process, Subsea/Topside, ATEX/IECEx, SIL, HAZOP | Trace fluids from wellhead/subsea to separator/export; select Ex d/Ex e/Ex i gear; explain SIL 1–3 & ESD/F&G | Map water-plant safety concepts to oil & gas C&E matrix & ATEX Zone 1 loop | `[ ]` |
| **12** | **Module 8:** Industrial Networking & OT Cybersecurity (IEC 62443) | Subnetting (`/24`, `/26`), VLANs, 1:1 NAT, Purdue Model, VPN/jump hosts, safe legacy Windows patching & backups | **Exercise 7:** Upgrade/secure a legacy Windows SCADA metering node without downtime | `[ ]` |
| **13** | **Module 9:** Engineering Lifecycle (FDS, Control Philosophy, C&E, FAT/SAT) | Author/read FDS, I/O lists, Cause & Effect matrices, and FAT test scripts; explain MOC | Write an FDS excerpt & C&E table for a 2-pump chemical/sampling skid | `[ ]` |
| **14** | **Module 10:** Service, Support & Live Troubleshooting Methodology | Execute safe, layered fault isolation across PLC, SCADA, flow computers, analogs, and legacy OS crashes | **Exercise 4:** Troubleshoot a multi-symptom PLC-to-SCADA & flow computer comms failure | `[ ]` |
| **15** | **Module 11 & Part 4:** Commissioning, Offshore (BOSIET/MIST) & Transferable Story | Walk through loop checks, PTW/LOTO, FAT vs SAT; connect water + IIoT experience authentically to Proserv | **Exercise 6** + Draft 5 STAR stories grounded strictly in your real experience | `[ ]` |
| **16** | **Phase 2 Consolidation & Full Question Bank Drill** | Answer basic, intermediate & advanced Qs concisely in 60–90 seconds | Timed verbal rehearsal of 15 Part 5 & Part 6 questions | `[ ]` |

### Phase 3 — Priority 3 Competitive Edge & Mock Interviews (Days 17–21 | 15 Hours)

| Day | Focus | Activity | Status |
| :---: | :--- | :--- | :---: |
| **17** | **Proserv Specialization & Advanced Edge** | Study MDIS, Proserv ACT/Artemis co-exist, Valid8™, ECG™/Synaptec DES, live duplicate-rack cutovers | `[ ]` |
| **18** | **Mock Interviews 1 & 2** | General HR / Graduate Motivation + PLC & Automation Technical Mock (scored /10) | `[ ]` |
| **19** | **Mock Interviews 3 & 4** | SCADA & Communications Mock + Metering & Oil & Gas Mock (scored /10) | `[ ]` |
| **20** | **Mock Interview 5 + Gap Remediation** | Troubleshooting & Practical Engineering Mock; revisit lowest-scoring topics | `[ ]` |
| **21** | **Final Comprehensive Panel Simulation** | Full 45–60 min mixed technical + behavioural + Proserv interview simulation & final readiness sign-off | `[ ]` |
