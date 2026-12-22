# Module 5 — Metering Systems and Oil & Gas Instrumentation (Priority 1)

> **Why Module 5 Is Critical for Proserv:** Proserv's Cumbernauld facility is the company's **Global Measurement Centre of Excellence** (30+ years heritage, 200+ delivered metering control systems). Understanding how hydrocarbon metering differs from ordinary industrial flow measurement—and how flow computers, instruments, PLCs, Proserv **Valid8™**, and SCADA work together—is one of the single biggest differentiators in this interview.

---

## 1. What Industrial Metering Means & Why Accuracy Matters in Energy

In water/wastewater plants, a flowmeter typically measures volume within `±0.5% to ±2%` to pace chemical dosing, balance pump stations, or report approximate plant throughput.

In oil & gas, **metering** splits into three commercial/regulatory tiers:

| Tier | Purpose | Typical Uncertainty Target (UK / Global Practice) | Commercial Consequence |
| :--- | :--- | :--- | :--- |
| **Process / Utility Metering** | Operational control, cooling water, flare monitoring, equipment protection | `±1% to ±5%` | Operational visibility; minor efficiency impact |
| **Allocation Metering** | Sharing commingled production from multiple tie-back fields/owners sharing one pipeline or FPSO | `±1% to ±5%` (subsea MPFM often `±5%–10%`) | Determines how revenue is split between joint-venture partners |
| **Fiscal / Custody Transfer Metering** | The **"cash register"** at legal/tax boundaries (export pipeline, tanker loading, sales gas terminal, UK NSTA tax point) | **Liquid: `±0.25%` mass/volume** (often tighter); **Gas: `±1.0%` mass/energy** (or tighter by contract/UK NSTA) | **Direct financial & tax liability.** On a 100,000 bbl/day terminal at \$80/bbl, a **0.25% bias = \$200,000/day** (\$73M/year)! |

**Custody Transfer vs. Fiscal Metering (Subtle Distinction):**
- **Custody Transfer:** Commercial handover of product ownership between two parties (e.g., Producer → Pipeline Operator, or Terminal → Tanker).
- **Fiscal Metering:** Measurement used for **government royalties, taxation, and statutory reporting** (e.g., regulated in the UK by the North Sea Transition Authority — NSTA). In practice, many export skids serve **both** roles simultaneously.

---

## 2. Process Flow Measurement vs. Custody Transfer Metering (Key Differences)

| Feature | Conventional Water/Process Flow Loop | Hydrocarbon Custody Transfer Metering Skid |
| :--- | :--- | :--- |
| **Primary Calculation Device** | Standard PLC (linear scaling of `4–20 mA`) | Dedicated **Flow Computer** (e.g., ABB Flow-X, Emerson S600+/FB, Krohne Summit 8800, OMNI) running audited equations (ISO 5167, AGA 8, API MPMS) |
| **Fluid Behaviour** | Near-incompressible water at roughly constant density | **Compressible gas** (density swings sharply with $P, T, Z$, composition) or **volatile liquids** requiring thermal expansion ($C_{TL}$) & compressibility ($C_{PL}$) correction |
| **Signal Integrity** | Single `4–20 mA` or single pulse | **Dual-pulse A/B** phase-shifted signals (**ISO 6551 Level A/B**), smart digital HART/Modbus, or dual-redundant `P`/`T` transmitters |
| **Calibration / Verification** | Annual bench check or magmeter verification | **Live Meter Proving** (ball/piston/compact prover or master meter) calculating real-time **Meter Factor ($MF$)** + regular Gas Chromatograph (GC) updates |
| **Audit Trail & Security** | Standard PLC change log | **Tamper-evident audit trails**, frozen/protected fiscal parameters, event/alarm logs, non-resettable lifetime totalizers, and independent verification (e.g., Proserv **Valid8™**) |
| **Role of the PLC** | Owns flow totalization & control | **Does NOT own fiscal totals!** PLC handles stream switching valves, prover sequencing, sampler pacing, pump control, and hardwired interlocks |

---

## 3. Flow Measurement Principles (Selection, Physics, Pros & Cons)

