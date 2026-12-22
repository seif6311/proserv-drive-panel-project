# Module 1 — Industrial Automation Fundamentals (Priority 1)

> **Why Module 1 Matters:** Interviewers love testing whether a graduate truly understands the physics and wiring behind `4–20 mA`, RTDs, control valves, earthing, and P&IDs—not just dragging blocks in TIA Portal. Since you already have ~1 year of water/wastewater panel exposure, this module turns surface familiarity into rock-solid first-principles mastery.

---

## 1. Industrial Automation Architecture & Control Loops

### 1.1 Centralised vs. Distributed Control
- **Centralised Control:** All field cables run directly back to one central PLC/marshalling cabinet (`4–20 mA` and `24 VDC` home-run cables). *Pros:* Simple maintenance, single cabinet to cool/protect. *Cons:* Huge multicore cable/trenching cost over long plant runs.
- **Distributed Control:** Remote I/O racks (e.g., Siemens **ET 200SP** / **ET 200iSP**) sit close to field skids inside local junction boxes/panels and connect back to the main PLC via dual **PROFINET** fiber/copper rings. *Pros:* Slashes field copper wiring, modular skid FAT. *Cons:* Requires local power, environmental/ATEX rating, and network redundancy.

### 1.2 Open-Loop vs. Closed-Loop Control
- **Open-Loop Control:** Controller sends an output command *without* measuring whether the desired result actually happened (e.g., running a dosing pump at fixed `50%` speed, or opening a fixed-timer drain valve). Cannot reject disturbances (supply pressure swings, fouling).
- **Closed-Loop (Feedback) Control:** Continuously compares **Process Variable ($PV$)** from a sensor against **Setpoint ($SP$)** to compute **Error ($e = SP - PV$)** and drive a **Final Control Element** via a controller (e.g., PID maintaining downstream gas pressure or surge vessel level).
  - **Direct-Acting vs. Reverse-Acting Controller:**
    - *Reverse-Acting (most common, e.g., Heating or Pressure Control Valve filling a vessel):* As $PV$ rises above $SP$, Controller Output ($CV$) **decreases** (closes inlet valve).
    - *Direct-Acting (e.g., Cooling or Back-Pressure Control Valve relieving pressure):* As $PV$ rises above $SP$, $CV$ **increases** (opens relief/vent valve).

---

## 2. Signals: Digital, Analogue, `4–20 mA`, `0–10 V` & Signal Conditioning

### 2.1 Digital Signals (Discrete)
- **Digital Inputs (DI):** Typically **`24 VDC`** (standard in industrial panels; `110/230 VAC` exists in older plants—watch out!).
  - **Sinking vs. Sourcing (PNP vs. NPN):**
    - European/Siemens standard is **PNP (Sourcing sensor → Sinking PLC DI)**: The field switch/sensor switches `+24 VDC` onto the PLC DI channel; the PLC DI internal resistor sinks current to `0 V (M)`.
    - **Fail-Safe DI Wiring Rule (Critical!):** Always wire **Emergency Stop (`E-Stop`), Low-Low Level, High-High Pressure Trips, and Valve Limit Switches** as **Normally Closed (NC)** contacts when healthy (`24 VDC = Healthy / 1`, `0 VDC = Tripped / Wire Break / Fuse Blown = 0`)! If a wire snaps or a terminal loosens, the PLC trips safely instead of staying blind!
- **Digital Outputs (DO):** Transistor (`24 VDC`, `0.5 A` max—fast, zero contact wear, used for pilot lamps/interposing relays) vs. Relay (`24 VDC` or `230 VAC`, `2–5 A`, galvanic isolation, slower mechanical wear).
  - **Inductive Kickback Suppression:** Always fit a **flyback diode** across `24 VDC` solenoid/relay coils (or RC snubber/varistor for AC coils) to stop hundreds of volts of inductive $L \frac{di}{dt}$ spike from destroying PLC transistor outputs or resetting CPUs!

