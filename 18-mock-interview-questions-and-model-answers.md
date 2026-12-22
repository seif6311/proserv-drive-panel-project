# Mock Interview Questions & 9.5/10 Model Answers (Proserv Cumbernauld)

> **How to Rehearse:** Read the question aloud, pause, speak your answer in **60–90 seconds**, then check against the model answer. Focus on **clear structure, safety-first thinking, and exact terminology**—not memorizing word-for-word!

---

## Q1 (Behavioural / Motivation): Background & Why Proserv Cumbernauld?
**Question:** *"Walk me through your background so far, and tell me why you're looking to move from water and wastewater automation into a Graduate Automation & Controls role here at Proserv in Cumbernauld?"*

**9.5/10 Model Answer:**
> *"I have about a year of professional experience in industrial automation, primarily working on water and wastewater treatment systems and water-hammer surge protection. Day to day, that's involved reading P&IDs and electrical control panel drawings, working with Siemens PLCs in TIA Portal and HMI configuration, and coordinating closely with automation contractors and engineering teams on project delivery.*
>
> *Alongside my main role, I've also been building an Industrial IoT remote monitoring solution—taking live data from a Siemens PLC and HMI, bridging it through Node-RED over MQTT into InfluxDB, and visualising trends in Grafana.*
>
> *The reason I'm applying to Proserv in Cumbernauld is twofold. First, my current role has included a mix of non-technical project tasks, and I want to commit fully to deep, hands-on controls and systems engineering. Second, Proserv's Cumbernauld site sits right at the intersection I enjoy most: integrating electronic hardware, PLCs, and flow computers with SCADA software—whether that's fiscal metering skids or newer work like Synaptec's DES interrogator technology.*
>
> *Water and surge protection gave me a solid grounding in `4–20 mA` instrumentation, PLC interlocks, and protecting pipelines from pressure transients—and rotating through Proserv's Projects, Hardware, and Service departments is the exact step-up I want so I can learn custody transfer metering, ATEX/SIL rigor, and onshore/offshore commissioning."*

---

## Q2 (Technical — Metering & Architecture): Why Flow Computers vs. PLC?
**Question:** *"Suppose we're building a two-stream gas metering control panel here in Cumbernauld with a Siemens S7-1500 PLC, an Emerson S600+ flow computer on each stream, and an Ignition SCADA workstation. Why wouldn't we just do the flow calculations inside the S7-1500 PLC—and how do the flow computer, PLC, and SCADA split responsibilities?"*

**9.5/10 Model Answer:**
> *"Custody transfer is effectively the legal cash register where hydrocarbon ownership changes hands, and fiscal metering underpins statutory taxes and royalties—targeting around `±1.0%` uncertainty on gas (and typically `±0.25%` on liquids). A standard S7-1500 PLC is built for deterministic logic, not audited thermodynamic equations, so dedicated flow computers like the Emerson S600+ or ABB Flow-X handle real-time AGA 8 compressibility, ISO 5167 or ultrasonic calculations, P/T/Gas Chromatograph composition compensation, ISO 6551 dual-pulse checking, tamper-evident audit trails, and non-resettable totals.*
>
> *Meanwhile, the S7-1500 owns deterministic skid control—stream-switching MOVs, auto-sampler pacing, and hardwired interlocks. Ignition SCADA then polls both over Modbus TCP or OPC UA to give operators ISA-101 HMI mimics, prioritized alarms, SQL historical trending, Gas Day reports, and online calculation verification like Proserv's Valid8™."*

---

## Q3 (Technical — Comms & Troubleshooting): Dead RS-485 GC & `1.4e-42` Modbus Float
**Question:** *"On that same skid, our S7-1500 reads from the S600+ over Modbus TCP, and a Gas Chromatograph 200 m away sits on a 2-wire RS-485 Modbus RTU link. An operator calls saying: (1) the GC isn't updating at all, and (2) the S600+ mass flow on SCADA shows `1.4 × 10^-42` even though the S600+ front display reads `125.5 kg/h`. How do you diagnose both safely?"*