### 3.1 Differential Pressure (DP) Flowmeters (Orifice Plate, Venturi, V-Cone)
- **Operating Principle:** Based on **Bernoulli's equation** and continuity. Fluid passes through a precision constriction (most commonly a sharp-edged concentric **orifice plate**), accelerating velocity and dropping static pressure. Differential pressure $\Delta P = P_1 - P_2$ is measured across flange/D-and-D/2 taps.
- **Core Equation (Simplified):**
  $$Q_m \propto C_d \cdot \varepsilon \cdot d^2 \sqrt{\rho \cdot \Delta P}$$
  where $C_d$ = discharge coefficient, $\varepsilon$ = expansibility factor (1.0 for liquids), $d$ = bore diameter, $\rho$ = fluid density at line conditions, and $\Delta P$ = differential pressure.
  - **Crucial Scaling Consequence:** Flow is proportional to the **square root of $\Delta P$** ($Q \propto \sqrt{\Delta P}$). At 25% flow, $\Delta P$ drops to **6.25%** of full scale! Therefore, a single DP transmitter has poor turndown (~`3:1` to `4:1`), which is why fiscal orifice skids use **stacked Dual-Range DP transmitters** (Low-range e.g. `0–50 mbar` + High-range e.g. `0–500 mbar`).
- **Standard:** **ISO 5167** (Parts 1–4) specifies geometry, upstream/downstream straight pipe lengths (often 10D–40D or flow conditioners), and exact iterative $C_d$ calculation.
- **Pros:** No moving parts, rugged at extreme $P/T$, standard ISO 5167 calibration-free geometry if manufactured to spec. **Cons:** Permanent pressure loss, limited turndown, plate wear/buckling/ice/hydrate buildup ruins accuracy, impulse lines can plug or freeze.

### 3.2 Coriolis Mass Flowmeters
- **Operating Principle:** Fluid flows through vibrating twin U-tubes or straight tubes driven at their resonant frequency. Moving mass causes **Coriolis forces** that twist the tubes slightly out of phase between inlet and outlet sensors:
  - **Phase shift ($\Delta t$)** between inlet and outlet pickoffs $\propto$ **Mass Flow Rate ($\dot{m}$)** directly!
  - **Resonant frequency ($f$)** of the tubes $\propto 1 / \sqrt{\text{total mass}}$ $\rightarrow$ directly measures **Fluid Density ($\rho$)**!
- **Why Industry Loves Coriolis:** Measures **true mass directly** without needing external density or P/T compensation to get mass (though $P/T$ are still monitored for tube pressure effect compensation and standard volume conversion!). High accuracy (`±0.10%` liquid, `±0.35%–0.5%` gas), no straight-pipe run requirements, bi-directional.
- **Cons:** High cost & heavy/bulky above `6"–12"`, sensitive to **entrained gas** in liquids (two-phase flow damps tube vibration and corrupts density), zero-stability drift if piping stress exists.

### 3.3 Ultrasonic Flowmeters (USM — Multipath Fiscal Type)
- **Operating Principle (Transit-Time):** Ultrasonic transducers mounted at an angle $\theta$ across the pipe fire pulses **with** ($t_{\text{down}}$) and **against** ($t_{\text{up}}$) the flow:
  $$t_{\text{down}} = \frac{L}{c + v\cos\theta}, \qquad t_{\text{up}} = \frac{L}{c - v\cos\theta} \implies v = \frac{L}{2\cos\theta}\left(\frac{1}{t_{\text{down}}} - \frac{1}{t_{\text{up}}}\right)$$
  Notice that the speed of sound $c$ cancels out—AND measuring $c$ itself provides a diagnostic cross-check against theoretical gas composition speed of sound!
- **Fiscal Design:** Uses **4 to 8+ acoustic chordal paths** at different pipe heights to integrate velocity profile across turbulent/swirl regimes (**AGA 9** for gas, **API MPMS Ch. 5.8** for liquid).
- **Pros:** Zero pressure drop, huge turndown (`50:1` to `100:1`), no moving parts, handles large pipelines (`12"–48"`), rich internal diagnostics (gain, SNR, speed-of-sound footprint). **Cons:** Sensitive to swirl/dirty wet gas/liquid droplets on transducers, high upfront cost, requires flow conditioner/straight runs.

### 3.4 Turbine Flowmeters (Liquid & Gas)
- **Operating Principle:** Flowing fluid spins a precision multi-bladed rotor at angular velocity $\omega \propto v$. Magnetic/RF **pickup coils** count blade passages, generating a frequency/pulse train ($f = K \cdot Q_{\text{actual}}$).
- **Key Parameter:** **$K$-factor** (pulses per unit volume, e.g., `1250.4 pulses/m³`), linearised via curve or adjusted during proving by a **Meter Factor ($MF$)**.
- **Pros:** High repeatability (`±0.02%` for liquid custody transfer), fast dynamic response, proven API MPMS Ch. 5.3 track record. **Cons:** Moving bearings wear (requiring upstream strainers and frequent proving), damaged by slugging/overspeed/water hammer, sensitive to viscosity changes.