### 2.2 Analogue Signals: Why `4–20 mA` Dominates `0–10 V`
- **`0–10 V` Voltage Signals:** Used *inside* clean cabinets (e.g., short potentiometer/VFD link). **Poor for field runs** because:
  1. Cable resistance causes $I \cdot R$ voltage drop along long runs.
  2. Susceptible to capacitive/EMI pickup.
  3. `0 V` cannot distinguish **0% measurement** from a **broken wire**!
- **`4–20 mA` Current Loop (Gold Standard):**
  1. **Immunity to Loop Resistance:** By Kirchhoff's Current Law, current is **identical everywhere in a series loop** regardless of cable length (until total loop resistance exceeds the transmitter's compliance limit, e.g., $R_{\max} = \frac{V_{\text{supply}} - V_{\min\_\text{tx}}}{0.02\text{ A}}$).
  2. **Live Zero (`4 mA` = 0%):**
     - Powers a **2-wire loop-powered transmitter** using the baseline `4 mA`!
     - Instantly detects faults via **NAMUR NE43** fault bands: `< 3.6 mA` = **Wire Break / Dead Transmitter**; `> 20.5–21.0 mA` = **Over-Range / Sensor Short**!
  3. **Noise Immunity:** Low-impedance shunt resistor (`250 Ω` or `500 Ω`) converts current to `1–5 V` at the PLC card—current loops reject induced voltage noise much better than high-impedance voltage inputs.

### 2.3 Engineering Calculations: `4–20 mA` Loop & Siemens Raw Scaling

#### Formula 1: Loop Resistance Budget (Always Check in Hardware Design!)
Suppose a `24 VDC` power supply feeds a 2-wire pressure transmitter requiring $V_{\min\_\text{tx}} = 12\text{ V}$ minimum terminal voltage, through an IS galvanic isolator ($V_{\text{drop}} = 4.5\text{ V}$), cable ($R_{\text{cable}} = 40\ \Omega$ round trip), and PLC AI card input impedance ($R_{\text{PLC}} = 250\ \Omega$):
- Max allowed current is `22 mA` (saturation/fault band).
- Available voltage at `22 mA`: $24 - 12 - 4.5 = 7.5\text{ V}$
- Max allowable total resistance: $R_{\max} = \frac{7.5\text{ V}}{0.022\text{ A}} = 341\ \Omega$
- Actual loop resistance: $40 + 250 = 290\ \Omega < 341\ \Omega \implies$ **PASS** (with `51 Ω` margin).

#### Formula 2: Siemens S7-1200 / S7-1500 `4–20 mA` Integer Scaling
Siemens analog cards represent nominal range as **`0` to `27648`** (`16#0000` to `16#6C00`):
- `4 mA` = `0` (`0%`)
- `12 mA` = `13824` (`50%`)
- `20 mA` = `27648` (`100%`)
- Over-range (`20.001..22.81 mA`) = `27649..32511`; Overflow = `32767`
- Under-range (`1.185..3.999 mA`) = `-4864..-1`; Wire break (`< 1.185 mA` or `< 3.6 mA` config) = **`-32768`** (`16#8000`)!

**Linear Scaling Formula:**
$$EU = \left(\frac{\text{Raw} - 0}{27648}\right) \times (EU_{\max} - EU_{\min}) + EU_{\min}$$
*(Example:* A `0–100 barg` transmitter reads `Raw = 16589`. Current = $4 + (16589/27648)\times 16 = 13.6\text{ mA}$. Pressure = $(16589/27648)\times 100 = 60.00\text{ barg}$.)

