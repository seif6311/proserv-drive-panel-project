# Part 5 — Complete Technical Interview Question Bank (Proserv Graduate Edition)

> **Interview Strategy:** Notice every question below includes a **60-Second Spoken Interview Answer** (crisp, natural, graduate-level) plus **Common Mistakes** and **Likely Follow-Ups** so you can rehearse verbally tonight and Wednesday.

---

## Category A — PLC & Automation Architecture (Basic → Advanced)

### Q1. Explain the architecture of a PLC-based automation system.
- **Testing:** Big-picture hardware + software mental model.
- **Detailed Answer:** Field sensors (`4–20 mA`, RTDs, `24 VDC` switches) and actuators (`MOVs`, solenoids, pumps) wire via marshalling terminals (and IS barriers in hazardous zones) into PLC local or distributed I/O modules (`ET 200SP`). The PLC CPU executes cyclic deterministic logic (`OB1`/`OB30`) powered by redundant `24 VDC` PSUs + UPS. An HMI/SCADA workstation communicates with the PLC over industrial Ethernet (OPC UA, PROFINET, Modbus TCP) for operator visualization, alarms, and trending, while hardwired safety relays/ESD handle critical shutdowns independently.
- **60-Sec Version:** *"A PLC system has four layers: field instruments and final elements wired into marshalling terminals and any required IS barriers; PLC input/output cards—either local or distributed over PROFINET; the PLC CPU running deterministic scan-cycle logic powered by redundant 24 V supplies; and an HMI/SCADA layer over Ethernet for visualization, alarms, and logging, alongside independent hardwired safety interlocks."*
- **Avoid:** Forgetting power supplies/protection, or claiming SCADA executes real-time interlocks.
- **Follow-up:** *What happens to the skid if the SCADA server crashes?* (PLC continues running autonomously!)

### Q2. What happens during a PLC scan cycle?
- **Testing:** Determinism, `PII`/`PIQ`, race/double-coil bugs.
- **Detailed & 60-Sec Answer:** *"The CPU performs OS housekeeping/watchdog checks, snapshots all physical inputs into the Process Image Input (`PII`), executes `OB1` top-to-bottom writing results into the Process Image Output (`PIQ`), and then updates all physical output cards at the end of the scan. Because `PIQ` only flushes at the end, writing the same output coil in two places causes a double-coil bug where the last network overwrites the first. Time-critical PID loops run in a fixed cyclic interrupt like `OB30` so $\Delta t$ doesn't vary with scan time."*
- **Follow-up:** *How can an input change faster than the scan cycle be caught?* (Hardware interrupt `OB40` or High-Speed Counter `HSC`!)

### Q3. What is the difference between an `FB` and an `FC` in Siemens TIA Portal?
- **Testing:** Real structured TIA Portal competence vs basic `OB1` coding.
- **60-Sec Answer:** *"An `FC` (Function) is stateless—it has no Instance Data Block and only temporary memory, so it's ideal for pure math like scaling a `4–20 mA` signal or swapping Modbus bytes. An `FB` (Function Block) has a dedicated Instance Data Block storing `Static` memory across scans, making it essential for motors, valves, timers, edge triggers, and state machines—and it lets us embed multiple instances cleanly inside a parent FB."*
- **Follow-up:** *What are `OB82` and `OB86` for?* (Diagnostic wire-break and remote PROFINET rack failure interrupts so the PLC flags faults and fails safe instead of operating blind.)

### Q4. Why do industrial instrumentation loops use `4–20 mA` instead of `0–10 V`?
- **60-Sec Answer:** *"Three reasons: First, current stays identical throughout a series loop, so long cable resistance doesn't cause voltage-drop measurement error like `0–10 V`. Second, the `4 mA` live zero both powers 2-wire loop transmitters and lets us detect a broken wire (`< 3.6 mA` / `-32768` in Siemens) vs a true 0% reading. Third, low-impedance `250 Ω` current shunts reject electromagnetic noise much better."*
- **Follow-up:** *What happens if you connect a 4-wire active transmitter to an active PLC AI channel?* (Both try to drive `24 V`—use a passive AI channel or a galvanic signal isolator!)

