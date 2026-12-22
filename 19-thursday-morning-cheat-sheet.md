# Thursday Morning 45-Minute Interview Cheat Sheet (Proserv Cumbernauld)

> **Rule for Thursday Morning:** Do **NOT** try to learn new complex topics today. Skim this 1-page sheet calmly, breathe, trust your 1 year of real industrial work + this week's prep, and focus on **clarity, safety-first mindset, and enthusiasm to learn**.

---

## 1. Verified Proserv Facts (Drop Naturally—Never Overclaim!)
- **HQ & Scale:** Westhill, Aberdeen · CEO **Davis Larssen** · ~800–810 staff globally (UK, Norway, Houston, Brazil, Middle East, India) · Core **FRESH** values.
- **Cumbernauld (10–11 Mollins Court):** **Global Measurement Centre of Excellence** (30+ yrs, 200+ delivered metering control systems) + manufacturing/contact hub for **Synaptec DES interrogator** supporting **ECG™ (Electro Cable Guard)** for offshore wind cables.
- **Role:** **18–24 month Graduate Programme**, rotating across **Projects, Hardware, and Service**, onshore/offshore commissioning, **BOSIET & MIST**.
- **Proserv Niche:** **OEM-agnostic** controls, fiscal metering & brownfield lifecycle extension (live duplicate-rack cutovers without shutting production down).
- **Tech Stack:**
  - **Flow Computers:** Emerson S600/S600+/FB, ABB Flow-X, Krohne Summit 8800, OMNI, Solartron SFC 3000
  - **PLCs:** Siemens (S7-1200/1500/1500R), Rockwell (ControlLogix/CompactLogix)
  - **SCADA & Digital:** Ignition, ABB eXLerate, AVEVA PlantSCADA/Wonderware, WinCC, **Proserv TIACS**, **Valid8™** (live automated flow-computer calculation verification), **Dynamic Uncertainty**, **AEGIS** (condition monitoring), **Intelligent Plant** partnership
  - **Subsea / Topside:** **Artemis 2G (A2G)**, **ACT** ("co-exist" retrofits), **OCH** (powerline comms), **MDIS** (OPC UA MCS/DCS standard), **WHCP**, **Subsea Sampling Cylinders (SSC)**

---

## 2. Rapid Technical Numbers & Formulas (Memorize Cold)
- **Siemens `4–20 mA` Scaling:** `4 mA = 0`, `12 mA = 13824`, `20 mA = 27648` (**`1728 counts/mA`**). Wire break `< 1.18 mA` = **`-32768` (`16#8000`)**. NAMUR fault check: `< 3.6 mA (-691)` or `> 21 mA (29376)`.
- **DP Flow:** $Q \propto \sqrt{\Delta P}$ → `25%` flow = `6.25%` $\Delta P$ (why dual-range DP transmitters are used).
- **Gas vs Liquid Fiscal Target:** Gas ~`±1.0%` (**AGA 8** compressibility $Z$, **absolute** `bara`/`K`, GC molar CV); Liquid ~`±0.25%` (**API MPMS** $C_{TL}, C_{PL}, \text{BS\&W}, MF$; **5 prover runs within `0.05%`**).
- **RS-485:** Differential `D+/D-` + **`0 V` reference** + **`120 Ω` ONLY at both physical ends** (`~60 Ω` de-energized) + **single-end shield earth** + **strictly Single-Master**. Up to `1200 m` ($\le 100\text{ kbps}$).
- **Ports:** Modbus TCP **`502`** (MBAP header, check `MB_Unit_ID = 1`, watch `CDAB` vs `ABCD` Float32 swap + dual heartbeat watchdog!); OPC UA **`4840`** (X.509 certs, NTP sync!); MQTT **`1883 / 8883 TLS`** (Sparkplug B for industrial).
- **ATEX Zone 1 `4–20 mA`:** **IS Galvanic Isolator** in Safe Area, blue IS wiring (`≥ 50 mm` segregation), check 5 Entity params ($U_o \le U_i, I_o \le I_i, P_o \le P_i, C_o \ge C_i+C_c, L_o \ge L_i+L_c$).
- **SIL (Loop = Sensor + Logic + Valve):** SIL 1 ($10^{-1}\text{–}10^{-2}$), SIL 2 ($10^{-2}\text{–}10^{-3}$), SIL 3 ($10^{-3}\text{–}10^{-4}$, e.g. HIPPS). Always `24 VDC NC` fail-safe!
- **OT Cybersecurity:** **Safety → Availability → Integrity → Confidentiality**. Never auto-patch/auto-AV live SCADA; backup image + offline VM test + Standby-first + IEC 62443 firewall + MFA VPN → IDMZ jump host.

---

## 3. Your 5 Quick Spoken Cues (Never Bluff!)
1. **Pitch:** ~1 yr water/wastewater + surge vessels (Siemens TIA Portal, HMI, P&IDs, panels, contractors) + IIoT stack (**PLC → Node-RED → MQTT → InfluxDB → Grafana**) → eager for pure deep controls engineering in Cumbernauld.
2. **Water → Oil & Gas Bridge:** Surge transients ↔ pipeline slugging/ESD sequencing; `4–20 mA`/panels identical; acknowledge eager training on **ISO 5167 / AGA 8 / API MPMS**, **ATEX/SIL**, and **BOSIET/MIST**.
3. **IIoT Framing:** *"Great for remote visibility/historian architecture—while deterministic control & fiscal math always stay inside PLCs/Flow Computers over OPC UA/Modbus TCP."*
4. **Live Troubleshooting Motto:** *"Read-only first, bottom-up Layer 1 → Layer 7, single-change rule, do no harm."*
5. **Weakness:** *"First year had non-tech project tasks so my PLC work was foundational LAD rather than advanced SCL/FBs, flow computers, or ATEX—actively upskilling and excited for the 3-department rotation."*

---

## 4. 4 Smart Questions to Ask the Panel
1. *"In the 18–24 month rotation across Projects, Hardware, and Service, which department do Cumbernauld graduates typically start in, and what defines a successful first six months?"*
2. *"Between Ignition, eXLerate, Siemens, Valid8™, and ECG™/Synaptec, where is the Cumbernauld team seeing the busiest workload right now?"*
3. *"How early do graduates typically get hands-on with workshop FATs in Cumbernauld and shadowing senior engineers on onshore or offshore commissioning trips?"*
4. *"With Proserv's focus on brownfield live cutovers and legacy upgrades, what's the steepest technical adjustment graduates face moving from new builds into service work?"*
