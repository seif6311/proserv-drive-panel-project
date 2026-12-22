# Part 1 — Proserv Company Intelligence & Job Description Deep-Dive

> **Epistemic Standard:** Throughout this document, **Confirmed Proserv Facts** (verified from official Proserv publications, product pages, case studies, and job postings) are explicitly separated from **Reasonable Industry-Based Assumptions** (derived from standard UK North Sea / global energy automation engineering practice). Never present an assumption in an interview as a confirmed internal Proserv fact.

---

## 1. Proserv Company Research & Engineering Profile

### 1.1 Corporate Overview (Confirmed)
- **Identity:** Proserv is a global controls technology specialist serving the energy industry (traditional oil & gas and offshore renewables), headquartered at **Proserv House, Prospect Road, Westhill, Aberdeen, AB32 6FJ, UK**.
- **Leadership & Scale:** CEO **Davis Larssen**; approximately **800–810 employees** globally across regional hubs:
  - **UK:** Aberdeen (Westhill & Skene), **Cumbernauld**, Great Yarmouth
  - **Europe:** Norway (Stavanger, Trondheim)
  - **Americas:** Houston (Texas, USA), Brazil (Rio de Janeiro)
  - **Middle East:** UAE (Dubai, Abu Dhabi), Saudi Arabia (Dammam), Qatar (Doha)
  - **Asia-Pacific:** India (Chennai)
- **Core Culture & Values:** Proserv highlights its **FRESH** corporate values (delivery-focused, collaborative, quality-driven, QHSE/ESG focus).

### 1.2 What Engineering Problems Proserv Solves
Proserv sits in a distinctive niche compared to pure-play Tier-1 OEMs (like Emerson, ABB, or Baker Hughes). Rather than forcing operators into proprietary "rip-and-replace" upgrades, Proserv acts as an **OEM-agnostic controls, measurement, and lifecycle extension specialist**:

1. **Protecting Hydrocarbon Revenue ("The Cash Register"):** Fiscal and custody transfer metering systems quantify exact mass, volume, energy, and composition of oil and gas transferred between producers, pipeline operators, terminals, and governments. Even a 0.25% systematic error at high flow rates represents millions of pounds per year in misallocated revenue or regulatory non-compliance.
2. **Preventing Premature Asset Abandonment (Obsolescence & Brownfield Extension):** Offshore platforms and subsea fields operate for 20–40+ years, while PLCs, flow computers, SCADA OSs, and Subsea Electronics Modules (SEMs) go obsolete in 10–15 years. Proserv designs **drop-in / co-exist retrofits** and executes **live cutovers** (using temporary duplicate racking and strict Installation & Commissioning Procedures) without shutting down production.
3. **Bridging Operational Technology (OT) Hardware to Digital Intelligence:** Proserv connects low-level field instruments, flow computers, PLCs, and subsea hubs to modern SCADA/analytics platforms (e.g., **TIACS**, **AEGIS**, **Valid8™**, **ECG™**, and **Intelligent Plant** integrations).

### 1.3 Proserv Cumbernauld Facility (10–11 Mollins Court) — Confirmed Profile
- **Global Measurement Centre of Excellence:** Over 30 years of heritage and **200+ delivered metering control systems**.
- **Core Capabilities at Cumbernauld:**
  - Independent design, engineering, panel build, software integration, Factory Acceptance Testing (FAT), installation, commissioning, and 24/7 lifecycle support for **fiscal and custody transfer metering control systems** (offshore platforms, onshore fields, FPSOs, FSUs, gas storage, terminals, tanker loading).
  - Advanced automation control systems involving data acquisition, calculation verification, operator HMI/SCADA UI development, and third-party vendor integration.
  - **Offshore Wind / Energy Transition Hub:** Cumbernauld is the manufacturing and contact hub for **Synaptec's DES (Distributed Electrical Sensing) interrogator** hardware supporting **ECG™ (Electro Cable Guard)** — holistic electrical, thermal, and acoustic condition monitoring for subsea export and inter-array power cables using existing subsea optical fibres.

### 1.4 Confirmed Proserv Technology Stack & Product Portfolio

