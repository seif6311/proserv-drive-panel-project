# Module 7 — Industrial Hardware and Electrical Engineering (Priority 1)

> **Why Module 7 Matters for Proserv:** The job description explicitly emphasizes the **Hardware** rotation: *"interfaces between SCADA software and electronic hardware"*, *"communication and integration between different systems"*, and *"customer-specific engineering solutions"*. Understanding how a control cabinet is powered, isolated, wired, protected, and documented turns software knowledge into real panel engineering.

---

## 1. Core Hardware Building Blocks Inside a Proserv Control Panel

| Component | Purpose & Selection Criteria | Proserv / Industry Examples |
| :--- | :--- | :--- |
| **PLC & Redundant CPU** | Deterministic skid control, valve sequencing, interlocks | Siemens S7-1200/1500/1500R, Rockwell ControlLogix/CompactLogix |
| **Remote / Distributed I/O** | Sits in field JB or separate marshalling section; links via PROFINET/EtherNet/IP fiber or copper | Siemens **ET 200SP**, **ET 200iSP** (Ex-rated), Rockwell Point I/O / Flex I/O |
| **Industrial PC (IPC) / Embedded Controller** | Fanless, solid-state, DIN/rack-mount PC running local Ignition/eXLerate/TIACS/Valid8™ or Synaptec DES interrogator | Advantech, Siemens IPC, ruggedized 19" rack servers (`24 VDC` or dual AC PSU) |
| **RTU (Remote Terminal Unit)** | Low-power autonomous field telemetry (`-40..+70 °C`, store-and-forward, DNP3/Modbus/IEC-104) | Emerson ROC/FB, ABB, Schneider SCADAPack |
| **Communication Modules** | Add serial RS-485/232 or isolated Ethernet ports to a PLC rack | Siemens **CM PtP** (RS-422/485), **CP 1543-1** (secure Ethernet/firewall) |
| **Managed Network Switches** | VLANs, MRP/RSTP ring redundancy, IGMP snooping, port mirroring, SNMP health | Siemens SCALANCE, Hirschmann, Cisco IE, Moxa EDS |
| **Serial Gateways & Protocol Converters** | Bridge RS-485 RTU → Modbus TCP, or PROFINET ↔ EtherNet/IP | **Moxa NPort / MGate**, Red Lion Data Station, HMS Anybus X-gateway |
| **Flow Computers** | Audited fiscal calculations, dual-pulse inputs, HART, proving | ABB Flow-X, Emerson S600+/FB, Krohne Summit 8800, OMNI, Solartron |
| **Signal Isolators & IS Barriers** | 3-way galvanic isolation (`Input/Output/Power`), signal splitters, Zone 0/1 energy limiting | Pepperl+Fuchs, MTL (Eaton), Stahl, Phoenix Contact |
| **Power Supplies (PSU) & Redundancy Diode Modules** | `230 VAC` (or `110 VAC`) → `24 VDC`; pair two PSUs with an **OR-ing diode/MOSFET redundancy module** (`N+1`) | Siemens SITOP PSU6200/8200 + redundancy module |
| **UPS Systems** | **24 VDC UPS** (battery/ultracap) keeps PLC/FC/switch alive during power dips; **AC UPS** protects IPCs/SCADA servers for graceful SQL shutdown | SITOP UPS1600 (`24 VDC`), APC/Eaton online double-conversion AC UPS |

---

## 2. Engineering Calculations: Sizing a 24 VDC Panel Power Supply & UPS

Always size `24 VDC` PSUs with **`25–30%` headroom** for inrush and future expansion:

1. **Sum Steady-State Loads (`24 VDC`):**
   - S7-1500 CPU + I/O modules + ET 200SP: `2.5 A`
   - 2× Flow Computers: `2 × 1.2 A = 2.4 A`
   - Managed Switches + Moxa Gateway: `1.5 A`
   - 12× `4–20 mA` transmitters (`12 × 22 mA`): `0.26 A`
   - 10× Energized Solenoids/Relays (`10 × 0.25 A`): `2.5 A`
   - **Total Continuous Load:** `~9.16 A` (`~220 W`)
2. **Apply 30% Margin:** $9.16 \times 1.30 = 11.9\text{ A} \implies$ Select **two redundant `24 VDC / 20 A` PSUs** wired through a `40 A` redundancy module!
3. **MCB / Fuse Coordination (Critical!):** Separate `24 VDC` into selective electronic **load-monitoring channels** (e.g., SITOP PSE200U):
   - Ch 1: PLC & Flow Computers (`4 A`)
   - Ch 2: Network Switches & Gateways (`2 A`)
   - Ch 3: Analog Field Loops (`2 A`)
   - Ch 4: Digital Solenoids & Relays (`4 A`)
   *Why?* If one field solenoid cable shorts to ground outside, an electronic circuit protector trips **only Ch 4** in milliseconds so the `24 VDC` bus doesn't sag and crash the Flow Computers and PLC!
4. **UPS Autonomy:** Required `30 min` backup at `220 W`: $E = 220\text{ W} \times 0.5\text{ h} = 110\text{ Wh}$. Allowing `80%` usable depth-of-discharge + inverter/efficiency (`0.85`): $\text{Battery Wh} \ge \frac{110}{0.8 \times 0.85} \approx 162\text{ Wh} \implies$ at `24 V`, choose `≥ 7–10 Ah` (typically `12 Ah` SLA bank).

---

## 3. Reading Electrical Control Panel Schematics (IEC 60617 / EN 61346)

- **Page Grid & Cross-Referencing:** Pages use row/column grids (`Sheet 12 / Col 4`). A relay coil `K1` on `Sheet 5.3` lists where all its contacts live (`NO: 8.2, 8.5; NC: 9.1`).
- **Wire Ferrules & Terminal Blocks:** Every wire carries a printed ferrule matching schematic wire number or terminal tag (`-X1:14`). Use **disconnect knife terminals** for `4–20 mA` loops so commissioning engineers can insert a multimeter or loop calibrator in series without unscrewing wires! Use **fused terminals** with blown-fuse LEDs for field `24 VDC` outputs.
- **Interposing Relays:** Never drive heavy `110/230 VAC` MOV contactors or large solenoid valves directly from PLC `0.5 A` transistor outputs—always isolate through `24 VDC` **interposing relays** (with flyback diode) or solid-state relays.

---

## 4. Hardware Interfacing & Commissioning Checklist
1. **Before Power-On ("Cold Checks"):** Verify mechanical mounting, torque on terminals, zero loose strands, PSU voltage tap (`230 V` vs `115 V`), continuity of **PE**, **IE**, and **IS Earth (`< 1 Ω`)**, and insulation resistance (**megger ONLY with all PLC/electronic/IS modules disconnected!**).
2. **Power-On ("Hot Checks"):** Close upstream breaker with branch fuses pulled → verify `24.0 VDC` polarity → close branches one by one (Switches → PLC → Flow Computers → Field Loops).
3. **Third-Party Equipment Integration:** Build an **Interface Control Document (ICD)** defining connector pinouts, `24 V` vs dry-contact signal levels, IP/serial settings, register map, and physical test harness during FAT.