### 2.4 2-Wire vs. 3-Wire vs. 4-Wire Transmitters (Major Panel Wiring Pitfall!)
- **2-Wire (Loop-Powered / Passive):** Only 2 terminals (`+` and `-`). Powered by the `24 VDC` loop itself. PLC AI card either supplies loop power ("Active AI") or an external `24 VDC` PSU sits in series with a "Passive AI". **Never put two 24 V sources in the same loop!**
- **3-Wire:** Separate `24 VDC` supply (`+24 V`, `0 V`) + 1 Signal output referenced to `0 V`.
- **4-Wire (Externally Powered / Active):** Separate mains or `24 VDC` power terminals + isolated active `4–20 mA` output terminals. Must connect to a **Passive** AI channel (or use a signal isolator) so the PLC doesn't fight the transmitter's internal current source!

### 2.5 Signal Conditioning & HART
- **Signal Isolators / Splitters:** Provide 3-way galvanic isolation (`Input / Output / Power`) to eliminate ground loops when a non-isolated transmitter feeds a PLC, or split one `4–20 mA` signal to feed both a **Metering PLC** and an **ESD system** independently.
- **HART (Highway Addressable Remote Transducer):** Superimposes a digital **FSK (Frequency Shift Keying — `1200 Hz` = Logic 1, `2200 Hz` = Logic 0)** signal *on top of* the `4–20 mA` analog loop without disturbing the DC average! Carries tag ID, device diagnostics, secondary variables ($T$ alongside $\Delta P$), and allows remote calibration/configuration—or multidrop digital polling in flow computers (requires `250 Ω` minimum loop resistance for the HART modem!).

---

## 3. Process Measurement Sensors (P, T, L, F)

### 3.1 Temperature: RTDs (Pt100) vs. Thermocouples (TC)

| Feature | RTD (`Pt100` / `Pt1000`) | Thermocouple (`Type K`, `J`, `N`, `T`) |
| :--- | :--- | :--- |
| **Physics** | Resistance of pure platinum increases linearly with $T$ (`100.00 Ω` at `0 °C`, `~0.385 Ω/°C`) | **Seebeck Effect:** Two dissimilar metals joined at hot junction produce microvolt/millivolt EMF proportional to $\Delta T$ against **Cold Junction (CJ)** |
| **Range & Accuracy** | `-200 to +600 °C` (high accuracy `±0.1 °C` — **standard for fiscal metering!**) | `-200 to +1700 °C` (faster response, rugged in turbines/exhaust/flares, lower accuracy `±1–2 °C`) |
| **Wiring Rule** | **3-Wire** or **4-Wire** (eliminates lead-wire resistance error! Never use 2-wire Pt100 for metering: just `1 Ω` cable error = `+2.6 °C` bias!) | Must use **matching extension/compensating cable** all the way to the PLC/transmitter CJ terminal—never splice with plain copper terminal blocks! |

### 3.2 Pressure & Level Measurement
- **Pressure:** Gauge (`barg`, referenced to local atmospheric), Absolute (`bara`, referenced to vacuum — **required for gas flow equations!**), Differential (`mbar`/`bard`, across orifice plates, strainers, or wet-leg tank level).
- **Level:**
  - *Hydrostatic DP (`P = ρ·g·h`):* Cheap, reliable, sensitive to liquid density changes (e.g., water vs oil interface!).
  - *Guided Wave Radar (GWR) / Non-Contact Radar:* Measures time-of-flight of microwave pulses; unaffected by gas density/vapour (widely used in oil/water separators!).
  - *Ultrasonic Level:* Common in water sumps; **fails in hydrocarbon vapour/foam/vacuum** (speed of sound changes).
  - *Point Level Switches:* Tuning forks, displacers, magnetic floats (wired NC fail-safe for High-High / Low-Low interlocks).

---

## 4. Final Control Elements: Control Valves & Positioners

- **On/Off Isolation Valves (MOV / XV / SDV):**
  - *MOV (Motor Operated Valve):* Electric actuator, slow (`15–60 s`), stays put on power loss ("fail-last"), used for **metering stream selection** and prover diversion.
  - *Pneumatic Spring-Return SDV / XV:* Instrument air opens against a heavy spring; venting air via a **SOV (Solenoid Operated Valve)** slams the valve shut in `< 2–5 s` (**Fail-Safe Close = Air-to-Open / Spring-to-Close**). Fitted with **ZSO / ZSC** limit switches for open/closed feedback!