### Q5. Explain the difference between a PLC, an RTU, a SCADA system, and a DCS.
- **60-Sec Answer:** *"A PLC handles fast deterministic skid control and interlocks (`1–50 ms`). An RTU is built for autonomous telemetry at remote sites over unreliable WAN links with low power, store-and-forward buffering, and protocols like DNP3/Modbus. SCADA is the supervisory software layer aggregating multiple PLCs, RTUs, and flow computers for HMI mimics, alarms, historians, and reporting. A DCS is a plant-wide continuous control system with one unified database for controllers, HMIs, and alarms—and Proserv skids often hand supervisory data upward to a client's DCS."*

---

## Category B — Industrial Communication Protocols (High Priority!)

### Q6. Explain the differences between Modbus RTU and Modbus TCP.
- **60-Sec Answer:** *"Modbus RTU runs over serial RS-485/232, uses binary framing delimited by 3.5 character times of silence, a 1-byte Slave ID (1–247), and a 16-bit CRC, and is strictly single-master half-duplex—great for long 1200 m field runs to gas chromatographs or analyzers. Modbus TCP wraps the Modbus PDU inside TCP/IP on Port 502, replacing the Slave ID and CRC with a 7-byte MBAP header (using Ethernet FCS/TCP checksums and a Unit ID for gateway routing). It supports multiple clients and higher speed, though neither protocol has built-in encryption or timestamps."*
- **Follow-up:** *Why does RS-485 need `120 Ω` resistors and where do they go?* (Only at the two physical ends of the daisy-chain to match cable impedance and absorb reflections.)

### Q7. How would you integrate a third-party Modbus TCP flow computer with a Siemens S7-1500 PLC?
- **60-Sec Answer:** *"First I'd confirm IP/subnet alignment, Port 502 access, 1-based vs 0-based register offsets, and Float32 word order (`ABCD` vs `CDAB`) from the flow computer's ICD. In TIA Portal, I'd configure `MB_CLIENT` with a `TCON_IP_v4` connection and matching `MB_Unit_ID`, grouping contiguous registers into minimal block reads. In SCL, I'd word-swap raw `WORD`s if needed before converting to `REAL`. Finally, I'd add a dual watchdog monitoring both `MB_CLIENT.ERROR` and an incrementing heartbeat register so a frozen flow computer app never passes stale fiscal values silently."*

### Q8. What is OPC UA, why is it used over OPC DA, and how does it work?
- **60-Sec Answer:** *"Classic OPC DA relied on Windows COM/DCOM, tying it to Windows and using dynamic RPC ports that break across firewalls and NAT. OPC UA (IEC 62541) is cross-platform—running embedded even inside S7-1500 PLCs—and uses one TCP port (4840) with built-in X.509 certificates and AES encryption. Internally, an OPC UA server exposes an object-oriented Address Space of typed nodes and methods; clients open a SecureChannel/Session and create Subscriptions so the server pushes changed values by exception with source timestamps and status quality codes."*
- **Follow-up:** *What are the two most common first-time OPC UA connection failures?* (Untrusted client/server X.509 certificate in the Rejected folder, and NTP clock skew!)

### Q9. A PROFINET remote I/O rack responds to `ping`, yet the PLC has a red Bus Fault (`BF`) LED. Why?
- **60-Sec Answer:** *"PROFINET IO identifies devices by their `NameOfStation` (Device Name) via Layer 2 DCP, not primarily by IP. If a replacement ET 200SP module has the right IP or responds to ping, it will still show `BF` if its Device Name doesn't match TIA Portal character-for-character, if its GSDML/slot hardware config doesn't match, or if an unmanaged switch is stripping `802.1Q` VLAN priority tags."*

---

## Category C — Metering Systems & Oil & Gas (Cumbernauld Core!)

### Q10. What is custody transfer / fiscal metering, and why isn't it done solely in a PLC?
- **60-Sec Answer:** *"Custody transfer metering is the legal 'cash register' quantifying hydrocarbon mass, volume, or energy where ownership changes hands—and fiscal metering is the statutory basis for royalties and taxes, often targeting `±0.25%` uncertainty on liquids. Dedicated flow computers like ABB Flow-X or Emerson S600+ are used instead of standard PLCs because they run audited standards (ISO 5167, AGA 8, API MPMS), support ISO 6551 dual-pulse security, handle prover double-chronometry, and lock tamper-evident audit trails and non-resettable totals—while the PLC handles valve sequencing, stream switching, and interlocks."*

