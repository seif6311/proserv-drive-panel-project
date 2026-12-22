# Module 10 — Service, Support & Live Troubleshooting Methodology (Priority 2)

> **Why Module 10 Matters:** Proserv's **Service** rotation covers *"security software updates, advising customers on system operation, troubleshooting bugs and technical problems, and maintaining system performance"*. Live oil & gas metering systems often generate revenue every second—your **first rule is DO NO HARM** (never guess, never reboot or download blindly on a live running skid!).

---

## 1. Professional 6-Step Live Troubleshooting Methodology

1. **Stabilize & Gather Exact Context (Read-Only):** Talk to the operator—what changed right before the fault (maintenance, calibration, storm, Windows update, valve stroke)? Check which streams/tags are affected (one tag vs one card vs whole rack vs whole PLC).
2. **Isolate by Boundary / Binary Split:** Divide the signal chain in half:
   - *Instrumentation chain:* `Field Sensor → Junction Box → IS Barrier → Marshalling Terminal → PLC I/O Card → PLC Logic → SCADA Tag`
   - *Comms chain:* `Layer 1 (LEDs/Cable) → Layer 2/3 (ARP/IP/VLAN) → Layer 4 (TCP Port) → Layer 7 (Protocol/Register/Cert)`
3. **Measure / Observe Before Modifying:** Use **read-only** tools first (multimeter, clamp meter, TIA Watch Table, Wireshark, Event Viewer, flow computer alarm logs).
4. **Check Single-Change Rule:** Never change two things at once—if you fix it, you won't know what caused it, or you may break something else.
5. **Apply Minimal Safe Corrective Action (With MOC/PTW):** Replace failed hardware/fix bug cleanly (using Simulation/Override ONLY under approved Maintenance Bypass & verbal operator awareness).
6. **Verify End-to-End & Prevent Recurrence:** Confirm local transmitter == PLC raw == Flow Computer == SCADA display; record Root Cause Analysis (**RCA**) and preventive action (e.g., adding watchdog alarm, fixing termination, updating backup).

---

## 2. Comprehensive Troubleshooting Matrix (All 15 Scenarios)

### Scenario 1: PLC Communication Failure (PLC ↔ Remote I/O or PLC ↔ PLC)
- **Symptoms:** Red `BF` / `ERROR` LED on CPU; remote I/O values frozen or `0`; `OB86` station failure alarm.
- **Possible Causes:** Cut/unplugged Ethernet/PROFINET cable, switch power loss, `NameOfStation` mismatch after card swap, IP conflict, SFP fiber failure.
- **Diagnostic Procedure & Tools:** Inspect switch & PLC port Link LEDs → TIA Portal "Online & Diagnostics" / Diagnostic Buffer + PRONETA → verify `NameOfStation` & `ping` / ARP (`arp -a`).
- **Corrective Action & Verification:** Reseat/replace patch cord, reassign exact PROFINET Device Name via DCP, clear duplicate IP; confirm `BF` LED clears & `OB86` incoming/outgoing clears. **Prevent:** Enable MRP ring redundancy & label cables clearly.

### Scenario 2: SCADA Losing Connection to a PLC
- **Symptoms:** SCADA tags turn `####` / `Bad Quality`; Comms Loss alarm active; PLC itself continues running locally.
- **Possible Causes:** Firewall/VLAN change, PLC max concurrent OPC UA / S7 connections exhausted, expired/untrusted OPC UA X.509 cert, clock skew (`NTP` failed), SCADA driver service hung.
- **Diagnostic Procedure & Tools:** From SCADA server run `ping <PLC_IP>` and `Test-NetConnection <PLC_IP> -Port 4840` (or `102`) → inspect SCADA Driver logs & UaExpert → check PLC CPU comms connection load in TIA Portal.
- **Corrective Action & Verification:** Re-trust cert / sync NTP / restart *only* the SCADA device driver (not whole server!) / free stale connections; confirm tags turn `Good` & heartbeat ticks. **Prevent:** Dedicated connection reserve + automated cert/NTP monitoring.