**9.5/10 Model Answer:**
> *"Starting with the `1.4 × 10^-42` reading while the S600+ screen shows `125.5 kg/h`: that's a classic **Modbus 32-bit floating-point word-order (`ABCD` vs `CDAB`) mismatch** or a **1-register off-by-one shift** (`40001` vs `40000`). Because Modbus registers are only 16 bits wide, a 32-bit IEEE 754 float spans two consecutive registers, and Modbus doesn't standardize word order across vendors. So the S600+ is healthy—the PLC or SCADA driver is just combining the words backward. Without touching live flow, I'd check the raw 16-bit HEX values in a read-only TIA Watch Table or Modbus Poll, verify against the ICD register map, and fix the `CDAB` word swap in SCL or the SCADA driver.*
>
> *For the RS-485 Gas Chromatograph timeout, I'd isolate bottom-up from Layer 1 without rebooting live gear:*
> 1. *Check TX/RX LEDs on the panel master and GC.*
> 2. *Confirm baud/parity/stop-bits (`e.g. 19200-8-E-1`), Slave ID, and verify only **one** RS-485 Master is polling that trunk.*
> 3. *Check the RS-485 physical layer: verify `D+/D-` aren't swapped (idle DC `> +0.2 V`), confirm the 3rd `0 V` signal common is wired, and under PTW measure de-energized trunk resistance across `D+/D-` to confirm two `120 Ω` terminators (`~60 Ω`) at the physical ends only.*
> 4. *Test the GC directly with a laptop USB-to-RS485 converter and Modbus Poll to separate cable vs device faults."*

---

## Q4 (Technical — ATEX Zone 1 + Siemens PLC Wire Break): Hardware & Software Safety
**Question:** *"A `4–20 mA` pressure transmitter (`0–100 barg`) sits in an ATEX Zone 1 hazardous area wired back to a Siemens S7-1500 panel in the safe-area control room. What hardware goes between them, and how do you handle a wire break safely in your PLC logic?"*

**9.5/10 Model Answer:**
> *"On the hardware side, because the transmitter sits in **ATEX Zone 1**, we fit an **Intrinsically Safe (IS) Galvanic Isolator** (or Zener barrier with `< 1 Ω` IS Earth) in the safe-area panel—HART-transparent if carrying HART diagnostics—segregate the **blue IS cables** at least `50 mm` from non-IS wiring, and verify the **entity parameters** ($U_o \le U_i$, $I_o \le I_i$, $P_o \le P_i$, $C_o \ge C_i + C_{\text{cable}}$, $L_o \ge L_i + L_{\text{cable}}$) plus Gas Group and Temp Class (e.g., `IIC T4`).*
>
> *On the S7-1500 software side, a broken wire drops current to `0 mA`. Below `~1.18 mA`, Siemens AI cards report hardware fault code **`-32768` (`16#8000`)** and trigger **`OB82`**. In my analog scaling FB, I check NAMUR NE43 fault limits (`< 3.6 mA` / `Raw < -691`, or `> 21 mA` / `Raw > 29376`) with a short debounce timer, raise a `Sensor_Fault` alarm on SCADA, and block linear scaling so the PLC never feeds `-25 barg` into a PID loop—instead forcing safe hold or tripping per the Cause & Effect matrix. Any SIL-rated safety trip stays on an independent ESD loop."*

---

## Q5 (Service, OT Cybersecurity & Legacy Upgrades): Win7 OPC DA + Remote Access
**Question:** *"A customer runs an aging Windows 7 SCADA PC with classic OPC DA talking to flow computers. IT wants to turn on Windows Auto-Update and install standard corporate antivirus, AND they want remote support from Aberdeen. What do you advise, and how do you upgrade or secure it without shutting down production?"*

