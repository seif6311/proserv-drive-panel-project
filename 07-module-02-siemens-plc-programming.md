# Module 2 — PLC Programming and Advanced Control: Siemens S7-1200 / S7-1500 (Priority 1)

*(Standalone reference file mirroring and expanding Part 3's Module 2 — paired with [06-module-01-industrial-automation-fundamentals.md](file:///d:/interview%20prep/proserv/06-module-01-industrial-automation-fundamentals.md).)*

---

## 1. PLC CPU Internals & Scan Cycle Details

1. **OS Housekeeping & Watchdog:** Starts scan timer (typically `150 ms` max default on S7-1500; exceeding triggers `OB80` Time Error or CPU `STOP`).
2. **Process Image Input (`PII`):** Reads hardware input modules into RAM snapshot (`%I`). Ensures logical consistency across all networks in the scan.
3. **Program Execution (`OB1` + Interrupts):**
   - `OB1` executes sequentially. Higher-priority interrupts (`OB30` Cyclic, `OB40` Hardware Interrupt, `OB82` Diagnostic) can pause `OB1` mid-scan, run, and return!
   - **Concurrency Rule:** If `OB30` and `OB1` share a variable, keep ownership single-writer to avoid race conditions.
4. **Process Image Output (`PIQ`):** Transfers `%Q` RAM image to physical output cards simultaneously.

---

## 2. S7-1200 vs. S7-1500 vs. S7-1500R Hardware Selection

| Feature | S7-1200 | S7-1500 | S7-1500R / H |
| :--- | :--- | :--- | :--- |
| **Role** | Small standalone skids | Medium/large metering & control panels | High-availability critical process/metering |
| **OPC UA Server** | Supported (FW v4.4+, limited nodes) | Native robust embedded OPC UA Server | Native (H-system supported in newer FW) |
| **Interfaces** | 1× PROFINET port (2-port switch on some) | Multiple isolated Ethernet ports (`X1` PROFINET I/O, `X2` SCADA/DCS LAN) | Redundant MRP ring (`R`) or fiber sync (`H`) |
| **Diagnostics** | LEDs + TIA Online | Front LCD screen + rich diagnostic buffer | Seamless primary/backup failover |

---

## 3. Structured Equipment FB Pattern (Production-Grade Template)

Every motor, pump, and valve in a Proserv panel should follow a unified **Equipment Control FB** pattern:
- **Inputs:** `iRunFeedback`, `iTripHealthy (NC)`, `iPermissiveOK`, `iInterlockTrip`, `iAutoCmd`, `iReset`, `iSimEnable`, `iSimFeedback`.
- **InOut / HMI UDT:** `ioHMI` (Mode `Auto/Man`, `ManCmd`, `MaintBypass`, `StatusWord`, `AlarmWord`, `RunHours`).
- **Outputs:** `qCmdCoil`, `qFaultActive`, `qRunning`.
- **Internal Logic:**
  1. **Mode Arbiter:** `Auto` vs `Manual` (bumpless, drop manual command on mode switch or interlock!).
  2. **Safety Gate (Single Master):** `Command := (ModeAuto ? iAutoCmd : ManCmd) AND iPermissiveOK AND NOT iInterlockTrip AND NOT statFaultLatched AND iTripHealthy`.
  3. **Feedback Watchdog (`TON`):** If `qCmdCoil` ON for `> 3 s` and `NOT iRunFeedback`, latch `statFaultLatched := TRUE` (`Feedback Timeout`)!
  4. **Run-Hour Accumulator:** Increment `DINT/REAL` run hours in `OB30` (`1 s` pulse) for Duty/Standby alternation and predictive maintenance (feeds directly into systems like Proserv **AEGIS**!).

---

## 4. Fault & Diagnostic Organization Blocks (Essential for S7-1500)
- **`OB80` (Time Error):** Scan cycle exceeded max time (prevent infinite `WHILE` loops in SCL!).
- **`OB82` (Diagnostic Interrupt):** Wire break (`4–20 mA < 1.18 mA`), short circuit, or missing `24 VDC` module supply on an AI/DI card—triggers immediate hardware alarm without crashing CPU.
- **`OB86` (Rack / Station Failure):** Remote ET 200SP PROFINET rack disconnected or powered off. **Without `OB86` (or properly handled errors), older CPUs could go to `STOP`; on S7-1500, loading `OB86` lets you detect exact `LADDR` of the dropped rack and force all its inputs to a known fail-safe state!**
- **`OB121` / `OB122` (Programming / I/O Access Error):** Handles missing peripheral reads gracefully while logging diagnostic alarms.

---

## 5. Worked Exercise 1 & Exercise 5 (Attempt Before Checking!)

### Exercise 1: PLC-Based Tank Monitoring & Control System
- **System:** Surge/Buffer Vessel with Radar Level `LT-101` (`4–20 mA`, `0–10 m`), High-High Switch `LSHH-101` (`NC`), Low-Low Switch `LSLL-102` (`NC`), Inlet MOV `XV-101`, Duty/Standby Discharge Pumps `P-101A`/`P-101B`.
- **Tasks:**
  1. Define the `4–20 mA` analog scaling + wire-break/over-range fault logic.
  2. Define level control bands (`Start Pump @ 6.5 m`, `Stop Pump @ 2.5 m`, `Lead/Lag @ 8.0 m`, `High-High Trip closes XV-101 @ 9.0 m`, `Low-Low Trip stops both pumps @ 1.0 m`).
  3. Outline your `FB`, `FC`, `DB`, and `OB` architecture in TIA Portal.

### Exercise 5: Valve + Pump Sequence with Interlocks & Alarms
- Write the state transitions (`0 → 10 → 20 → 30 → 99`) for starting a metering booster pump **only after** its suction valve (`ZSO`) and discharge valve (`ZSO`) confirm open, with a `15 s` step timeout and contradictory limit-switch detection (`ZSO AND ZSC`).