### Q11. What is a flow computer, and why are pressure and temperature compensation required?
- **60-Sec Answer:** *"A flow computer is a specialized microprocessor unit that takes raw pulse/meter flow, P, T, density, and gas composition inputs to calculate standard/base volume, mass, and energy in real time. Because gas is highly compressible (requiring AGA 8 compressibility $Z$ and absolute $P/T$) and crude oil expands/compresses with $T$ and $P$ ($C_{TL}, C_{PL}$), uncompensated line volume would fluctuate wildly with temperature and pressure and couldn't be traded fairly."*

### Q12. What is meter proving, and what makes a meter fail proving?
- **60-Sec Answer:** *"Proving is live in-situ calibration of a duty flowmeter against a certified reference volume—such as a bidirectional sphere prover or compact prover—at actual operating fluid conditions to determine a Meter Factor ($MF$). Typically 5 consecutive runs must agree within `0.05%` repeatability. A meter with consistent bias can be corrected by $MF$, but if worn bearings, gas entrainment, or bypassing valves cause random scatter, it fails repeatability and cannot be validly proven."*

### Q13. Compare SIL 1, SIL 2, and SIL 3, and explain ATEX Intrinsic Safety (`Ex i`).
- **60-Sec Answer:** *"SIL (IEC 61508/61511) quantifies the Risk Reduction Factor of an entire Safety Instrumented Function—Sensor, Logic Solver, and Final Element combined: SIL 1 reduces risk 10–100× ($PFD\ 10^{-1}\text{–}10^{-2}$, e.g., tank overfill), SIL 2 reduces 100–1,000× ($10^{-2}\text{–}10^{-3}$, e.g., separator ESD), and SIL 3 reduces 1,000–10,000× ($10^{-3}\text{–}10^{-4}$, e.g., subsea HIPPS).*
*For hazardous areas, ATEX `Ex i` (Intrinsic Safety) limits electrical voltage, current, and stored capacitance/inductance via a safe-area galvanic isolator or Zener barrier so neither a spark nor surface heat can ignite gas—even under fault conditions (`Ex ia` for Zone 0/1/2), verified via entity parameter checks ($U_o \le U_i$, etc.)."*

---

## Category D — SCADA, Networking, Cybersecurity & Troubleshooting

### Q14. How does a SCADA system acquire data from multiple devices, and how do you handle intermittent comms failures?
- **60-Sec Answer:** *"SCADA polls or subscribes via industrial drivers—OPC UA subscriptions for PLCs/servers, Modbus TCP for flow computers, and serial-to-Ethernet gateways like Moxa for legacy RS-485 analyzers—grouped into fast, standard, and slow scan classes. For intermittent failures, I implement bidirectional heartbeats/watchdogs to flag Bad Quality (`####`) rather than showing stale values, then troubleshoot bottom-up: switch Link LEDs and cables, `ping` and port tests, Wireshark packet captures (`tcp.analysis.retransmission`, CRC/timeouts), and checking device socket limits or RS-485 termination/grounding."*

### Q15. How would you upgrade/secure a legacy SCADA system and implement secure remote access?
- **60-Sec Answer:** *"In OT, Safety and Availability come first—so we never auto-patch live servers. First I take verified bare-metal disk images plus PLC/Flow Computer backups and test updates on an offline clone VM or FAT rig. On redundant SCADA pairs, I patch Standby first, fail over, and keep a written rollback plan. If an old Windows OS can't be patched directly, we harden it around the edges using IEC 62443 zones and conduits: strict firewall rules, locked USB ports, application whitelisting, and MFA-protected VPN into an IDMZ jump host for audited remote support rather than exposing RDP or PLCs directly."*

### Q16. Explain the difference between FAT and SAT.
- **60-Sec Answer:** *"FAT (Factory Acceptance Test) happens in the workshop (like Cumbernauld) before shipping, using simulators to prove 100% panel wiring, I/O mapping, Cause & Effect logic, SCADA screens, Valid8™ checks, and redundancy failover. SAT (Site Acceptance Test) happens on-site or offshore after installation to prove what FAT cannot: real field cable lengths/noise, actual `4–20 mA` loop checks from field transmitters, live valve mechanics, live hydrocarbon meter proving, and integration with the client's live DCS and firewalls."*