| Domain | Confirmed Proserv Products / Capabilities | Confirmed Third-Party Platforms Integrated |
| :--- | :--- | :--- |
| **Metering & Verification** | **Valid8™** (online automated flow-computer calculation verification engine); **Dynamic Uncertainty** (real-time pipeline uncertainty tracking); metering control skids; 24/7 help desk & obsolescence upgrades | **Flow Computers:** ABB Flow-X, Emerson S600/S600+, Emerson FB-series (FloBoss), Krohne Summit 8800, OMNI (3000/6000/7000), Solartron ISA SFC 3000 |
| **SCADA / HMI / Digital** | **TIACS** (proprietary HMI/MCS gateway software supporting Modbus, OPC DA/HDA/UA); **AEGIS** (Asset Enhancement Global Intelligence — live condition monitoring & maintenance tracking); **ECG™** (cable monitoring); **Intelligent Plant** partnership | **SCADA/HMI:** Inductive Automation **Ignition**, ABB / Spirit IT **eXLerate**, **AVEVA PlantSCADA (Citect) / Wonderware**, Rockwell **FactoryTalk View**, Siemens (**WinCC / TIA Portal**) |
| **PLCs & Safety** | Custom **Wellhead Control Panels (WHCP)** (pneumatic, hydraulic, relay, or PLC-based); SIL3 subsea HIPPS interfaces; MDIS-compliant Master Control Stations (MCS) | **PLCs:** **Siemens** (S7-1200, S7-1500, S7-1500R), **Rockwell Automation** (ControlLogix, CompactLogix) |
| **Subsea Controls** | **Artemis 2G (A2G)** Subsea Electronics Module (SEM); **Augmented Controls Technology (ACT)** ("co-exist" retrofits alongside legacy Aker / GEC Avionics systems); **Open Communications Hub (OCH)** / OCC / OCX (powerline comms); Wellcon SCM; metal-to-metal shear seal valves | Legacy OEM subsea systems (Aker, GEC Avionics) and operator topside DCS via open **MDIS**, **Modbus TCP**, and **OPC UA** |
| **Sampling Systems** | **Subsea Sampling Cylinders (SSC)** (PED & DOT qualified for shipping, eliminating $\text{H}_2\text{S}$/$\text{CO}_2$ surface transfer risk); ROV/diver subsea sampling to 2,500 m (for MPFM calibration & chemistry); closed-loop sampling benches & mini-separators | Integrated into packaged metering and production sampling skids |

### 1.5 Reasonable Industry-Based Assumptions About Cumbernauld Day-to-Day Work
- *Assumption (High Confidence):* Metering control panels built in Cumbernauld typically house redundant or dual-bus industrial servers/PCs running SCADA (e.g., Ignition, eXLerate, WinCC, or PlantSCADA), paired with Siemens S7-1500 / ControlLogix PLCs (handling valve sequencing, prover loops, sampler pacing, pump/stream switching, and hardwired ESD/interlocks) and rack-mounted flow computers (ABB Flow-X, Emerson S600+, OMNI) networked over redundant managed Ethernet switches (Modbus TCP / OPC UA) plus serial RS-485 Modbus RTU links to gas chromatographs (GCs), densitometers, and smart meters.
- *Assumption (High Confidence):* Because Proserv supports legacy brownfield sites, graduate engineers in the Service and Projects departments routinely encounter older Windows-based HMI/SCADA nodes, serial-to-Ethernet gateways (e.g., Moxa), firewall/NAT segmentation, and strict Change Management / MOC (Management of Change) procedures before patching or modifying live software.
- *Assumption (Medium-High Confidence):* Work on Synaptec DES interrogators at Cumbernauld involves electro-mechanical panel assembly, optical/electrical interfacing, network/SCADA data ingestion (likely OPC UA, Modbus TCP, or MQTT/API), and FAT verification.

---

## 2. Granular Breakdown of the Job Description

The graduate programme lasts **18–24 months**, rotating through **Project, Hardware, and Service** departments with onshore/offshore commissioning and international collaboration. Below is the complete 7-point engineering analysis for every responsibility.

---

### A. PROJECTS