### Scenario 3: Incorrect Sensor Readings (Steady Bias or Wrong Engineering Units)
- **Symptoms:** SCADA shows `145 °C` when gauge reads `45 °C`, or pressure offset by `+1.0 bar`.
- **Possible Causes:** `barg` vs `bara` mismatch (`1.013 bar` offset!), scaling range mismatch between transmitter (`0–100 bar`) and PLC/SCADA (`0–160 bar`), wrong RTD wire count (2-wire Pt100 lead resistance bias), plugged/wet impulse line.
- **Diagnostic Procedure & Tools:** Compare local transmitter LCD / **HART Communicator** PV directly against PLC Watch Table raw counts (`0..27648`) and SCADA tag scaling.
- **Corrective Action & Verification:** Align LRV/URV (`4 mA` / `20 mA`) across transmitter, I/O list, and PLC `SCALE_X`; bleed impulse line if blocked; verify 3-point check. **Prevent:** Lock HART ranges during SAT and record in Instrument Datasheet.

### Scenario 4: Intermittent Analogue Signals (Spikes, Dropouts, Drift)
- **Symptoms:** Pressure/flow jumps erratically to `-32768` or `32767` briefly, or shows `50 Hz` ripple.
- **Possible Causes:** Loose terminal ferrule, corroded JB screw, water ingress in field gland, **double-ended shield earth (ground loop)**, parallel routing next to VFD motor cable, marginal `24 VDC` loop voltage margin.
- **Diagnostic Procedure & Tools:** Measure loop DC voltage at transmitter terminals at `20 mA` (must stay above $V_{\min}$); check shield earthing (lift one end and test ripple); inspect TIA Trace waveform; gently wiggle panel ferrules while watching `mA` on Fluke 789.
- **Corrective Action & Verification:** Re-terminate loose ferrule, remove second shield earth, dry/reseal JB, add galvanic isolator; monitor TIA Trace for clean signal. **Prevent:** Use knife-disconnect terminals, bootlace ferrules, single-point shield earth.

### Scenario 5: Failed Communication with a Flow Computer (Modbus TCP / RTU)
- **Symptoms:** Valid8™ / SCADA / PLC shows Flow Computer `Comms Loss` or `Heartbeat Frozen` while FC front panel still counts flow locally!
- **Possible Causes:** FC reached max Modbus TCP sockets (`e.g. 4` sockets taken by hung clients), wrong `MB_Unit_ID` (`255` vs `1`), RS-485 `D+/D-` swap or missing `120 Ω` terminator, FC Ethernet interface locked up.
- **Diagnostic Procedure & Tools:** Check FC front-panel comms diagnostics → `Test-NetConnection <FC_IP> -Port 502` → Wireshark `tcp.port == 502` (look for `RST` or TCP retransmissions) → USB-RS485 + Modbus Poll directly at FC port.
- **Corrective Action & Verification:** Clear/increase socket timeout on FC, fix `MB_Unit_ID` or RS-485 polarity/termination; confirm `40001` heartbeat ticks cleanly in PLC & SCADA. **Prevent:** Stagger polling clients (let SCADA/Valid8 read via gateway or reserve dedicated socket slots).

### Scenario 6: Modbus Register Mapping Errors
- **Symptoms:** Flow rate reads `1.4e-42`, `NaN`, or `0.0` while pressure looks totally scrambled; or `Exception 0x02 (Illegal Data Address)`.
- **Possible Causes:** **1-based (`40001`) vs 0-based (`0x0000`) off-by-one** shift; **`CDAB` vs `ABCD` word swap** on 32-bit floats/64-bit doubles; `FC03` (Holding) vs `FC04` (Input) confusion; Enron 4-byte-per-register mode.
- **Diagnostic Procedure & Tools:** Capture raw 16-bit HEX registers with Modbus Poll / Wireshark; test known constant (e.g., `100.0` = `0x42C8_0000` vs `0x0000_42C8`) and shift register offset `±1`.
- **Corrective Action & Verification:** Fix offset / SCL word-swap order; verify live reading matches FC front display across 3 different values. **Prevent:** Mandatory ICD sign-off & FAT raw-HEX checklist.