**9.5/10 Model Answer:**
> *"First, I'd advise strongly **against** enabling Windows Auto-Update or standard corporate AV on a live metering SCADA PC. In OT, **Safety and Availability come before Confidentiality**—an unplanned reboot drops operator visibility and trending, corporate AV scans can spike CPU or lock historian databases, and untested Windows patches notoriously break legacy OPC DA/DCOM permissions or older flow-computer drivers.*
>
> *For securing and upgrading it without stopping production, I'd follow **IEC 62443** zones-and-conduits and Proserv's live-cutover discipline:*
> 1. *First, take a **verified bare-metal disk image** of the Win7 PC plus full PLC and flow computer backups (cloning a failing HDD to an industrial SSD if needed).*
> 2. *Surround the unpatchable Win7 box with compensating controls: place it behind an **industrial firewall** blocking SMB/RDP/internet and allowing only exact device ports (`502`/`4840`), lock/disable USB ports, and use **application whitelisting** instead of heavy cloud AV.*
> 3. *For **remote access from Aberdeen**, never expose RDP directly—terminate **MFA VPN** onto an **IDMZ jump host** (`Purdue Level 3.5`) with session logging and customer approval.*
> 4. *To **upgrade** to modern Ignition/WinCC/OPC UA with zero downtime, build and FAT the new server offline, use parallel TCP sockets (or a Moxa serial-to-TCP gateway if RS-485 is single-master), **shadow-run** the new SCADA read-only alongside Win7 for 48–72 hours to verify every Gas Day total and Valid8™ check, then cut over under MOC while keeping the Win7 PC intact nearby as an instant physical rollback."*

---

## Q6 (Bonus — Commissioning): FAT vs. SAT & Loop Checks
**Question:** *"What is the difference between FAT and SAT, and what happens during a 5-point loop check?"*

**9.5/10 Model Answer:**
> *"FAT (Factory Acceptance Test) happens in the workshop in Cumbernauld before shipping, using simulators to prove 100% panel wiring, I/O mapping, Cause & Effect logic, SCADA alarms, Valid8™ checks, and redundancy failover. SAT (Site Acceptance Test) happens on-site or offshore after installation to prove what FAT cannot simulate: real field cable lengths and EMI, live valve stroke mechanics, live hydrocarbon proving, and live integration with the client's platform DCS and firewalls.*
>
> *During a 5-point loop check under Permit-to-Work, we inject or apply `0%, 25%, 50%, 75%, and 100%` (`4, 8, 12, 16, 20 mA`) from the field transmitter terminals, confirm exact engineering readings and `HI/LO` alarms over radio on PLC and SCADA—plus `< 3.6 mA` wire-break fault—and mark any wiring discrepancies in red ink (redlines) for As-Built updates."*

---

## Q7 (Bonus — Siemens PLC): Scan Cycle, `FB` vs `FC`, and `OB30`/`OB86`
**Question:** *"Explain the PLC scan cycle, the difference between an FB and an FC, and why you'd use OB30 or OB86."*

**9.5/10 Model Answer:**
> *"In one scan cycle, the CPU runs housekeeping, snapshots all physical inputs into Process Image Input (`PII`), executes `OB1` top-to-bottom writing into `PIQ`, and flushes `PIQ` to physical outputs at the end—which is why writing the same output coil twice causes the last network to overwrite the first.*
>
> *An `FC` is stateless (no Instance DB, temp memory only), ideal for pure math like analog scaling. An `FB` has a dedicated Instance DB storing `Static` memory across scans, ideal for motors, valves, timers, and `CASE` state machines. I run PID loops and totalizers inside a fixed cyclic interrupt like `OB30` (`e.g. 100 ms`) so $\Delta t$ stays constant rather than varying with `OB1` scan time, and I load diagnostic OBs like `OB82` and `OB86` so a wire break or dropped ET 200SP remote rack raises an alarm and fails outputs safe instead of leaving logic blind."*

---

## Q8 (Bonus — Protocols): OPC UA vs. OPC DA & `4–20 mA` vs `0–10 V`
**Question:** *"Why is OPC UA replacing OPC DA, and why do field instruments use `4–20 mA` instead of `0–10 V`?"*

**9.5/10 Model Answer:**
> *"Classic OPC DA runs on Windows COM/DCOM using dynamic RPC ports that break across firewalls and NAT and lack native encryption. OPC UA (IEC 62541) is cross-platform—running even embedded inside S7-1500 CPUs—uses one firewall-friendly TCP port (`4840`) with X.509 certificates and AES encryption, and exposes object-oriented node models with report-by-exception subscriptions carrying timestamps and quality codes.*
>
> *For field wiring, `4–20 mA` beats `0–10 V` because current is identical throughout a series loop (no cable voltage-drop error), the `4 mA` live zero both powers 2-wire transmitters and lets us separate a `0%` reading from a broken wire (`< 3.6 mA` / `-32768`), and low-impedance `250 Ω` current loops reject noise much better."*