#### A1. Designing and implementing automation and control systems
1. **Real Engineering Practice:** Translating a client's Functional Design Specification (FDS), P&IDs, and Control Philosophy into panel architecture, I/O allocation, PLC logic (interlocks, sequences, PID loops, diagnostics), SCADA/HMI graphics, and FAT/SAT test protocols.
2. **Required Technical Knowledge:** IEC 61131-3 programming (LAD, FBD, SCL/ST), state machines, fail-safe design (energize-to-trip vs de-energize-to-trip), alarm management (ISA-18.2 / EEMUA 191), and P&ID/ISA-5.1 symbology.
3. **Software, Hardware & Protocols:** Siemens TIA Portal (S7-1200/S7-1500/S7-1500R), Rockwell Studio 5000 (ControlLogix/CompactLogix), Ignition / eXLerate / WinCC / AVEVA PlantSCADA; PROFINET, EtherNet/IP, Modbus TCP/RTU, OPC UA.
4. **Actual Graduate Tasks:** Updating I/O lists from redlined P&IDs; writing standard motor/valve control Function Blocks (FBs) and alarm logic; building HMI faceplates; executing internal pre-FAT simulation using PLCSIM or hardware test rigs.
5. **Likely Interview Questions:**
   - *"Walk me through how you go from a P&ID and Control Philosophy to a tested PLC program."*
   - *"Explain the difference between an FB and an FC in TIA Portal and when you use a multi-instance DB."*
6. **Practical Scenarios to Solve:** Design a duty/standby stream or pump changeover sequence with fault escalation, dry-run/low-pressure interlocks, and bumpless manual-to-auto transfer.
7. **Your Transferable Experience:** Your Siemens PLC, TIA Portal ladder logic, HMI configuration, and P&ID reading from water/wastewater and surge vessel control map directly here—provided you deepen your understanding of structured blocks (FB/FC/DB), SCL, and industrial safety/interlock discipline.

#### A2. New and existing metering solutions
1. **Real Engineering Practice:** Engineering either greenfield metering control cabinets (for a new FPSO, platform, or terminal) or brownfield upgrades replacing obsolete flow computers (e.g., old OMNI/Spectra-Tek) and legacy SCADA HMIs without interrupting oil/gas export.
2. **Required Technical Knowledge:** Difference between process flow measurement and fiscal/custody transfer metering; pulse/frequency signals vs 4–20 mA vs digital (HART/Modbus); pressure/temperature/density compensation; meter proving; stream selection; calculation verification (AGA/ISO 5167/API MPMS).
3. **Software, Hardware & Protocols:** Flow computers (ABB Flow-X, Emerson S600+/FB, Krohne Summit 8800, OMNI), Proserv Valid8™, Modbus RTU/TCP, OPC DA/UA, dual-pulse fidelity checking (ISO 6551 Level A/B).
4. **Actual Graduate Tasks:** Mapping flow computer Modbus registers into SCADA tags; configuring trend/totalizer reports; verifying Valid8™ check-calculation inputs against flow computer outputs; assisting senior engineers with duplicate-rack test harnesses for live cutovers.
5. **Likely Interview Questions:**
   - *"Why do custody transfer systems use dedicated flow computers instead of doing all calculations in a standard PLC?"*
   - *"What is meter proving, and why is pressure/temperature compensation essential in hydrocarbon metering?"*
6. **Practical Scenarios to Solve:** Map 32-bit IEEE 754 floating-point totalizer registers from a Modbus TCP flow computer into an S7-1500 PLC and fix a word-swap (endianness) bug causing absurdly wrong readings.
7. **Your Transferable Experience:** Water treatment uses flowmeters (typically electromagnetic/ultrasonic) and totalizers for process control and dosing; you already understand 4–20 mA scaling and totalization. The key step-up is learning fiscal accuracy, gas/liquid compressibility, flow computers, and dual-pulse security.