### Scenario 7: Incorrect HMI Values (PLC Value Correct, HMI Wrong)
- **Symptoms:** TIA Portal Watch Table shows `65.2 barg`, HMI displays `652.0` or `0.0` or `####`.
- **Possible Causes:** HMI tag linear scaling (`×10`) applied on top of already-scaled PLC `REAL`; wrong HMI tag data type (`INT` bound to `REAL` address); stale HMI faceplate binding; `HMI Accessible` checkbox disabled in TIA DB.
- **Diagnostic Procedure & Tools:** Inspect PLC DB value online vs SCADA Tag Browser raw/scaled values and faceplate UDT path.
- **Corrective Action & Verification:** Align HMI tag datatype & 1:1 scaling; re-verify tag binding on screen. **Prevent:** Standardize UDTs so PLC always exports Engineering Units (`REAL`) and HMI never re-scales.

### Scenario 8: PLC CPU Faults (`STOP` Mode or Flashing `ERROR` LED)
- **Symptoms:** Process frozen/tripped; CPU front LED solid red/amber `STOP` or `MAINT`.
- **Possible Causes:** Unhandled `OB80` scan-cycle watchdog timeout (infinite `WHILE` loop in SCL), memory card corrupt/full, power supply brownout, missing fault `OB` on older CPU, hardware backplane fault.
- **Diagnostic Procedure & Tools:** **DO NOT immediately cycle power before reading diagnostics** (if accessible online, **Diagnostic Buffer** reveals exact fault timestamp and offending `FB/OB`!). Connect TIA Portal → Online & Diagnostics → Save Diagnostic Buffer!
- **Corrective Action & Verification:** Fix code loop / replace faulty module / verify `24 VDC` PSU; return CPU to `RUN` under PTW/operator coordination and verify outputs. **Prevent:** Avoid unbounded loops in SCL, load `OB80/82/86/121/122`, add `24 VDC` UPS.

### Scenario 9: Network Failures (Storms, Loops, Duplicate IP)
- **Symptoms:** Severe packet loss, sluggish SCADA, intermittent timeouts across multiple devices simultaneously.
- **Possible Causes:** Accidental patch loop on unmanaged switch (broadcast storm!), **duplicate IP address** from contractor plugging in laptop, duplex mismatch (`100 Full` vs `100 Half`), failing switch PSU/SFP.
- **Diagnostic Procedure & Tools:** Check managed switch CPU/traffic/CRC counters → Wireshark (`arp.duplicate-address-detected` or massive broadcast flood) → unplug suspicious non-essential patch leads one by one if storming.
- **Corrective Action & Verification:** Enable RSTP/MRP, unplug loop/rogue laptop, lock speeds/auto-neg consistently; confirm `0%` packet loss and normal latency (`< 2 ms`). **Prevent:** Port security (MAC allowlist), disable unused switch ports, assign dedicated commissioning IPs.

### Scenario 10: Hardware Failures (Burnt Output Card, Tripped Fuse, Dead IS Barrier)
- **Symptoms:** Valve won't open despite PLC `Q` LED lit, or all 8 channels on one card dead.
- **Possible Causes:** Blown channel/group fuse from field short circuit, welded interposing relay contact, burnt PLC transistor output (missing flyback diode!), failed IS galvanic isolator.
- **Diagnostic Procedure & Tools:** Multimeter check at `24 VDC` card supply terminals → output terminal voltage vs field side of fuse/relay → loop calibrator injection after barrier.
- **Corrective Action & Verification:** Isolate field short *before* replacing fuse! Swap faulty relay/barrier/I/O card (under LOTO/PTW) and test stroke/loop. **Prevent:** Selective electronic fuses, interposing relays with flyback diodes.

