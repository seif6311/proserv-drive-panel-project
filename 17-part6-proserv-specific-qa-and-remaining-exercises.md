# Part 6 & Part 7 — Proserv-Specific Interview Answers, Smart Questions & Exercises 4, 6, 7

---

## SECTION 1 — PROSERV-SPECIFIC BEHAVIOURAL & MOTIVATIONAL ANSWERS (1-Year Graduate Tone)

> **Tone Check:** Speak like a sharp, grounded, coachable engineer with ~1 year of real industrial experience—never pretend to be a 10-year senior expert, and never give vague textbook fluff.

### 1. "Tell me about yourself."
*"I'm an automation and controls engineer with around a year of professional experience working primarily on industrial water and wastewater treatment systems and water-hammer surge protection. My day-to-day work has combined reading P&IDs and electrical control panel drawings, working with Siemens PLCs in TIA Portal and HMI configuration, and coordinating with automation contractors and engineering teams on project delivery. Alongside my job, I also built an Industrial IoT monitoring pipeline—taking data from a Siemens PLC and HMI through Node-RED and MQTT into InfluxDB and Grafana for remote trending. Now I want to step into a dedicated, deeply technical controls engineering environment, which is why Proserv's rotational Graduate Automation & Controls Engineer programme in Cumbernauld—spanning Projects, Hardware, and Service—really appeals to me."*

### 2. "What do you know about Proserv?"
*"Proserv is a global controls technology specialist serving both oil & gas and offshore renewables, headquartered in Aberdeen with around 800 employees globally—and the Cumbernauld site is your Global Measurement Centre of Excellence with over 30 years of heritage and more than 200 delivered metering control systems. What stands out to me is that Proserv acts as an OEM-agnostic specialist rather than locking operators into rip-and-replace upgrades: you integrate major flow computers like Emerson S600+ and ABB Flow-X with PLCs and SCADA platforms like Ignition, eXLerate, and TIACS, develop proprietary verification and digital tools like Valid8™, Dynamic Uncertainty, and AEGIS, deliver subsea and sampling solutions like Artemis 2G and ACT co-exist retrofits, and even support energy transition tech in Cumbernauld like Synaptec's DES interrogator for ECG™ offshore wind cable monitoring."*

### 3. "Why do you want to work for Proserv?"
*"Three reasons. First, the Cumbernauld role sits right at the intersection I enjoy most: bridging electronic hardware, PLCs, and flow computers with SCADA software and remote digital intelligence. Second, the 18–24 month rotation across Projects, Hardware, and Service means I don't get siloed—I'll see how systems are designed on paper, built and tested in the panel bay, and supported live for customers onshore and offshore. Third, I like Proserv's pragmatic engineering culture—solving real brownfield obsolescence and fiscal accuracy challenges cleanly rather than just selling new hardware."*

### 4. "Why are you interested in the energy industry, and why move from water/wastewater into oil & gas?"
*"Water and surge protection gave me a strong foundation in industrial control loops, `4–20 mA` instrumentation, Siemens PLCs, and keeping physical processes safe—especially around pressure transients in pipelines. What draws me to oil & gas and offshore energy is the jump in technical complexity and consequence: instead of `±1–2%` process flow, Cumbernauld engineers fiscal metering systems accurate to fractions of a percent, integrate multi-vendor flow computers and analyzers, work within strict ATEX hazardous-area and functional safety frameworks, and support offshore energy infrastructure as well as offshore wind cable monitoring. Moving now lets me transfer my core PLC/HMI/panel fundamentals while learning those higher-rigor energy standards early in my career."*

### 5. "Why should we hire you?"
*"I bring a practical head start compared to a fresh graduate with zero site exposure—I've already worked in industrial control panels, read P&IDs and electrical schematics, programmed Siemens PLCs/HMIs, and coordinated with contractors—while still having the curiosity and humility to learn Proserv's metering, flow computer, and offshore standards from the ground up. My self-driven IIoT project also shows I don't just wait to be taught; I enjoy getting different hardware and software systems talking reliably."*

### 6. "What are your strongest technical skills?"
*"My strongest base is in Siemens TIA Portal PLC logic and HMI configuration, understanding industrial process monitoring and control loops—like surge-vessel pressure protection—reading P&IDs and panel electrical drawings, and bridging PLC data to remote monitoring tools like Node-RED, MQTT, InfluxDB, and Grafana."*