#### A3. Monitoring and controlling industrial processes / Energy-sector applications
1. **Real Engineering Practice:** Acquiring real-time telemetry (pressures, temperatures, differential pressures, valve positions, gas composition, cable electrical/thermal data) to supervise equipment, automate sampling/proving/stream switching, and detect anomalies early.
2. **Required Technical Knowledge:** Closed-loop PID control, split-range/cascade basics, signal conditioning, hazardous area constraints (ATEX/IECEx Zone 0/1/2), and offshore/subsea environmental realities.
3. **Software, Hardware & Protocols:** SCADA historians, SQL/InfluxDB-style time-series logging, OPC UA, MQTT, 4–20 mA + HART, RTDs (Pt100), intrinsically safe (IS) galvanic isolators/Zener barriers.
4. **Actual Graduate Tasks:** Configuring historical trending, deadbands, and alarm priorities; testing 4–20 mA loop scaling and fault-band detection (<3.6 mA / >21 mA); building diagnostic screens for remote skids or Synaptec DES/ECG™ units.
5. **Likely Interview Questions:**
   - *"Why is 4–20 mA used instead of 0–20 mA or 0–10 V in industrial process plants?"*
   - *"How do you safely bring a 4–20 mA transmitter signal from a Zone 1 hazardous area into a safe-area PLC panel?"*
6. **Practical Scenarios to Solve:** Troubleshoot a pressure transmitter reading `-25%` on the HMI (live-zero open-circuit fault at 0 mA) and design appropriate PLC under-range/over-range fault latching.
7. **Your Transferable Experience:** Your water hammer surge-vessel monitoring (fast pressure transients, level/pressure interlocks) and your IIoT project (PLC → Node-RED → MQTT → InfluxDB → Grafana) demonstrate both real-time process monitoring and modern time-series visualization.

---

### B. HARDWARE

#### B1. Interfaces between SCADA software and electronic hardware
1. **Real Engineering Practice:** Creating the physical and logical bridge between field/panel electronic hardware (flow computers, PLCs, RTUs, gas chromatographs, DES interrogators, smart instruments, protocol converters) and supervisory SCADA software.
2. **Required Technical Knowledge:** Electrical signaling (RS-232 vs RS-485 2-wire/4-wire, termination resistors, bias resistors, Ethernet PHY), protocol framing, driver/OPC server configuration, polling rates, watchdogs/heartbeats, and hardware-in-the-loop testing.
3. **Software, Hardware & Protocols:** Kepware (KEPServerEX) / Matrikon OPC / Ignition OPC UA module, Moxa NPort serial-to-Ethernet gateways, industrial managed switches (Hirschmann, Cisco IE, Siemens SCALANCE), serial analyzers, Modbus Poll/Slave, Wireshark.
4. **Actual Graduate Tasks:** Wiring RS-485 serial trunks and Ethernet patch panels in test bays; configuring serial baud/parity/stop-bits and gateway port mappings; building SCADA device drivers and verifying comms loss alarms (watchdog timers).
5. **Likely Interview Questions:**
   - *"Walk me through everything required to get a single process value from a field transmitter, through a flow computer or PLC, into a SCADA screen."*
   - *"What is the difference between RS-232 and RS-485, and why does RS-485 require termination resistors?"*
6. **Practical Scenarios to Solve:** An RS-485 Modbus RTU link between an S7-1500 CM PtP module and a third-party analyzer drops packets intermittently. Diagnose termination, polarity swap (A/B vs D+/D-), baud mismatch, ground potential difference, and polling timeout.
7. **Your Transferable Experience:** Connecting a Siemens PLC to an HMI and bridging PLC data via Node-RED/MQTT proves you understand the full hardware-to-software telemetry chain; now anchor that in industrial serial/Modbus/OPC UA diagnostics.