- **Modulating Control Valves & Smart Positioners:**
  - Globe, segmented ball, or butterfly body driven by a pneumatic diaphragm/piston actuator.
  - **Smart Valve Positioner (e.g., Fisher FIELDVUE, Siemens SIPART PS2):** Takes `4–20 mA` setpoint from the PLC, reads actual stem travel via a feedback linkage, and regulates instrument air pressure to overcome packing friction and fluid forces—plus reports **valve signature diagnostics, stiction, and stroke count** via HART.
  - **Fail Action (Must Know!):** **FC (Fail Close / Air-to-Open)** vs **FO (Fail Open / Air-to-Close)** vs **FL (Fail Last)** — chosen strictly by process safety (e.g., fuel gas supply = **FC**; flare/blowdown valve = **FO**; cooling water = **FO**).

---

## 5. Electrical Panels, Instrumentation Wiring, Earthing & Noise

- **Panel Segregation:** Keep `230/400 VAC` power wiring physically separated (`≥ 100–150 mm` or metal divider) from `24 VDC` digital I/O, and keep `24 VDC` relay-switching noise separated from low-level `4–20 mA` / RTD / HART / RS-485 instrumentation pairs! Never run signal cables parallel to VFD motor cables in the same tray; cross at `90°` if unavoidable.
- **Shielding & Ground Loops (Golden Rule):**
  - Shielded twisted-pair (**S/FTP** or overall foil + drain wire) blocks **capacitive (electric field)** noise via the foil/braid and **inductive (magnetic field)** noise via the twist!
  - **Earth the shield at ONE END ONLY** (typically the **Safe-Area Panel Instrument Earth `IE` busbar**, leaving the field sensor end insulated and trimmed back). Earthing *both* ends creates a **ground loop** whenever plant earth potential differs by even `1–2 V` between skid and control room—driving huge `50 Hz` circulating currents right down your shield!
- **Dirty Earth (PE) vs. Clean Instrument Earth (IE) / IS Earth:** Keep motor/chassis Protective Earth separate from low-noise Instrument Earth (`IE`) and dedicated **Intrinsically Safe Earth (`< 1 Ω` to plant earth)** for Zener barriers.

---

## 6. P&IDs & ISA-5.1 Tagging Conventions

Every instrument bubble follows **`[Measured Variable] + [Modifier/Function]`** + Loop Number:
- **First Letters:** `P` (Pressure), `T` (Temperature), `F` (Flow), `L` (Level), `A` (Analyzer), `H` (Hand), `X` (Unclassified / On-Off Valve), `Z` (Position/Safety).
- **Modifiers / Functions:** `I` (Indicator), `T` (Transmitter), `C` (Controller), `V` (Valve), `S` (Switch), `E` (Primary Element), `Y` (Relay/Solenoid/Compute), `Z` (Safety/Emergency).
- **Examples:**
  - `FE-101` = Flow Primary Element (Orifice Plate / Meter)
  - `FT-101` / `FIT-101` = Flow (Indicating) Transmitter
  - `XV-101` + `ZSO-101` / `ZSC-101` + `XY-101` = On/Off Valve + Open/Closed Limit Switches + Solenoid Valve
  - `PIT-201` / `PAHH-201` = Pressure Indicating Transmitter / Pressure Alarm High-High
- **Bubble Borders:** Plain circle = Field mounted; Circle inside square with solid horizontal line = Shared display/control (DCS/SCADA main screen); Dashed horizontal line = Rear of panel / PLC-only; Hexagon = Computer/Flow Computer function!

---
---

# MODULE 2 — PLC PROGRAMMING AND ADVANCED CONTROL (SIEMENS S7-1200 / S7-1500) (PRIORITY 1)