### Scenario 11: Software Bugs (Logic Deadlock, Edge-Case Race, UI Crash)
- **Symptoms:** State machine stuck in `Step 20`, or SCADA report crashes at midnight on month-end (`31st` / leap year).
- **Possible Causes:** Unhandled timeout/edge condition, integer overflow, memory leak in SCADA script, null value in SQL query.
- **Diagnostic Procedure & Tools:** Reproduce on Cumbernauld VM/PLCSIM using recorded logs/inputs; inspect TIA online block status / SCADA wrapper & SQL logs; check memory/CPU trending.
- **Corrective Action & Verification:** Patch & regression-test in VM/FAT rig first, deploy under MOC, monitor `24–48 h`. **Prevent:** Step timeouts in every `CASE` state machine, null/bounds guards, code peer review.

### Scenario 12: Legacy Operating Systems (Windows 7 / XP / Server 2008)
- **Symptoms:** Slow boot, CMOS battery reset (`date 2001`), failing spinning HDD sectors, unsupported DCOM/driver crashes.
- **Possible Causes:** Aging hardware (`> 10 yr`), degrading electrolytic capacitors/HDDs, disk filled by old log files, unauthorized USB/IT scan.
- **Diagnostic Procedure & Tools:** Check SMART disk health, Windows Event Viewer (`Disk`, `System`, `Application`), Resource Monitor, free disk space.
- **Corrective Action & Verification:** Clone failing HDD to industrial SSD immediately; archive/purge old temp logs; plan **virtualization (P2V)** or Ignition/modern SCADA upgrade (Proserv core specialty!). **Prevent:** Scheduled disk-image backups + industrial SSDs + firewall isolation.

### Scenario 13: Failed Software Updates / Patching
- **Symptoms:** After OS/SCADA/firmware update, OPC comms fail, drivers won't load, or PC boot-loops.
- **Possible Causes:** Broken DCOM/COM security hardening (e.g., KB5004442 DCOM changes!), unsigned driver blocked, PLC firmware mismatch with TIA Portal project version, skipping offline staging.
- **Diagnostic Procedure & Tools:** Windows Event Viewer, driver service console, TIA version compare.
- **Corrective Action & Verification:** **Execute tested Rollback Plan** (restore pre-update disk image / revert standby node) immediately to restore plant visibility, then diagnose offline on VM! **Prevent:** Mandatory pre-update verified image + offline VM test + Standby-first rollout.

### Scenario 14: Data Loss (Missing Historian Trends or Fiscal Batch Records)
- **Symptoms:** Flatline/blank gaps on trends or missing daily closeout report.
- **Possible Causes:** SQL transaction log full / disk 100% full, Store-and-Forward service stopped, clock/NTP jump, backup overwriting active DB.
- **Diagnostic Procedure & Tools:** Check SQL/InfluxDB service state, disk free space, SCADA Store-and-Forward quarantine folder, Flow Computer internal non-volatile batch memory (often retains last `30–90` days locally!).
- **Corrective Action & Verification:** Expand/archive DB, recover missing fiscal records directly from Flow Computer internal memory (`Valid8™` / manual import). **Prevent:** Disk-space `> 80%` SCADA alarms, automated off-box backups, Store-and-Forward enabled.

### Scenario 15: Incorrect Instrument Calibration
- **Symptoms:** Consistent bias across operating range (zero shift or span drift), failed Valid8™ / check-meter comparison.
- **Possible Causes:** Transmitter zero drift from overpressure/temperature swing, wrong calibration curve/$K$-factor entered in flow computer, mechanical wear on turbine/orifice edge.
- **Diagnostic Procedure & Tools:** Isolate/vent transmitter per PTW and test 5-point (`0, 25, 50, 75, 100%`) against certified pressure calibrator/deadweight tester or dry-block RTD calibrator; inspect flow computer audit log for recent constant edits.
- **Corrective Action & Verification:** Recalibrate/re-prove per API/ISO procedure, verify end-to-end reading from field LCD → Flow Computer → SCADA, record as-found / as-left certificate. **Prevent:** Scheduled proving & **Proserv Dynamic Uncertainty** drift monitoring.