#### B2. Communication and integration between different systems / Customer-specific engineering solutions
1. **Real Engineering Practice:** Making heterogeneous, multi-vendor equipment speak reliably to a client's site DCS (e.g., Honeywell Experion, Emerson DeltaV, Yokogawa CENTUM, ABB 800xA) or corporate historian, often preserving legacy Modbus register tables or implementing MDIS/OPC UA interfaces.
2. **Required Technical Knowledge:** IP subnetting, VLANs, routing, NAT/firewalls (1:1 NAT when two skids share identical IP subnets), protocol gateways (PROFINET ↔ Modbus TCP, Modbus RTU ↔ TCP, OPC DA ↔ OPC UA), endianness/byte-swapping, data-type packing.
3. **Software, Hardware & Protocols:** Proserv TIACS, Red Lion Data Station / HMS Anybus / Moxa MGate protocol converters, industrial firewalls, Wireshark, Modbus/OPC UA diagnostic clients.
4. **Actual Graduate Tasks:** Producing Interface Control Documents (ICDs) / Modbus register schedules; testing cross-vendor tag exchange in the workshop; adapting panel layouts, PSU sizing, UPS autonomy, and terminal marshalling to customer specs.
5. **Likely Interview Questions:**
   - *"A client's DCS only speaks Modbus TCP on a fixed subnet `10.50.x.x`, while our skid PLC is hardcoded on `192.168.1.x`. How do you integrate them cleanly?"*
   - *"What challenges arise when integrating an older OPC DA system with a modern OPC UA client?"*
6. **Practical Scenarios to Solve:** Design the hardware, IP addressing, and register/tag architecture to integrate two Modbus RTU instruments, an ABB Flow-X flow computer, and a Siemens S7-1500 PLC into an Ignition SCADA workstation and a site DCS.
7. **Your Transferable Experience:** Integrating Siemens PLC + Node-RED + MQTT + InfluxDB + Grafana is a genuine multi-system integration project. Frame it cleanly in engineering terms (protocol bridging, payload serialization, decoupling acquisition from storage/UI).

---

### C. SERVICE AND SUPPORT

#### C1. Security software updates & Maintaining system performance
1. **Real Engineering Practice:** Applying OS security patches, antivirus/whitelisting updates, firmware upgrades, and SCADA/PLC project backups on operational customer systems—often air-gapped or legacy Windows machines—without breaking deterministic control or communications.
2. **Required Technical Knowledge:** OT vs IT cybersecurity (Availability & Safety first, vs Confidentiality first); IEC 62443 zones & conduits; backup/image verification (Acronis/Clonezilla, TIA Portal/flow computer config backups); test-bench validation before site deployment; rollback planning.
3. **Software, Hardware & Protocols:** Windows Server/LTSC, WSUS offline patching, application whitelisting, industrial firewalls/VPNs, TIA Portal archive/compare tools, Virtual Machines (VMware/Hyper-V) for staging legacy updates.
4. **Actual Graduate Tasks:** Taking verified full disk images and PLC/flow computer backups prior to maintenance; testing patches on a replicated VM or FAT rig; auditing system disk usage, historian growth, CPU load, and redundant link failover during periodic health checks.
5. **Likely Interview Questions:**
   - *"Why can't you just enable Windows Auto-Update on an offshore SCADA server?"*
   - *"Before applying a software update or firmware patch to a live metering system, what steps do you take?"*
6. **Practical Scenarios to Solve:** A Windows-based metering HMI shows high CPU usage and sluggish trending; after an unauthorized USB or patch attempt, OPC communications stall. Outline safe triage, rollback, and hardening.
7. **Your Transferable Experience:** Managing software configurations across PLC/HMI/IoT stacks gives you awareness of version dependencies; build disciplined OT backup, staging, and IEC 62443 knowledge.

#### C2. Advising customers on system operation & Troubleshooting bugs and technical problems
1. **Real Engineering Practice:** Serving on front-line or second-line support (Proserv operates 24/7 metering help desks as well as site visits) to guide control-room operators, diagnose intermittent comms/instrumentation/calculation faults, and distinguish process issues from software bugs.
2. **Required Technical Knowledge:** Structured root-cause isolation (OSI physical → data link → network → application; or field sensor → barrier → marshalling → I/O card → PLC logic → SCADA tag); safe live troubleshooting (read-only diagnostics before any write/restart).
3. **Software, Hardware & Protocols:** Multimeters, 4–20 mA loop calibrators (e.g., Fluke 787/789), TIA Portal online diagnostics/watch tables/trace, Wireshark, Modbus diagnostic tools, Windows Event Viewer, SCADA driver logs.
4. **Actual Graduate Tasks:** Reproducing customer UI/reporting bugs in Cumbernauld; writing clear Root Cause Analysis (RCA) notes and operator workarounds; talking an offshore technician through checking switch link LEDs or flow computer alarm logs over the phone.
5. **Likely Interview Questions:**
   - *"An operator calls saying 'all readings from Metering Stream 2 are frozen on the SCADA screen.' Walk me through your step-by-step troubleshooting without shutting down the plant."*
   - *"How do you explain a complex software/communication fault to a non-automation client operator?"*