> **Your Edge:** You already know TIA Portal and basic Ladder Logic. Proserv explicitly uses **Siemens S7-1200, S7-1500, and S7-1500R** alongside Rockwell. Moving from "basic OB1 ladder" to **modular FBs, UDTs, SCL, state machines, hardware diagnostic OBs, and fail-safe interlocks** will immediately elevate how senior engineers view you.

---

## 1. PLC CPU Architecture & Deterministic Scan Cycle

### 1.1 How a PLC Executes Code (Scan Cycle)
Unlike a PC running async event loops, a PLC operates cyclically and deterministically:
1. **Housekeeping & OS:** Watchdog timer reset, comms servicing, diagnostics.
2. **Read Physical Inputs → Process Image Input (`PII` / `%I`):** Snapshots all digital/analog input states into RAM *once* before logic starts, so an input never flips halfway through a scan!
3. **Execute User Program (`OB1` Main Cycle):** Runs top-to-bottom, left-to-right across Networks/FBs/FCs, writing results into **Process Image Output (`PIQ` / `%Q`)** (not directly to pins yet!).
4. **Write `PIQ` → Physical Outputs:** Updates all physical output cards simultaneously at end of scan.
*(Note: High-speed interrupts or immediate access `%I0.0:P` bypass PII/PIQ for time-critical events like prover detector switches!)*

**Why "Double-Coil" Bugs Happen:** Because `PIQ` is only flushed at Step 4, if two separate networks write to the same coil `Q0.0`, **the last network wins**, silently overwriting the first! Always drive each physical output in **one single place** (inside its dedicated equipment FB).

### 1.2 S7-1200 vs. S7-1500 vs. S7-1500R (Proserv Context)
- **S7-1200:** Compact, low-cost skid PLC (`1–24` I/O built-in + expansion, 1–2 PROFINET ports, no redundant CPU sync).
- **S7-1500:** Modular rack, fast sub-ms scan, local LCD diagnostic screen, built-in **OPC UA Server**, web server, large memory, multiple Ethernet/PROFINET interfaces (clean OT separation!).
- **S7-1500R/H (Redundant):** Synchronized Primary + Backup CPUs over **MRP PROFINET ring** (`R`) or optical fiber (`H`) for zero-bump changeover if one CPU fails—confirmed in Proserv metering/power projects!

---

## 2. Memory Organisation & TIA Portal Building Blocks (`OB`, `FB`, `FC`, `DB`, `UDT`)

### 2.1 Memory Areas
- **`%I` / `%Q`:** Process Image Input/Output (hardware-linked).
- **`%M` (Merker/Flags):** Global legacy flat memory—**avoid overusing `%M`!** Hard to structure, prone to address overlaps. Keep `%M` only for Clock/System memory bytes (`M0.0` FirstScan, `M1.2` 1 Hz clock).
- **Data Blocks (`DB`):** Structured, strongly typed memory (`Global DB` for shared settings/SCADA interface; `Instance DB` dedicated to a specific Function Block). Prefer **Optimized Block Access** (symbolic, faster, alignment-free) except when legacy Modbus `MB_CLIENT`/`MB_SERVER` or older HMI drivers require non-optimized absolute byte offsets!
- **UDTs (PLC Data Types):** Custom reusable templates (e.g., `UDT_Valve`, `UDT_AnalogInput`, `UDT_Pump`). Changes to the UDT automatically propagate across every DB, FB, and SCADA link!

### 2.2 `OB` vs. `FB` vs. `FC` (Top Interview Question!)

