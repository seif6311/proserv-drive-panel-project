# Module 8 — Industrial Networking and OT Cybersecurity (Priority 2)

> **Why Module 8 Matters:** Proserv's Service & Support team handles *"security software updates"*, *"maintaining system performance"*, and *"upgrading/modernising legacy systems"*. Many brownfield offshore platforms still run legacy Windows SCADA nodes alongside modern Ethernet/OPC UA skids—so knowing how to segment networks and patch/secure OT systems *without crashing live production* is vital.

---

## 1. Industrial IP Networking Essentials

### 1.1 IPv4, Subnet Masks & Default Gateways
- An IPv4 address (`192.168.10.20`) paired with a **Subnet Mask** (`255.255.255.0` = `/24`) splits the 32 bits into **Network ID** (`192.168.10`) and **Host ID** (`20`).
- **Golden Routing Rule:**
  - If `Destination & Mask == Source & Mask` → **Same local subnet** → Sent directly via **ARP** (MAC address) through Layer 2 switches.
  - Otherwise → Sent to the **Default Gateway** (Layer 3 router/firewall). *If no Default Gateway is configured, cross-subnet comms silently fail even though local devices ping!*
- **Quick Subnet Sizes:**
  - `/24` (`255.255.255.0`) = `254` usable hosts
  - `/25` (`255.255.255.128`) = `126` usable hosts
  - `/26` (`255.255.255.192`) = `62` usable hosts (common for compact metering skids!)
  - `/29` (`255.255.255.248`) = `6` usable hosts (point-to-point router/DCS links)

### 1.2 VLANs (802.1Q), Managed Switches & Ring Redundancy
- **VLANs:** Logically isolate broadcast domains on the same physical managed switch (e.g., `VLAN 10 = Field/PLC/Flow Computers`, `VLAN 20 = Operator SCADA/HMI`, `VLAN 99 = Switch Management`).
  - **Access Port:** Untagged frames belonging to one VLAN (connects to PLC/Flow Computer).
  - **Trunk Port:** Carries multiple VLANs tagged with `802.1Q` headers (between switches or firewall).
- **Industrial Switch Features vs. Office Switches:** DIN-rail `24 VDC` redundant power, `-40..+75 °C` fanless, **MRP** (`< 200 ms` PROFINET ring) / **RSTP** (`< 1–2 s` loop prevention), **IGMP Snooping** (stops EtherNet/IP UDP multicast from flooding every port), **Port Security** (MAC lock + disable unused ports!), and **Port Mirroring (SPAN)** (for Wireshark capture on live links!).

### 1.3 NAT (1:1 NAT) — Classic System Integration Solution!
- **Problem:** Two vendor skids (or legacy systems) both ship hardcoded on `192.168.1.10/24` and must connect to the plant DCS on `10.50.20.x/24`. You cannot put two identical IPs on one routed network!
- **Solution (1:1 NAT on Industrial Firewall/Router):**
  - Skid A stays internally `192.168.1.10`, translated outward as `10.50.20.101`.
  - Skid B stays internally `192.168.1.10`, translated outward as `10.50.20.102`.
  *(Warning: Standard NAT breaks protocols that embed raw IPs inside payloads like classic OPC DA/DCOM—another reason OPC UA & Modbus TCP dominate!)*

---

## 2. OT vs. IT Cybersecurity & IEC 62443 Fundamentals

### 2.1 The Priority Triad Flip (Key Interview Question!)

| Aspect | Corporate IT Security | Industrial OT Security |
| :--- | :--- | :--- |
| **CIA Triad Priority** | **C**onfidentiality → **I**ntegrity → **A**vailability | **Safety** → **A**vailability → **I**ntegrity → **C**onfidentiality |
| **Patching Philosophy** | Auto-patch & reboot Tuesday nights | **Never auto-patch/auto-reboot!** Test offline on clone VM/FAT rig; schedule during turnaround or failover window |
| **Antivirus** | Heavy cloud-connected EDR scanning all files | **Application Whitelisting** (allow-list only approved EXEs/DLLs) or passive monitoring—AV scans can spike CPU and lock historian DBs! |
| **System Lifespan** | 3–5 years | **15–30+ years** (embedded PLCs & legacy Windows SCADA) |