6. **Practical Scenarios to Solve:** Differentiate between a stuck SCADA display (frozen OPC service/driver) and a frozen field transmitter (plugged impulse line or failed ADC), and fix a daylight-saving / timezone mismatch causing incorrect daily fiscal totals.
7. **Your Transferable Experience:** Working alongside automation contractors and handling non-technical/client coordination in your current role is a direct asset for calm, structured customer communication.

---

### D. GRADUATE DEVELOPMENT

#### D1. Installation and commissioning / Onshore and offshore customer-site work
1. **Real Engineering Practice:** Taking tested panels/software from Cumbernauld FAT to customer terminals, refineries, or offshore platforms/FPSOs to execute mechanical/electrical completion checks, loop testing, Site Acceptance Testing (SAT), and handover.
2. **Required Technical Knowledge:** FAT vs SAT scope, redline markup discipline, loop check sheets, Permit-to-Work (PTW), Lockout/Tagout (LOTO / Isolation), Risk Assessments & Toolbox Talks.
3. **Software, Hardware & Protocols:** Loop calibrators, HART communicators, megameters/multimeters (used only on isolated circuits!), FAT/SAT punch-list trackers, TIA Portal / SCADA commissioning tools.
4. **Actual Graduate Tasks:** Witnessing or executing point-to-point I/O and 4–20 mA loop checks; verifying alarm setpoints and trip delays against the Cause & Effect matrix; documenting SAT punch-list items; shadowing senior commissioning engineers offshore.
5. **Likely Interview Questions:**
   - *"What is the difference between FAT and SAT, and what cannot be fully verified until SAT?"*
   - *"During an offshore commissioning visit, you find a wire doesn't match the schematic. What do you do?"*
6. **Practical Scenarios to Solve:** Execute a safe 5-point loop check (0%, 25%, 50%, 75%, 100%) on a 4–20 mA DP transmitter connected through an IS barrier to an S7-1500 AI card and SCADA HMI.
7. **Your Transferable Experience:** Exposure to industrial electrical panels, commissioning support, and reading electrical drawings/P&IDs in water projects translates immediately—just add strict oil & gas PTW/LOTO and hazardous-area rigor.

#### D2. Rotations (Project, Hardware, Service), International collaboration & BOSIET/MIST
1. **Real Engineering Practice:** Building well-rounded T-shaped competence across design (Projects), physical hardware/integration (Hardware), and lifecycle troubleshooting (Service), while collaborating across Proserv offices (Aberdeen, Great Yarmouth, Stavanger, Houston, Abu Dhabi, Chennai).
2. **Required Technical Knowledge:** Version control & engineering handover standards across multi-site teams; offshore safety culture (**BOSIET** = Basic Offshore Safety Induction and Emergency Training, including HUET/helicopter underwater escape, sea survival, firefighting; **MIST** = Minimum Industry Safety Training, OPITO-standard offshore hazard awareness, PTW, dropped objects, H2S/gas hazards).
3. **Actual Graduate Tasks:** Supporting panel build/test in Cumbernauld Hardware bay; reviewing schematics from Chennai or Aberdeen; preparing shipping/FAT dossiers; completing OPITO BOSIET + CA-EBS + MIST + OGUK medical before first offshore mobilization.
4. **Likely Interview Questions:**
   - *"Why does a rotational graduate programme appeal to you, and what do you hope to gain from each of the three departments?"*
   - *"Are you genuinely comfortable working offshore, and what do BOSIET and MIST cover?"*
5. **Practical Scenarios to Solve:** Coordinate a software modification between a Cumbernauld engineer and a remote site engineer in a different time zone using disciplined configuration management and test scripts.
6. **Your Transferable Experience:** Collaborating with contractors and engineering teams + willingness to learn field realities gives you a strong foundation; demonstrating accurate awareness of BOSIET/MIST and Proserv's global footprint shows serious commitment.