| Block | Memory? | Purpose & When to Use |
| :--- | :---: | :--- |
| **Organization Block (`OB`)** | No own static memory | **Event-driven entry points** scheduled by the CPU OS:<br>• `OB1`: Main cyclic program<br>• `OB30` (Cyclic Interrupt, e.g., `100 ms`): **PID loops (`PID_Compact`) & totalizers** (needs exact deterministic $\Delta t$!)<br>• `OB100` (Startup): Runs once on STOP→RUN transition (initialize state machines, clear latches)<br>• `OB82` / `OB86` (Diagnostic / Rack Fault): Prevents CPU STOP when a remote I/O rack or analog wire drops; flags fault alarms! |
| **Function (`FC`)** | **Stateless** (no Instance DB; only Temp stack) | Pure reusable calculations/utilities where nothing needs to be remembered between scans (e.g., `FC_ScaleAnalog`, `FC_SwapModbusFloat`, unit conversion). |
| **Function Block (`FB`)** | **Stateful** (has dedicated **Instance DB** with `Static` variables) | Reusable equipment objects that must remember timers, edge triggers, run hours, state machines, or fault latches between scans (e.g., `FB_MOV_Control`, `FB_DutyStandbyPump`, `FB_FlowCompComms`). |

- **Multi-Instance DB:** Calling `FB_Valve` *inside* `FB_StreamControl` and declaring the valve instances inside `FB_StreamControl`'s `Static` area—cleanly nests 20 valves into **one** parent DB instead of cluttering TIA Portal with 20 separate DBs!

---

## 3. Core Control Patterns (How Reliable Industrial Code Is Written)

### 3.1 Timers (`TON`, `TOF`, `TP`), Counters & Edge Detection (`R_TRIG` / `P_TRIG`)
- Always use **IEC Timers (`TON` / `TOF`)** inside FB multi-instances, never legacy S5Timers (`S5T#`).
- **`TON` (On-Delay):** Debounces noisy switches, drives alarm delays (`2 s`), valve transit-timeout alarms (`30 s`).
- **Trap to Avoid:** Reading `#myTON.Q` inside a conditional `IF` block that skips calling `#myTON(...)` on some scans freezes the timer! Always call timer blocks unconditionally every scan.
- **Edge Triggers (`R_TRIG` / `P_TRIG`):** Detect single-scan rising edges (e.g., incrementing batch counters or triggering one-shot `Auto` commands without continuously overwriting `Manual` states).

### 3.2 Permissives vs. Interlocks vs. Trips (Crucial Distinction!)
1. **Permissive (Start Condition):** Condition required *only to allow starting* (e.g., `Inlet Valve Open` or `Minimum Vessel Level OK` before starting a pump). Once running, losing a permissive doesn't necessarily stop unless it is also an interlock.
2. **Process Interlock (Operational Protection):** Stops or prevents equipment operation to avoid equipment damage (e.g., `Low Suction Pressure` stops pump; `Pump Running` interlocks `Block Valve` closed? Wait: dead-heading a pump against a closed discharge valve!).
3. **Safety Trip / ESD (Safety Protection):** Highest authority, **fail-safe (`NC`)**, often hardwired externally via safety relay/SIL logic *in addition to* PLC software monitoring. **Requires manual Operator Reset** (never auto-restart on trip recovery!).

### 3.3 Structured State Machines (Sequential Control — SCL Example)
Never build complex sequences (like a **Meter Proving Cycle** or **Pump Startup/Flush**) using sprawling `Set/Reset` ladder latches—use a clean integer **`CASE` State Machine** in **SCL (Structured Text)**:

```iecst
// Example: Metering Stream Changeover / Startup Sequence (Inside FB_StreamSeq)
#tStepTimeout(IN := (#statState <> 0) AND (#statState <> 30), PT := T#30s);
IF #tStepTimeout.Q THEN
    #statFaultCode := #statState; // Record exact step where it hung!
    #statState := 99;             // Go to Safe Fault State
END_IF;

CASE #statState OF
    0: // IDLE / ISOLATED
        #qCmdOpenInlet := FALSE;
        #qCmdOpenOutlet := FALSE;
        IF #iStartCmd AND #iPermissiveOK AND NOT #iInterlockTrip THEN
            #statState := 10;
        END_IF;

    10: // OPEN OUTLET VALVE FIRST (Avoid dead-heading / surge)
        #qCmdOpenOutlet := TRUE;
        IF #iOutlet_ZSO THEN
            #statState := 20;
        END_IF;

    20: // OPEN INLET VALVE
        #qCmdOpenInlet := TRUE;
        IF #iInlet_ZSO THEN
            #statState := 30;
        END_IF;

    30: // ONLINE / METERING ACTIVE
        IF #iStopCmd OR #iInterlockTrip THEN
            #statState := 40;
        END_IF;

    40: // CONTROLLED SHUTDOWN (Close Inlet, then Outlet)
        #qCmdOpenInlet := FALSE;
        IF #iInlet_ZSC THEN
            #qCmdOpenOutlet := FALSE;
            IF #iOutlet_ZSC THEN
                #statState := 0;
            END_IF;
        END_IF;

    99: // FAULT / SAFE HOLD
        #qCmdOpenInlet := FALSE;
        #qCmdOpenOutlet := FALSE;
        #qAlarm_SeqFault := TRUE;
        IF #iResetCmd AND NOT #iInterlockTrip THEN
            #qAlarm_SeqFault := FALSE;
            #statState := 0;
        END_IF;
ELSE
    #statState := 99;
END_CASE;
```
**Why Interviewers Love This:** One single `statState` integer tells SCADA/operators *exactly* what step the skid is in and *which step* timed out (`statFaultCode`), eliminates conflicting coils, and guarantees deterministic recovery!

### 3.4 PID Control (`PID_Compact` in `OB30`)
$$u(t) = K_p \cdot e(t) + K_i \int_0^t e(\tau)\,d\tau + K_d \frac{de(t)}{dt}$$
- **P (Proportional):** Immediate response proportional to current error. Alone leaves steady-state **offset**.
- **I (Integral):** Accumulates past error over time to eliminate steady-state offset. Too aggressive causes slow oscillations/overshoot (**Integral Windup** when valve hits 100%—always enable **Anti-Windup**!).
- **D (Derivative):** Reacts to rate of change (`de/dt`), damping overshoot. Amplifies sensor noise—often set **`0` (`PI` only)** on noisy flow/pressure loops!
- **Must Run in Cyclic Interrupt (`OB30`, e.g., `100 ms`):** `PID_Compact` needs a constant exact sample time $\Delta t$, NOT variable `OB1` scan time!
- **Bumpless Transfer (Manual ↔ Auto):** Track manual output when in `Manual` so switching to `Auto` initializes the Integral term to the current valve position without slamming the valve!

### 3.5 Motor Control, Pump Alternation & Equipment Protection
- **Duty/Standby Alternation:** Track run-hours or cycle count. Swap Duty/Standby automatically on next start cycle (or weekly runtime threshold) AND fail-over **automatically to Standby within `2–3 s`** if Duty pump trips on overload, low discharge flow, or seal leak.
- **Anti-Cycling / Minimum Run-Stop Timers:** Prevent large motors overheating from repeated rapid restarts (`Max starts/hour` protection) and add **hysteresis deadband** on level/pressure switches.
- **Valve/Motor Feedback Monitoring:** Command `Run` → expect `Run_Feedback` within `2–3 s`; Command `Open` → expect `ZSO` within `30 s` AND monitor **contradictory limit switches** (`ZSO = 1` AND `ZSC = 1` simultaneously = limit switch fault!).

---

## 4. Language Selection (`LAD`, `FBD`, `SCL`) & Fail-Safe Design
- **LAD (Ladder Logic):** Best for **discrete interlocks, motor starters, valve permissives, and E-Stop/fault chains**—electricians and commissioning engineers can trace live green power-flow instantly at 3 AM!
- **FBD (Function Block Diagram):** Great for continuous signal flow, analog conditioning, and logical gating.
- **SCL (Structured Text):** Best for **arrays, loops, `CASE` state machines, Modbus word-swapping, string/protocol parsing, and complex math**.
- **Fail-Safe Design Checklist:**
  - `NC` wiring on all trips/E-Stops.
  - Analog under-range (`< 3.6 mA` / `Raw < -4864`) and over-range (`> 21 mA`) treated as **Sensor Fault** (hold last safe state or trip per C&E, never feed `-25%` into a PID loop!).
  - Communication loss watchdog freezes or safely shuts down remote commands.
  - Outputs reset cleanly in `OB100` on power recovery—**never auto-start motors on power restoration!**

