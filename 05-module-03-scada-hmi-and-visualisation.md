# Module 3 — SCADA, HMI and Industrial Visualisation (Priority 1)

*(Standalone reference file mirroring and expanding Part 2's Module 3 for offline revision — paired with [04-module-05-metering-systems-and-instrumentation.md](file:///d:/interview%20prep/proserv/04-module-05-metering-systems-and-instrumentation.md).)*

---

## 1. Control Hierarchy: PLC vs. RTU vs. HMI vs. SCADA vs. DCS

Understanding exact system boundaries is critical at Proserv because Cumbernauld builds **skid-level PLC + Flow Computer + Local HMI/SCADA panels** that must integrate cleanly into a client's **Platform DCS or Enterprise SCADA**.

| Layer / Device | Typical Scan / Update | Autonomy if Upper Layer Fails | Typical Hardware / Software |
| :--- | :---: | :--- | :--- |
| **Field Instrumentation** | Continuous / `10–250 ms` | Fully autonomous | Transmitters (`4–20 mA` + HART), Ultrasonic/Coriolis/Turbine meters, MOVs |
| **PLC** | `1–50 ms` deterministic | **100% autonomous** for skid control & interlocks | Siemens S7-1200 / S7-1500 / S7-1500R, Rockwell ControlLogix / CompactLogix |
| **Flow Computer** | `100–500 ms` | **100% autonomous** fiscal calculation & batch logs | ABB Flow-X, Emerson S600+/FB, Krohne Summit 8800, OMNI |
| **RTU** | `100 ms–5 s` | **100% autonomous** + store-and-forward WAN buffer | Remote wellhead/pipeline RTUs (DNP3 / IEC 60870-5-104 / Modbus) |
| **Local HMI** | `250 ms–1 s` | Local skid operation only | Siemens Comfort / Unified Panel, local Industrial PC |
| **SCADA** | `250 ms–5 s` | Supervises multiple skids/RTUs; historical logging | **Ignition, ABB eXLerate, AVEVA PlantSCADA (Citect), WinCC, Proserv TIACS** |
| **Plant DCS** | `50 ms–1 s` | Plant-wide continuous control & safety integration | Emerson DeltaV, Honeywell Experion, ABB 800xA, Yokogawa CENTUM |

---

## 2. Internal SCADA Architecture & Engineering Design Details

### 2.1 Tag Database & UDT Structuring
Instead of creating 500 disconnected flat tags (`V101_Open`, `V101_Closed`, `V101_Cmd`, `V101_Fault`), modern SCADA platforms (Ignition, WinCC, PlantSCADA) use **User Defined Types (UDTs) / Object Templates**:
- Define one `UDT_XV_Valve` containing `.ZSO` (Opened LS), `.ZSC` (Closed LS), `.Cmd_Open`, `.Cmd_Close`, `.AutoMan`, `.TransitFault`, `.Interlocked`, `.Description`.
- Bind one parameterized **Valve Faceplate Popup** to `UDT_XV_Valve` — passing only the instance path (e.g., `Skid1/XV_101`). This eliminates copy-paste tag errors across 40 valves during FAT!

### 2.2 Polling Groups (Scan Classes)
- **Fast (`250–500 ms`):** Prover sphere detector status, surge/ESD trip indicators, active stream switching valves.
- **Standard (`1000 ms`):** Flow rates, line pressures, temperatures, pump status, standard alarms.
- **Slow (`5–60 s`):** Gas chromatograph molar composition (`C1..C6+`, `N2`, `CO2`), cumulative lifetime totals, switch/UPS health.

### 2.3 Alarm Management (ISA-18.2 / EEMUA 191)
- **Lifecycle:** Identification → Rationalization (confirm cause, consequence, operator action, response time, priority) → Implementation (deadband + on/off delay) → Monitoring (KPI target: `< 6 alarms/operator/hour` average; zero standing/chattering alarms).
- **Shelving vs. Suppressing vs. Inhibiting:**
  - *Shelving:* Temporary, time-boxed (`e.g. 8 hr`) operator mute with full audit log.
  - *State-Based Suppression:* Automatically hide "Low Flow Alarm" when Stream 2 block valves are intentionally closed (avoids flooding!).
  - *Out-of-Service / Maintenance Bypass:* Logged supervisor action during sensor calibration.

### 2.4 Redundancy & Failover Mechanics
- **Redundant SCADA Server Pair (`Active` / `Passive` or `Primary` / `Standby`):**
  - Connected via a dedicated **Redundancy Sync Link** (VLAN/crossover) + shared or replicated SQL Historian.
  - **Split-Brain Prevention:** Both servers verify peer health *and* monitor a neutral witness / gateway IP so if only the sync cable breaks, both servers don't try to take control simultaneously!
  - **Device Connection Licensing & Socket Check:** Ensure PLCs and Flow Computers have enough concurrent TCP/OPC UA connections for **both** Primary and Standby servers (plus Engineering Workstation + Valid8™) if Standby keeps hot sockets open!

### 2.5 Time Synchronization & Data Integrity
- Deploy an internal **GPS/DCF77-locked NTP Server** on the OT network (or sync from platform master clock).
- Sync SCADA Servers → PLCs (`OB` clock sync / NTP client) → Flow Computers → Managed Switches.
- *Why it matters:* Daily fiscal closeout happens at a contractual **Gas Day / Oil Day** boundary (e.g., `06:00 UTC`). A 2-minute clock drift between Flow Computer and SCADA causes batch reconciliation disputes!

---

## 3. Worked Exercise 3 Preview (Try Before Peeking!)

**Prompt:** Design the SCADA architecture for a **2-Stream Fiscal Gas Metering Skid** (2× Emerson S600+ Flow Computers, 1× Siemens S7-1500R Redundant PLC, 1× Modbus RTU Gas Chromatograph, 2× Local Operator Workstations, plus Proserv Valid8™ and Client DCS handover). Specify:
1. Hardware & network layout (ports, protocols, redundancy).
2. 4-level HMI screen hierarchy (ISA-101).
3. Tag scan classes and watchdog logic.
4. Three critical FAT test cases to prove SCADA-to-hardware reliability.