### 7. "What are your weaknesses?" (Honest + Growth-Oriented!)
*"Because my first year included non-technical project duties alongside engineering work, my deepest hands-on exposure so far has been in basic PLC ladder logic and water instrumentation rather than advanced structured programming, custody transfer flow computers, or ATEX/offshore systems. I've been actively closing that gap—strengthening my structured SCL/FB design, Modbus/OPC UA integration, and fiscal metering fundamentals—and Proserv's rotational structure is exactly the environment where I can turn those areas into real field competence."*

### 8. "How do you approach troubleshooting?"
*"I follow a calm, structured, read-only-first approach—especially on live systems where guessing can cause a trip. First I clarify with the operator what changed and how wide the fault is. Then I isolate systematically from the physical layer upward (field signal/cable/LEDs → IP/port/protocol → logic/SCADA tag) using read-only diagnostics like a multimeter, watch table, or Wireshark before changing one variable at a time, verifying end-to-end, and documenting the root cause."*

### 9. "How would you handle unfamiliar technology?"
*"I break it down from first principles: read the official manual and Interface Control Document, map out its inputs, outputs, and protocol/register model, set up a safe offline test or VM/bench simulation, verify basic connectivity with small test reads before building full logic, and ask targeted questions to senior engineers when I hit edge cases."*

### 10. "Are you comfortable travelling and working offshore (including BOSIET/MIST)?"
*"Yes, completely. I see onshore and offshore commissioning and international collaboration as one of the best parts of the graduate programme—because seeing how a Cumbernauld panel behaves on a live asset teaches things you can't learn purely at a desk. I understand that offshore mobilization requires completing medical clearance plus OPITO BOSIET (including helicopter underwater escape and sea survival) and MIST safety training, and I take that safety-first discipline seriously."*

### 11. "How do you handle working under pressure?"
*"Under time pressure or during live troubleshooting, I focus on separating urgency from panic: verify safety first, list what we know versus what we're assuming, tackle the highest-impact fault step by step, and communicate status clearly to the lead engineer or customer so nobody is guessing."*

### 12. "Where do you see yourself in five years?"
*"In five years, after completing the 18–24 month rotations across Projects, Hardware, and Service and earning my offshore certifications, I aim to be a Chartered-track Controls & Metering Engineer at Proserv—independently leading FAT/SAT and brownfield upgrades, mentoring newer graduates, and contributing across both fiscal metering and Proserv's digital/renewable monitoring solutions."*