### 3.5 Electromagnetic (Magmeter) & Vortex Flowmeters (Process & Utility Context)
- **Electromagnetic (Faraday's Law $E = k \cdot B \cdot D \cdot v$):** What you used in **water/wastewater**! Zero pressure drop, handles slurries/dirty water. **CRITICAL INTERVIEW POINT:** *Magmeters CANNOT measure hydrocarbons (crude oil, refined fuels, natural gas) because hydrocarbons are electrically non-conductive!* They are used on oil platforms **only for produced water, seawater injection, or firewater**.
- **Vortex Shedding:** A bluff body sheds alternating **von Kármán vortices** at frequency $f = St \cdot v / d$ (Strouhal number $St$). Good for **steam, utility gas, and clean liquids** in process service (no moving parts), rarely used for primary fiscal oil/gas custody transfer due to low-flow cutoff and Reynolds-number limits.

---

## 4. Gas vs. Liquid Metering: Compensation, Equations & Composition

### 4.1 Why Uncompensated Volume Is Meaningless in Hydrocarbons
- **Gases:** Ideal gas law adjusted with **Compressibility Factor ($Z$)** (calculated via **AGA 8** or **ISO 12213 / GERG-2008** from live Pressure $P$, Temperature $T$, and Gas Chromatograph molar composition: $C_1, C_2, C_3, N_2, CO_2$, etc.):
  $$Q_{\text{std}} = Q_{\text{actual}} \cdot \frac{P_{\text{line}}}{P_{\text{base}}} \cdot \frac{T_{\text{base}}}{T_{\text{line}}} \cdot \frac{Z_{\text{base}}}{Z_{\text{line}}}$$
  *(All $P$ and $T$ MUST be in **absolute units**: bara/psia and Kelvin/Rankine!)*
  - **Energy Flow (Sales Gas):** Gas is often billed in Energy (`MJ` or `MMBtu`): $Q_{\text{energy}} = Q_{\text{std}} \times \text{Calorific Value (CV from GC)}$.
- **Liquids:** Crude oil expands when heated and compresses slightly under high pressure. Flow computers convert gross observed volume at line conditions to **Net Standard Volume (NSV)** at `15 °C` (`60 °F`) and `1.01325 bara`:
  $$\text{NSV} = \text{Indicated Volume} \times MF \times C_{TL} \times C_{PL} \times (1 - \text{BS\&W})$$
  - **$MF$**: Meter Factor from proving.
  - **$C_{TL}$**: Correction for Temperature on Liquid (via **API MPMS Ch. 11.1 / ASTM D1250** tables using live temperature and base density).
  - **$C_{PL}$**: Correction for Pressure on Liquid (compressibility $F$ factor).
  - **$\text{BS\&W}$**: Basic Sediment & Water (water cut analyzer / lab sample subtracted so you don't sell water at crude oil prices!).

---

## 5. Flow Computers, Dual-Pulse Security & Metering Skid Architecture

### 5.1 What a Flow Computer Does Internally
Examples confirmed in Proserv projects: **ABB Flow-X**, **Emerson S600/S600+**, **Emerson FB-series**, **Krohne Summit 8800**, **OMNI 3000/6000/7000**, **Solartron ISA SFC 3000**.
1. **High-Speed Deterministic Acquisition:** Reads `4–20 mA` / **HART** (for digital $P$, $T$, $\Delta P$ without ADC conversion loss!), **high-frequency dual pulses** (kHz), **densitometer frequency**, and **Gas Chromatograph (Modbus)** composition.
2. **Real-Time Audited Calculations:** Executes ISO 5167 / AGA 8 / AGA 9 / API MPMS every `100–500 ms`, maintaining **non-resettable cumulative mass, gross/net volume, energy, batch, and daily totals**.
3. **Proving & Auto-Calibration Control:** Interfaces with prover loop switches and computes $MF$ repeatability checks.
4. **Security & Audit Trail:** Hardware calibration lock switch + password levels; records every constant change (`Old Value → New Value → User → Timestamp`), alarm, and power-fail event.

### 5.2 Dual-Pulse Fidelity (ISO 6551 / API MPMS Ch. 5.5)
A single pulse wire can lose pulses (noise, loose terminal) or gain phantom pulses (EMI spikes), silently corrupting revenue.
- **Level A / Level B Pulse Security:** The meter sends **two pulse trains (`Channel A` and `Channel B`) phase-shifted by 90° (or 180°)**. The flow computer monitors both channels continuously:
  - Compares pulse counts within a strict discrepancy window (`e.g. ±1–2 pulses`) and verifies valid quadrature phase transitions.
  - If one wire breaks or EMI induces spikes on one channel, the flow computer triggers a **Dual-Pulse Alarm** (and on Level A, can switch seamlessly to the healthy channel while logging the discrepancy).

### 5.3 Typical Multi-Stream Fiscal Metering Control System Architecture

```
 FIELD SKID (Hazardous Area: Zone 1)               SAFE CONTROL ROOM / CABINET (Proserv Build)
 ┌─────────────────────────────────┐              ┌─────────────────────────────────────────┐
 │ Stream 1 (Duty):                │  IS Barriers │ Flow Computer 1 (e.g. ABB Flow-X)       │
 │  • Ultrasonic / Turbine / Cor.  ├──(Dual Pulse)┼─> Ch A/B High-Speed Inputs              │
 │  • Dual PT, TT, DPT (HART)      ├──(4-20mA+HRT)┼─> Analog/HART Inputs                    │
 │ Stream 2 (Duty/Check)           │              │ Flow Computer 2 ...                     │
 │  • + Prover Loop & 4-Way Valve  │              └──────────┬──────────────────┬───────────┘
 │  • + Auto Sampler & GC          │                         │ Modbus TCP /     │
 └──────────────┬──────────────────┘                         │ OPC UA           │
                │ Hardwired 24VDC / PROFINET                 ▼                  ▼
                │ (Valves, ZSO/ZSC, Prover Switches) ┌──────────────┐   ┌───────────────────┐
                └───────────────────────────────────>│ Metering PLC │   │ Supervisory SCADA │
                                                     │ (S7-1500 /   │◄─►│ (Ignition /       │
                                                     │ ControlLogix)│   │ eXLerate / TIACS) │
                                                     └──────┬───────┘   │ + Proserv Valid8™ │
                                                            │           │ + Dynamic Uncert. │
                                                            ▼           └─────────┬─────────┘
                                                     [Client DCS / Historian] ◄───┘
```

**Division of Responsibilities (Crucial Interview Answer!):**
- **Flow Computer:** Fiscal math, dual-pulse counting, $P/T/Z$ compensation, proving math, fiscal batch/daily logs, audit trail.
- **Metering PLC (e.g., S7-1500):** Stream switching (opening/closing MOVs based on flow rate to keep meters in linear range), prover 4-way diverter valve sequencing & permissive interlocks, proportional-to-flow **automatic sampler** pacing, strainer DP alarms, pump control, hardwired ESD interface.
- **SCADA + Proserv Valid8™:** Operator HMI, batch tickets/reports, alarm management, historian, **Valid8™** reading raw $P, T, \Delta P, \rho$, composition from flow computers to run **independent real-time check calculations** and flag drift/config errors automatically, plus **Dynamic Uncertainty** monitoring.

---

## 6. Meter Proving, Calibration & Measurement Uncertainty

### 6.1 Calibration vs. Verification vs. Proving
- **Calibration (Lab/Dry):** Removing an instrument (or testing a `PT`/`TT` with a deadweight tester / dry-block calibrator) against a traceable reference standard (UKAS/NIST) and adjusting zero/span.
- **Verification:** Checking without adjusting (e.g., running **Valid8™** to verify flow computer math, or checking an orifice plate bore/flatness).
- **Meter Proving (In-Situ Live Calibration):** Flowing the **actual live hydrocarbon** at operating $P, T, \mu$ sequentially through the **Duty Meter** and a high-precision **Prover** (Bidirectional Pipe Prover, Small-Volume Compact Prover, or Master Meter).
  - **How a Pipe Prover Works:** A precision-machined pipe loop of certified calibrated **Base Prover Volume ($BPV$)** between two optical/mechanical **detector switches**. A snug elastomeric sphere (pig) travels with the fluid; as it trips Switch 1 and Switch 2, gated electronics count exact meter pulses (**Double Chronometry** for compact provers achieves sub-pulse fractional timing accuracy!).
  - **Meter Factor Calculation:**
    $$MF = \frac{\text{Corrected Prover Volume at Base Conditions}}{\text{Corrected Meter Indicated Volume}}$$
  - **Repeatability Rule:** Typically **5 consecutive runs** must agree within **`0.05%` (`5 parts in 10,000`)** (or `0.02%` depending on API MPMS Ch. 4/client spec) before the flow computer accepts the new $MF$!

### 6.2 Measurement Uncertainty, Accuracy & Repeatability
- **Accuracy (Bias / Systematic Error):** How close the mean measurement is to the true physical value (corrected by calibration/$MF$).
- **Repeatability (Precision / Random Error):** How tightly repeated readings cluster under identical conditions. *A turbine meter can have poor accuracy if its bearings drag, yet high repeatability—meaning proving ($MF$) can still correct it! A meter with poor repeatability CANNOT be proven reliably.*
- **Combined Uncertainty (GUM / ISO 5168):** Root-sum-of-squares (RSS) of independent component uncertainties ($u_{\text{meter}}, u_{PT}, u_{TT}, u_{\text{dens}}, u_{\text{FC}}$):
  $$u_c = \sqrt{\sum_{i} \left(S_i \cdot u_i\right)^2}$$
  where $S_i$ is the sensitivity coefficient (e.g., for DP orifice $Q \propto \Delta P^{0.5}$, a `1%` error in $\Delta P$ causes `0.5%` error in flow: $S_{\Delta P} = 0.5$!). Multiplying $u_c$ by coverage factor $k=2$ gives **95% confidence expanded uncertainty ($U_{95}$)**.
  - **Proserv's Dynamic Uncertainty** calculates this continuously online as flow rate drops (where $\Delta P$ transmitter error explodes at low flow!).

---

## 7. Sampling Systems (Proserv Core Business!)

Even the world's best flowmeter cannot tell you **BS&W (water content)**, **API gravity/density**, **$\text{H}_2\text{S}$**, or exact **C1–C6+ composition** without a **representative sample**.
- **Automatic Flow-Proportional Sampling:** Rather than grabbing one spot sample (which misses slugs of water), a **PLC or flow computer paces a fast-loop grab sampler** (e.g., `1 grab of 1 mL every X m³`) into a heated/mixed **Constant Pressure Sample Receiver** so light ends don't flash off.
- **Closed-Loop & Subsea Sampling (Proserv SSC):** Proserv engineers closed-loop sampling benches and PED/DOT-certified **Subsea Sampling Cylinders (SSC)** so operators safely transport pressurized toxic ($\text{H}_2\text{S}/\text{CO}_2$) samples to labs without surface decanting—and use subsea samples to calibrate **Subsea Multiphase Flow Meters (MPFMs)**!

---

## 8. Metering Common Mistakes, Troubleshooting & Interview Q&A

### Common Engineering Mistakes
1. **Using gauge pressure (`barg`) in AGA 8 / Ideal Gas equations instead of absolute (`bara = barg + 1.01325`)** — causes ~`+100%` error at low pressures!
2. **Putting fiscal totalizers inside a PLC** instead of reading the flow computer's protected totalizers (PLC scan jitter and power loss lose pulses; violates NSTA/API audit rules).
3. **Ignoring low-flow cutoff on DP meters** — tiny zero-drift (`0.1 mbar`) integrates fake flow all night when block valves are shut!
4. **Polling flow computer `4–20 mA` instead of HART/Modbus** for fiscal `P/T` — adds unnecessary DAC+ADC error (`±0.1%`).

### High-Value Metering Interview Questions & Model Answers
- **Q1: "Why does custody transfer metering use dedicated flow computers instead of doing the math in a Siemens S7-1500 PLC?"**
  - *Model Answer:* "A standard PLC is built for deterministic logic and sequencing, not audited thermodynamic math or microsecond dual-pulse fidelity. Dedicated flow computers—like ABB Flow-X or Emerson S600+—run certified, tamper-protected algorithms (ISO 5167, AGA 8, API MPMS), support ISO 6551 dual-pulse security, store non-resettable audit trails and event logs, execute prover double-chronometry, and meet strict regulatory/contractual uncertainty standards. In Proserv-style architectures, the PLC handles valve sequencing, stream switching, and interlocks, while the flow computer owns the fiscal calculation and SCADA/Valid8™ supervises and verifies it."
- **Q2: "Why can't we just use the electromagnetic flowmeters from water treatment on a crude oil export skid?"**
  - *Model Answer:* "Magmeters rely on Faraday's Law of Electromagnetic Induction, which requires a conductive fluid (typically $> 5\ \mu\text{S/cm}$). Hydrocarbons like crude oil, condensate, and natural gas are electrical insulators, so zero voltage is induced. In oil & gas, magmeters are limited to produced water or seawater injection; hydrocarbon fiscal skids use Coriolis, multipath ultrasonic, turbine, or ISO 5167 orifice meters."
- **Q3: "What is meter proving, and what makes a meter 'unprovable'?"**
  - *Model Answer:* "Proving is live in-situ calibration of a duty flowmeter against a certified reference volume—such as a bidirectional sphere prover or compact prover—under actual operating fluid, pressure, temperature, and viscosity. From 5 consecutive runs, we compute a Meter Factor ($MF$). A meter must have tight repeatability (typically $\le 0.05\%$ spread across 5 runs). If a meter has worn bearings, entrained gas, or valve bypass leakage causing random scatter, it fails repeatability and cannot be validly proven."

---
---

# Module 3 — SCADA, HMI and Industrial Visualisation (Priority 1)

> **Why Module 3 Is Crucial:** The job description explicitly states: *"interfaces between SCADA software and electronic hardware"*, *"user interface development"*, and *"security software updates / advising customers / troubleshooting bugs"*. Proserv Cumbernauld integrates **Inductive Automation Ignition**, **ABB/Spirit IT eXLerate**, **AVEVA PlantSCADA (Citect) / Wonderware**, **Siemens WinCC**, **Rockwell FactoryTalk View**, and **Proserv TIACS**.

---

## 1. PLC vs. RTU vs. DCS vs. SCADA vs. HMI (Know This Cold!)

| System | Primary Role | Where It Lives | Typical Characteristics |
| :--- | :--- | :--- | :--- |
| **PLC** (Programmable Logic Controller) | High-speed deterministic discrete & skid control (`1–50 ms` scan) | Local control panel (e.g., S7-1500 on a metering skid) | Modular I/O, ladder/FBD/SCL, runs autonomously if SCADA dies |
| **RTU** (Remote Terminal Unit) | Autonomous remote telemetry & control over unreliable WANs | Remote wellhead, pipeline block valve, buoy | Low power (solar/battery), store-and-forward timestamped buffers, DNP3/IEC-104/Modbus, wide `-40..+70 °C` rating |
| **HMI** (Human Machine Interface) | **Local** operator window dedicated to *one* machine or skid | Panel door touchscreen (e.g., Siemens Comfort/Unified Panel) | Directly talks to local PLC; limited or local-only historian; no multi-site enterprise supervision |
| **SCADA** (Supervisory Control & Data Acquisition) | **Centralized supervisory layer** aggregating *many* PLCs, RTUs, flow computers, and analyzers | Control room servers + operator client workstations (e.g., Ignition, eXLerate, WinCC, TIACS) | Multi-driver comms (OPC UA, Modbus), centralized alarm management, long-term historian, batch/fiscal reporting, redundancy, remote web/thin clients |
| **DCS** (Distributed Control System) | Plant-wide integrated continuous process control (thousands of analog/PID loops) | Main offshore platform / refinery control room (DeltaV, 800xA, Experion, PCS 7) | Single unified engineering database for controllers + HMI + alarms + faceplates; tight controller redundancy; **Proserv skids/MCS often hand data upward to the client's DCS via MDIS/OPC UA/Modbus!** |

---

## 2. SCADA System Architecture & Core Subsystems

```
                         [Enterprise / Shore / AEGIS / Corporate Historian]
                                        ▲ (Read-only DMZ / OPC UA / MQTT)
 ───────────────────────────────────────┼───────────────────────────────────── LEVEL 3 / DMZ
 ┌──────────────────────────────────────▼────────────────────────────────────┐
 │           REDUNDANT SCADA SERVERS (Primary + Hot-Standby Backup)          │
 │  • I/O Drivers / OPC UA Client     • Tag Database (Real-time memory)      │
 │  • Alarm & Event Engine            • Historian Engine (SQL / Time-Series) │
 │  • Reporting & Valid8™ Engine      • User Auth (AD / RBAC)                │
 └───────┬──────────────────────────────┬────────────────────────────────────┘
         │ Thin Clients / Web UI        │ Industrial Control LAN (Redundant Switches)
         ▼                              ▼
  [Operator Workstations]     [Flow Computers]  [S7-1500 PLC]  [Moxa Gateways → GCs/Analyzers]
```

### 2.1 Tag Management & Data Acquisition
- **Scan Classes / Poll Groups:** Never poll every tag at the same rate!
  - *Fast (`250–500 ms`):* Valve states, active prover runs, fast surge pressures.
  - *Normal (`1–2 s`):* Process P/T/Flow, pump amps, alarm bits.
  - *Slow (`10–60 s`):* Daily totals, GC molar composition, cabinet temperatures, diagnostics.
- **OPC UA vs Driver Polling:** Prefer OPC UA **Subscriptions** (report-by-exception) over blind cyclic Modbus polling whenever supported.
- **Tag Naming Convention (ISA-5.1 / Asset Hierarchy):** Structured paths like `Site/Skid/Stream1/PIT_101/PV`, `.../HH_SP`, `.../Quality` — enables reusable **UDTs (User Defined Types)** and **Parameterized Faceplates/Popups** (build 1 Valve faceplate, bind it dynamically to 40 valves!).
- **Data Quality & Bad-Quality Handling:** Every SCADA tag carries **Value + Timestamp + Quality (`Good`, `Bad_Comms`, `Uncertain`, `ConfigError`)**. Never show a stale frozen number looking healthy—display clear `BAD` / `####` / dashed-box visual indicators when comms drop!

### 2.2 Alarm Management (ISA-18.2 / EEMUA 191 — Essential for Oil & Gas!)
Legacy SCADA systems often suffer from **alarm flooding** (hundreds of nuisance alarms during a trip), causing operators to miss the real emergency.
- **Alarm Rationalization Principles:**
  1. Every alarm must be **actionable**, unique, and have a documented operator response.
  2. **Priorities:** Critical/Safety (Red), High (Orange/Amber), Medium (Yellow), Diagnostic/Advisory (Cyan/Blue) — never use Red for normal running states (e.g., "Pump Running" = Grey/Light, NOT Red/Green circus!).
  3. **High-Performance HMI (ISA-101):** Grey/muted static backgrounds so colour **only** draws the operator's eye to **abnormal conditions**; show analog values alongside operating ranges (moving analog indicators / bargraphs with HI/LO bands) rather than raw floating numbers everywhere.
  4. **Anti-Chatter Controls:** Alarm **deadband (hysteresis)** + **on/off delay timers** (`e.g. 2 s`) + **shelving** (time-limited operator suppression with audit trail, distinct from maintenance bypass).

### 2.3 Historical Data, Trending & Data Logging
- **Storage Mechanics:** High-frequency process tags generate huge DB growth unless optimized via:
  - **Deadband Compression (Swinging Door / Exception):** Don't store identical values every second if pressure stays at `45.02 bar`; store on change `> ±0.1%` or heartbeat every `60 s`.
  - **Store-and-Forward:** If the SQL/InfluxDB historian server reboots or WAN drops, the SCADA collector buffers samples locally to disk and backfills seamlessly once reconnected—**zero lost fiscal/process trends**.
  - **Time Synchronization (NTP / PTP):** All PLCs, Flow Computers, SCADA servers, and Historians must sync to one **NTP server** (ideally UTC internally, local timezone at display layer) so Sequence of Events (SOE) logs and daily midnight batch cutoffs align!

### 2.4 Recipe Management & Batching
- In metering/blending/chemical skids: storing and downloading validated parameter sets (e.g., Crude Grade A vs Grade B density/viscosity limits, Prover run count/acceptance tolerances, Valve timing sequences) with **pre-download range checks, confirmation handshake, and audit logging**.

### 2.5 User Permissions & Audit Trails (RBAC)
- Roles: **Viewer/Guest** (read-only) → **Operator** (ack alarms, start/stop streams, change normal setpoints) → **Maintenance/Tech** (maintenance overrides/bypass with reason code) → **Engineer/Admin** (modify alarm limits, IO config, user management).
- Integrate with **Windows Active Directory / LDAP** where possible; disable generic shared logins (`Admin/Admin`) for traceability!

### 2.6 SCADA Redundancy & High Availability
- **Active / Hot-Standby Server Pair:** Primary handles live HMI clients and active SQL writes; Standby continuously syncs tag state/alarms and takes over automatically within seconds via dual network heartbeats if Primary fails.
- **Dual-NIC / Ring Networking:** Separate **OT Device Network** (to PLCs/FCs) from **Client/Supervisory Network** (to operator screens) so client traffic or storms never starve field polling.
- **Engineering Workstation (EWS):** Dedicated locked-down PC (or secure jump host) holding master TIA Portal, flow computer, and SCADA project backups—never develop live on the control room operator console!

---

## 3. Platform Highlights (Proserv Context)

- **Inductive Automation Ignition:** Modern Java/web-based, unlimited-client architecture, native **OPC UA Server/Client**, strong **UDT/Perspective/Vision** templating, built-in **MQTT/Sparkplug B** modules, SQL historian with Store-and-Forward—widely used in Proserv metering/digital solutions.
- **ABB / Spirit IT eXLerate & AVEVA PlantSCADA (Citect):** Purpose-built or classic heavy-duty **fiscal metering supervisory** platforms (batching, proving reports, NSTA/API compliance, flow computer drivers)—frequently encountered in Proserv Cumbernauld greenfield and brownfield metering projects.
- **Siemens WinCC (TIA Portal Unified / WinCC V7/V8):** Tight S7-1200/1500 integration, faceplates, VB/JS scripting, native redundant server pairs.
- **Proserv TIACS:** Proserv's own supervisory/gateway software layer bridging Master Control Stations and legacy protocols (Modbus, OPC DA/HDA/UA) cleanly into client DCS systems.

---

## 4. Designing an Industrial Metering SCADA System from Scratch (Step-by-Step)

1. **Requirements & Tag Sizing:** Review FDS + I/O List + Flow Computer Register Maps. Count total I/O tags, calculated tags, and alarm tags (e.g., 2,500 tags across 2 metering streams + 1 prover + 1 sampler + utility PLC).
2. **Network & Hardware Architecture:** Redundant SCADA Servers (`Server A` + `Server B`), Engineering Workstation, 2× Operator Thin Clients, Dual Managed Switches, NTP Server, Firewall/DMZ to corporate/AEGIS.
3. **Device Comms Design:**
   - Flow Computers (`Flow-X` / `S600+`) → **Modbus TCP / OPC UA** (separate dedicated connection per server, or virtual VIP/redundant polling, with `Heartbeat` watchdog).
   - Metering PLC (`S7-1500`) → **OPC UA** (structured `SCADA_IF` DB) + NTP sync.
   - Legacy RS-485 GC/Densitometer → **Moxa NPort** (Modbus TCP-to-RTU) or polled via Flow Computer.
4. **Screen Hierarchy (ISA-101 4-Level Navigation):**
   - **Level 1 (Overview):** Whole skid KPIs, active duty/standby stream status, totalized hourly/daily flow, critical alarms banner, comms health bar.
   - **Level 2 (Process Mimics):** Stream 1/2 P&ID view, Prover Loop mimic, Auto-Sampler mimic.
   - **Level 3 (Faceplates/Popups):** Valve control (Auto/Man, Open/Close, Travel Time, Interlocks), PID controller popup, Transmitter scaling/override popup.
   - **Level 4 (Diagnostics & Engineering):** Comms health matrix, **Valid8™** verification status, Dynamic Uncertainty envelope, Alarm summary/history, Audit log, Batch/Daily PDF reports.
5. **FAT & Failover Verification:** Simulate Primary Server power-off (verify Standby takes over `< 5 s`, zero lost alarms/trends); unplug Flow Computer Ethernet cable (verify `BAD QUALITY` indicator + comms alarm within `5 s` without crashing HMI).

---

## 5. SCADA Troubleshooting & Interview Q&A

### Key Scenarios
- **Scenario A: SCADA shows `BAD` / `####` for one PLC only:** Check SCADA Driver Diagnostics → `ping` PLC IP → verify port `4840`/`102`/`502` → check PLC didn't hit max concurrent connections (especially if both Primary & Standby SCADA + EWS + Valid8 are connected simultaneously!).
- **Scenario B: HMI displays outdated numbers without showing `BAD`:** Missing **Comms Watchdog** or stuck **OPC DA DCOM** thread! Verify live changing heartbeat tag vs static UI screen cache.
- **Scenario C: Trends stop updating while live values still move:** Historian DB disk full, SQL service stopped, or Store-and-Forward buffer full!

### High-Value SCADA Interview Questions & Model Answers
- **Q1: "What is the difference between an HMI and a SCADA system, and how does both differ from a PLC?"**
  - *Model Answer:* "A PLC executes real-time deterministic control logic—reading sensors, driving valves, and enforcing safety interlocks autonomously. An HMI is a localized operator interface tied to a single machine or skid for local monitoring and commands. A SCADA system is a supervisory server-client platform sitting above multiple PLCs, RTUs, and flow computers—aggregating plant-wide data over protocols like OPC UA or Modbus TCP, managing centralized ISA-18.2 alarms, logging compressed historical data, generating fiscal/batch reports, and supporting redundant servers and role-based access."
- **Q2: "When designing a SCADA screen for an operator, what High-Performance HMI principles do you follow?"**
  - *Model Answer:* "Following ISA-101 / EEMUA 191 principles, I avoid clutter, 3D animations, and bright saturated backgrounds. Static equipment uses muted greys so colour is reserved strictly for abnormal alarms and active status indicators. Critical variables include trend sparklines or analog range bars showing normal bands versus alarm thresholds, and every alarm is prioritized, deadbanded, and actionable to prevent operator alarm flooding."
- **Q3: "How would you ensure a SCADA system never silently displays frozen metering values?"**
  - *Model Answer:* "Implement a bidirectional heartbeat/watchdog between the flow computer/PLC and SCADA—such as monitoring a continuously incrementing seconds register. If that value fails to change within a timeout (say 5 seconds) or the driver quality status turns non-Good, SCADA immediately forces a Bad-Quality visual overlay (`####` or dashed border), raises a high-priority Comms Loss alarm, and suppresses automated report sign-off until comms recover."

---

### Check-In & What Comes Next
1. Whenever you're ready, share your answers to **Exercise 2** (from Part 1) or try **Exercise 3**: *"Sketch/outline the 4-level SCADA screen hierarchy, tag polling groups, and redundancy/failover design for a 2-stream fiscal metering skid with 1 prover loop and 1 auto-sampler."*
2. Reply **`part 3`** whenever you want me to continue with **Module 1 (Industrial Automation Fundamentals)** and **Module 2 (Siemens S7-1200/1500 PLC Programming & Advanced Control)**.