### 2.2 IEC 62443 Core Concepts & The Purdue Model
- **Purdue Model (Levels 0–5):**
  - `Level 0`: Field sensors/actuators (`4–20 mA`, HART)
  - `Level 1`: Basic control (PLCs, Flow Computers)
  - `Level 2`: Area supervisory (Local HMI, Metering SCADA, EWS)
  - `Level 3`: Site operations/historians/patch server
  - `Level 3.5 (IDMZ — Industrial Demilitarized Zone)`: Jump hosts, broker/historian mirror, **data diodes** (unidirectional hardware!) — **NO direct connection from Level 4 Corporate IT straight to Level 1 PLCs!**
- **IEC 62443 "Zones & Conduits":** Group assets with the same security level (**Zone**, e.g., Metering Zone) and tightly restrict/monitor every cross-zone communication path (**Conduit** = firewall ACL allowing only specific IPs + ports like `TCP 4840`).

### 2.3 Secure Remote Access (Supporting Proserv Help Desks!)
- Never expose RDP (`3389`), VNC, or PLC programming ports directly to the internet!
- **Best Practice:** VPN with **MFA (Multi-Factor Authentication)** → lands in **IDMZ Jump Host** (session recorded, time-boxed, client-approved) → connects strictly to authorized **Engineering Workstation** (`EWS`) or **read-only diagnostic mirror**.

---

## 3. Safe Software Updates, Backups & Securing Legacy Systems

### 3.1 Pre-Update Safety Protocol (Never Brick a Live Metering System!)
1. **Verified Full Backups First:**
   - Full bare-metal disk image of SCADA/HMI PC (Acronis / Clonezilla) + **test restore verification**!
   - Separate export of SCADA project, SQL/historian config, Flow Computer config & calibration constants, and PLC TIA Portal archive (including actual DB snapshot values!).
2. **Offline Staging:** Test OS/SCADA/firmware update on an identical **VM or Cumbernauld FAT rig** first (verify drivers, OPC/Modbus comms, Valid8™ math, and report generation still work!).
3. **Failover / Maintenance Window:** On redundant pairs (`SCADA-A`/`SCADA-B`), patch **Standby (`B`) first**, fail over cleanly, verify `B` runs healthy, *then* patch `A`! Never patch both simultaneously!
4. **Rollback Plan:** Written step-by-step restore procedure ready before touching the keyboard.

### 3.2 Hardening a Legacy Windows SCADA System (e.g., Windows 7 / Server 2008/2012) Without Disruption
When an old offshore SCADA PC cannot run modern OS updates (because legacy flow-computer or OPC DA drivers break on newer Windows):
1. **Compensating Network Controls:** Place behind an **IEC 62443 firewall** allowing only exact required ports (`502`, `4840`, etc.) and blocking all SMB (`445`), RDP, and internet egress.
2. **Physical & USB Lockdown:** Physically lock/glue or disable USB mass storage ports in BIOS/Group Policy (scan any update media on an offline malware kiosk first!).
3. **Application Whitelisting:** Lock the OS to run *only* the validated SCADA/OPC/Valid8™ binaries (low CPU overhead, zero signature-update internet dependency).
4. **Account Hygiene:** Remove default admin logins, separate Windows Operator shell (kiosk mode—no desktop/browser access) from Engineer admin credentials, and forward logs to a central syslog server.

---

## 4. Systematic Network Troubleshooting Procedure

1. **Physical/Link (`Layer 1`):** Check Ethernet link/activity LEDs on switch and PLC/FC; inspect SFP fiber transceivers/patch leads.
2. **IP/ARP (`Layer 2–3`):** Verify laptop IP & subnet mask; `ping <target>` (check ARP table `arp -a` for duplicate MACs/IPs!).
3. **Gateway/Routing (`Layer 3`):** `tracert <target>` or verify Default Gateway matches on both VLANs.
4. **Port/Firewall (`Layer 4`):** `Test-NetConnection <IP> -Port 502` (or `4840`) — distinguishes "host up, firewall blocking port" from "host unreachable".
5. **Packet Inspection (`Layer 7`):** Mirror switch port (SPAN) to laptop and capture in **Wireshark** (`modbus`, `opcua`, `tcp.analysis.retransmission`, `arp.duplicate-address-detected`).