*(Note: Questions 9, 10, 11 in your prompt—challenging problem, previous project, team/contractor story—are answered directly using STAR 1, STAR 2, and STAR 3 in [15-part4-transferable-experience-and-star.md](file:///d:/interview%20prep/proserv/15-part4-transferable-experience-and-star.md)!)*

---

## SECTION 2 — SMART QUESTIONS TO ASK YOUR PROSERV INTERVIEWERS

Pick **3–4** of these at the end of the interview (adjusting if already answered during the chat!):
1. **Rotations & First 6 Months:** *"In the 18–24 month rotation across Projects, Hardware, and Service, which department do Cumbernauld graduates typically start in, and what does a successful first six months look like?"*
2. **Platforms & Tech Stack:** *"I know Cumbernauld integrates across multiple flow computers and SCADA packages like Ignition, eXLerate, and Siemens—which platforms are the Cumbernauld team seeing the highest demand for right now, including Valid8™ or ECG™/Synaptec work?"*
3. **Mentoring & Site Exposure:** *"How early do graduates typically get exposure to workshop FATs in Cumbernauld and shadowing senior engineers on onshore or offshore commissioning trips?"*
4. **Brownfield Modernization:** *"Given Proserv's strong focus on live cutovers and legacy upgrades, what's the steepest technical learning curve graduates usually face when moving from new builds into brownfield service work?"*
5. **International Collaboration:** *"How closely does the Cumbernauld measurement team collaborate day-to-day with Aberdeen, Norway, Houston, or Chennai on multi-site projects?"*

---

## SECTION 3 — WORKED SOLUTIONS FOR EXERCISES 4, 6 & 7

### Exercise 4 Worked Solution: Troubleshoot a PLC-to-SCADA & Flow Computer Comms Failure
- **Scenario:** Control-room SCADA suddenly displays `####` for all tags from **S7-1500 PLC** and **S600+ Flow Computer** on Skid B, while Skid A (on same switch) stays `Good`. Local Skid B panel HMI still updates live!
- **Step-by-Step Triage (Safe Live Isolation):**
  1. **Context:** Skid B local HMI works → Skid B's PLC & S600+ are **powered and running locally** (do NOT reboot PLC!). Fault lies between Skid B's switch/uplink and the SCADA network!
  2. **Layer 1 (Physical):** Check fiber/copper uplink LEDs on Skid B's switch → Control Room switch. Check if Skid B uses a separate VLAN or firewall conduit.
  3. **Layer 3/4 (Network):** From SCADA server run `ping <SkidB_PLC_IP>` and `Test-NetConnection <SkidB_PLC_IP> -Port 4840` (and `<S600_IP> -Port 502`). If `ping` fails across both devices simultaneously → shared physical uplink, VLAN trunk misconfiguration, or firewall rule/NAT change!
  4. **Layer 7 (If ping succeeds but SCADA `####`):** Check SCADA driver logs (`BadCertificateUntrusted` / clock skew on OPC UA; or SCADA driver service hung for Skid B's device group).
  5. **Verify & Prevent:** Restore uplink/VLAN/driver, verify `Good` quality + ticking heartbeats + SQL Store-and-Forward backfill, and add switch-port Link-Down SNMP alarms + dual-path MRP/RSTP redundancy.

### Exercise 6 Worked Solution: Remote Monitoring System Using MQTT & Time-Series DB (Production-Grade Evolution of Your IIoT Project!)
- **Architecture:** `[S7-1500 / Flow Comp]` —*(OPC UA / Modbus TCP inside OT Level 1/2)*→ `[Industrial Edge Gateway / Ignition Edge]` —*(Outbound **TLS Port 8883** MQTT **Sparkplug B** with local disk Store-and-Forward across IDMZ Firewall)*→ `[Central MQTT Broker]` → `[Telegraf / Data Collector]` → `[InfluxDB]` → `[Grafana Dashboards]`.
- **Key Improvements Over Prototype Raw MQTT:**
  1. **Security:** Strictly **outbound-only** from OT edge to IDMZ/cloud (zero inbound ports opened to PLC; TLS 1.2/1.3 + client certs; read-only SCADA/OPC UA permissions).
  2. **Reliability:** **Sparkplug B** `NBIRTH`/`NDEATH` (LWT) immediately alerts Grafana if the edge gateway drops offline (`Quality = Stale`), plus local SQLite/disk **Store-and-Forward** buffers readings during 4G/satellite dropouts so zero trends are lost!
  3. **Time Sync:** NTP on edge gateway ensures accurate `SourceTimestamp` on every InfluxDB point.

### Exercise 7 Worked Solution: Upgrade a Legacy Windows Monitoring System Without Stopping Production
- **Scenario:** Legacy Windows 7 PC running classic OPC DA + old metering HMI on an active export terminal needs upgrading to modern Ignition/WinCC on Windows Server LTSC + cybersecurity hardening—**zero export shutdown allowed**.
- **6-Phase Live-Cutover Execution Plan (Proserv Best Practice):**
  1. **Audit & Capture:** Document every serial port, IP, OPC DA item, Modbus register, custom report, and take a verified bare-metal disk image of the legacy PC + full PLC/FC backups.
  2. **Offline Parallel Build & FAT:** Build the new server/VM in Cumbernauld using an **OPC UA/Modbus driver**, replicate all screens/reports/Valid8™ checks, and test against a flow-computer simulator.
  3. **Check Socket/Serial Capacity (Critical!):** Can the flow computers/PLCs serve **both** the old PC and new PC simultaneously?
     - *If Modbus TCP:* Add temporary parallel polling (if free TCP sockets exist) OR insert a dual-output **Moxa MGate / OPC UA-to-DA wrapper** during commissioning.
     - *If single-master RS-485:* Cannot split a 2-wire trunk directly! Migrate the serial link onto a **Moxa NPort/MGate** during a short planned 5-minute swap, feeding *both* old and new HMIs over Modbus TCP!
  4. **Shadow Running ("Hot Parallel"):** Run the new SCADA side-by-side in **Read-Only / View-Only** mode for 48–72 hours; verify every live total, Gas Day report, and alarm matches the legacy PC 100%.
  5. **Controlled Cutover (Under MOC & PTW):** Enable operator control on the new console, decommission/disconnect the legacy PC (keeping it powered down nearby as an instant physical rollback!).
  6. **Harden & Handover:** Apply IEC 62443 firewall rules, application whitelisting, backup schedule, and issue As-Built dossier.