---

## 5. Module 1 & 2 Rapid Interview Q&A

1. **"Explain what happens during one PLC scan cycle, and why PID loops shouldn't live in OB1."**
   - *Model Answer:* "In a standard scan, the CPU updates housekeeping, snapshots all physical inputs into the Process Image Input (`PII`), executes `OB1` top-to-bottom writing into `PIQ`, and flushes `PIQ` to physical output modules at the end. `OB1` execution time varies depending on active logic paths and communication load. PID integration and differentiation depend on an exact constant time step $\Delta t$, so `PID_Compact` should run inside a fixed Cyclic Interrupt like `OB30` (e.g., every 100 ms)."
2. **"What is the difference between an FB and an FC in TIA Portal?"**
   - *Model Answer:* "An `FC` (Function) is stateless—it has no Instance Data Block and only temporary stack memory, making it ideal for pure math or analog scaling. An `FB` (Function Block) has a dedicated Instance Data Block containing `Static` memory that persists across scans, making it essential for motors, valves, timers, edge triggers, and state machines—and allowing multi-instance nesting inside parent FBs."
3. **"A `4–20 mA` pressure transmitter (`0–100 barg`) reads `-32768` in TIA Portal and `-25.0 barg` on the HMI. What happened?"**
   - *Model Answer:* "On Siemens analog cards, `-32768` (`16#8000`) is the wire-break / underflow fault code, meaning current dropped below `~1.18 mA` (open loop, blown fuse, disconnected terminal, or dead transmitter). Because the HMI wasn't gated on the analog fault bit, raw linear scaling mapped `0 mA` to `-25%` (`-25.0 barg`). The fix is to check the physical loop with a multimeter/calibrator and add `Raw < -4864` / `Raw > 32511` fault detection in the analog conditioning FB to flag `Sensor_Fault` and block bad PVs from control loops."
4. **"How do you wire a `4–20 mA` field instrument in an industrial panel to avoid noise and ground loops?"**
   - *Model Answer:* "Use shielded twisted pair (`S/FTP`) routed in dedicated instrument trunking separated from AC power and VFD cables (crossing at `90°` if needed). Earth the cable shield at **one end only**—on the safe-area Instrument Earth (`IE`) bar—leaving the field end isolated so ground potential differences can't drive 50 Hz circulating currents down the shield."

---

## Your Immediate Sprint Action (Tonight / Tomorrow Morning)

Before we move to **Part 4 (Module 7 Hardware + Module 6 Oil & Gas/ATEX/SIL + Module 8 OT Cybersecurity)**, lock in Modules 1 & 2 with this quick 5-minute drill (reply with your answers!):

1. **Math Drill:** A `0–250 barg` transmitter sends **`16.8 mA`** into a Siemens S7-1500 `4–20 mA` AI card. What is the **raw integer count** (`0..27648`) and what is the **pressure in barg**?
2. **Design Drill:** You have a **2-Pump Duty/Standby Water Injection Skid** (`P101`, `P102`) with a shared Suction Low-Low Pressure Switch (`PSLL-100`).
   - Should `PSLL-100` be wired `NO` or `NC`?
   - How do you structure `OB1`, `FB`, `DB`, and `OB82/OB86` in TIA Portal so the code is clean, maintainable, and doesn't crash the CPU if a remote ET 200SP rack loses power?

*(Reply with your answers + **`part 4`** whenever you're ready for Hardware, Oil & Gas / ATEX / SIL, and Networking / Cybersecurity!)*
