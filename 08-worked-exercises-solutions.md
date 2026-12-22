# Worked Engineering Solutions — Exercises 2 & 3

---

## EXERCISE 2 WORKED SOLUTION: Multi-Vendor Flow Computer Integration (S7-1500 + Emerson S600+ + GC + Ignition)

### 1. System Architecture, GC Integration & Cross-VLAN Routing

```
  FIELD (300 m)              CONTROL PANEL (VLAN 10: 192.168.10.0/24)             SUPERVISORY (VLAN 20: 192.168.20.0/24)
 ┌─────────────┐  RS-485     ┌──────────────────┐                                 ┌─────────────────────────┐
 │ Gas Chrom.  ├────────────►│ Emerson S600+ FC │◄──┐                             │ Ignition SCADA Server   │
 │ Slave ID=5  │ 19200-8-E-1 │ 192.168.10.20/24 │   │   Redundant Managed         │ 192.168.20.50/24        │
 │ (120Ω End)  │ (120Ω End)  └──────────────────┘   ├───Switch (VLAN 10)──┐       │ (OPC UA + Modbus TCP)   │
 └─────────────┘                                    │                     ▼       └────────────┬────────────┘
                              ┌──────────────────┐  │              ┌─────────────┐             │
                              │ Siemens S7-1500  │◄─┘              │ L3 Industrial◄────────────┘
                              │ 192.168.10.10/24 │                 │ Firewall /  │
                              │ (MB_CLIENT +     │                 │ Router      │
                              │  OPC UA Server)  │                 │ (.10.1/.20.1)
                              └──────────────────┘                 └─────────────┘
```

#### A. How the Gas Chromatograph (GC) Connects (Critical Single-Master Rule!)
- **RS-485 Physical Layer (300 m at `19200-8-E-1`):** `19200 bps` over `300 m` is well within RS-485 limits (`1200 m` up to `100 kbps`). Use shielded twisted pair (`120 Ω` characteristic impedance, e.g., Belden 9841) with a `0 V` Signal Common conductor, **`120 Ω` termination at BOTH physical ends only** (GC and panel end), fail-safe biasing enabled at the Master, and shield earthed at the **panel end only**. (If the GC sits in a Zone 1/2 hazardous area, route through a certified Ex i / isolated RS-485 barrier or Ex d GC gland).
- **Logical Master Selection:** RS-485 is strictly **single-master**. You **cannot** wire both the S600+ and a PLC/Moxa gateway as simultaneous masters on the same 2-wire trunk without bus collisions.
  - **Best Fiscal Architecture:** Make the **Emerson S600+ Flow Computer** the sole RS-485 Modbus RTU Master polling the GC (`Slave ID 5`). Why? The flow computer *must* receive live gas composition ($C_1\text{–}C_{6+}, N_2, CO_2$) for **AGA 8** compressibility ($Z$) and Calorific Value **even if the PLC or SCADA goes offline**. The S600+ then republishes the GC composition and status upward to the S7-1500 and Ignition over Modbus TCP!
  - *(Alternative if GC only feeds SCADA/PLC or has a second port):* Connect the GC to a **Moxa NPort / MGate** RS-485-to-Modbus-TCP gateway inside the panel (`192.168.10.30`) so Ethernet clients share serialized access safely.

#### B. How `192.168.20.50/24` Reaches `192.168.10.x/24`
Because `.20.50/24` and `.10.x/24` are in different Layer 3 subnets/VLANs, a Layer 2 switch alone will not pass packets between them. Two standard industrial options:
1. **Layer 3 Industrial Firewall / Router (Preferred Security Practice):** Configure `VLAN 10` (`GW: 192.168.10.1`) and `VLAN 20` (`GW: 192.168.20.1`), assign those default gateways on the S7-1500, S600+, and Ignition server, and write strict ACL rules allowing **only** `192.168.20.50` → `192.168.10.10:4840` (OPC UA) and `192.168.20.50` → `192.168.10.20:502` (Modbus TCP).
2. **Dual-NIC Server Architecture (Common on Skid Cabinets):** Give the Ignition server two physical NICs: `NIC1 = 192.168.20.50/24` (Operator/Client LAN) and `NIC2 = 192.168.10.50/24` (Device LAN)—with OS IP forwarding/bridging disabled so client networks cannot route directly to PLCs.

---

### 2. Exact `MB_CLIENT` Parameters in TIA Portal (Single Block Read)

| Parameter | Value | Why |
| :--- | :---: | :--- |
| `MB_MODE` | **`0`** | Read mode (`0` + `4xxxx` address automatically triggers **Modbus `FC03` Read Holding Registers**) |
| `MB_DATA_ADDR` | **`40001`** | Starting 1-based Modicon Holding Register (`40001` sends wire PDU offset `0x0000`) |
| `MB_DATA_LEN` | **`8`** | Reads `40001`..`40008` inclusive (`1 + 2 + 2 + 2 + 1 = 8` 16-bit registers) in **one single TCP request** |
| `MB_Unit_ID` *(inside Instance DB)* | **`16#01`** | Explicitly set to `1` (Siemens `MB_CLIENT` defaults to `16#FF`; some Emerson/flow computers reject `255`!) |
| `CONNECT` | `DB_Conn.S600_TCP` | `TCON_IP_v4`: `InterfaceId := 64`, `RemoteAddress := 192.168.10.20`, `RemotePort := 502`, `ActiveEstablished := TRUE` |
| `MB_DATA_PTR` | `DB_S600_Raw.Words` | `ARRAY[0..7] OF WORD` inside a **non-optimized** DB (so `MB_CLIENT` maps raw words cleanly) |

*(Note: Trigger `REQ` via a cyclic `500 ms` clock gated with `NOT #MB_Stat.Busy` so you don't fire overlapping requests while waiting for a TCP reply.)*

---

### 3. Exact Hex Values for `100.0 kg/h` under `CDAB` Word Order

1. Convert `100.0` to IEEE 754 Single-Precision (32-bit Float):
   - Sign bit = `0` (positive)
   - $100 = 64 + 32 + 4 = 2^6(1 + 0.5 + 0.0625) = 1.100100_2 \times 2^6$
   - Biased Exponent = $127 + 6 = 133 = 1000\_0101_2$
   - Full 32-bit binary: `0 10000101 10010000000000000000000`
   - Regroup into nibbles: `0100 0010 1100 1000 0000 0000 0000 0000` = **`0x42C8_0000`**
2. Label the 4 bytes in Big-Endian order (`ABCD`):
   - `A = 0x42`, `B = 0xC8`, `C = 0x00`, `D = 0x00`
3. Apply **`CDAB`** (Little-Endian Word-Swapped) into consecutive Holding Registers:
   - **`40002` (`CD`) = `0x0000`** (`rxWords[1]`)
   - **`40003` (`AB`) = `0x42C8`** (`rxWords[2]`)

**SCL Parsing & Sanity Code (S7-1500):**
```iecst
// Raw array mapping: [0]=40001(HB), [1..2]=40002..3(MassFlow), [3..4]=40004..5(Press), [5..6]=40006..7(Tot), [7]=40008(Alarms)
// Reconstruct Big-Endian DWORD from CDAB words: HighWord = Words[2] (AB), LowWord = Words[1] (CD)
#tmpDWord := SHL(IN := WORD_TO_DWORD(#rxWords[2]), N := 16) OR WORD_TO_DWORD(#rxWords[1]);
#outMassFlow := DWORD_TO_REAL(#tmpDWord);

// Same CDAB swap for Pressure [3..4] and Gross Totalizer DINT [5..6]
#tmpDWord := SHL(IN := WORD_TO_DWORD(#rxWords[4]), N := 16) OR WORD_TO_DWORD(#rxWords[3]);
#outLinePress := DWORD_TO_REAL(#tmpDWord);

#tmpDWord := SHL(IN := WORD_TO_DWORD(#rxWords[6]), N := 16) OR WORD_TO_DWORD(#rxWords[5]);
#outGrossTotal := DWORD_TO_DINT(#tmpDWord);

#outAlarmWord := #rxWords[7];
```

---

### 4. Distinguishing a Frozen Flow Computer Application vs. a Broken Ethernet Cable

| Failure Mode | Network / TCP Behaviour | `MB_CLIENT` & Register Behaviour | PLC & SCADA Diagnostic Action |
| :--- | :--- | :--- | :--- |
| **Broken Ethernet Cable / Powered-Off S600+** | Link LED dark; ARP fails; TCP packets time out | `MB_CLIENT.ERROR = TRUE`, `STATUS = 16#80C8` (comms timeout) or `16#80A3` | Latch **`ALM_FC_LinkDown`** (`> 3 s`), mark data invalid, inhibit auto stream-switch |
| **Frozen Flow Computer App (NIC Alive, Math Task Hung)** | Switch Link LED stays green; OS TCP/IP stack still responds to `ping` and Modbus TCP requests with **stale RAM values**! | `MB_CLIENT.ERROR = FALSE`, `DONE` keeps pulsing—**ONLY `40001` (Heartbeat) stops incrementing!** | Latch **`ALM_FC_AppFrozen`** (`#rxWords[0] = #prevHeartbeat` for `> 5 s` while link is UP!), force SCADA tags `Bad Quality` (`####`), alarm operator! |

```iecst
// Dual-layer Watchdog in PLC
#tLinkLoss(IN := #mbErrorLatched, PT := T#3s);
#tAppFrozen(IN := (#rxWords[0] = #statPrevHeartbeat) AND NOT #tLinkLoss.Q, PT := T#5s);
#statPrevHeartbeat := #rxWords[0];

#qFC_CommsHealthy := NOT #tLinkLoss.Q AND NOT #tAppFrozen.Q;
```

---
---

## EXERCISE 3 WORKED SOLUTION: SCADA Architecture for a 2-Stream Fiscal Gas Metering Skid

### 1. System Requirements & Division of Responsibility
- **2× Emerson S600+ Flow Computers:** Perform audited ISO 5167 / AGA 8 fiscal calculations, gas energy totalization, dual-pulse checks, and GC polling.
- **1× Siemens S7-1500R Redundant PLC:** Executes stream isolation/changeover MOV sequencing, auto-sampler proportional grab pacing, filter-separator DP monitoring, and ESD interface.
- **Redundant SCADA Pair + Proserv Valid8™ + 2× Operator Workstations + DCS Handover:** Unified supervisory control, ISA-18.2 alarms, SQL historian, automated calculation verification, and plant DCS link.

### 2. Physical, Network & Protocol Topology (No Single Point of Failure)

```
 [Client Plant DCS] <══ Redundant Modbus TCP / OPC UA (DMZ/Firewall + NTP) ══╗
                                                                             ║
 ┌───────────────────────────────────────────────────────────────────────────▼───────────┐
 │                   SUPERVISORY / CLIENT RING (VLAN 20) — Managed Switches SW-A / SW-B  │
 │   [Operator Station 1]     [Operator Station 2]     [SCADA-A (Prim)] ◄─Sync─► [SCADA-B (Stby)]
 │                                                     (Ignition/eXLerate + Valid8™ + SQL)│
 └──────────────────────────────────────────────────────────────┬───────────────┬─────────┘
                                         Dual-NIC / L3 Firewall │               │
 ┌──────────────────────────────────────────────────────────────▼───────────────▼─────────┐
 │                   OT DEVICE NETWORK (VLAN 10) — MRP / RSTP Redundant Switches         │
 │                                                                                        │
 │  ┌──────────────────────┐   ┌──────────────────────┐   ┌────────────────────────────┐ │
 │  │ S600+ Flow Comp #1   │   │ S600+ Flow Comp #2   │   │ Siemens S7-1500R (CPU A+B) │ │
 │  │ Dual Ethernet Ports  │   │ Dual Ethernet Ports  │   │ PROFINET MRP Ring → ET200SP│ │
 │  │ (Modbus TCP / OPC)   │   │ (Modbus TCP / OPC)   │   │ + OPC UA Server (Port 4840)│ │
 │  └──────────▲───────────┘   └──────────▲───────────┘   └────────────────────────────┘ │
 └─────────────┼──────────────────────────┼──────────────────────────────────────────────┘
               │   RS-485 Modbus RTU      │ (Dual-port GC or S600+ #1 Primary / #2 Backup)
               └───────────┬──────────────┘
                    [Gas Chromatograph]
```

**Key Resilience Decisions:**
1. **Redundant SCADA (`SCADA-A` Primary + `SCADA-B` Hot-Standby):** Dedicated sync link + neutral gateway witness prevents split-brain. **Check Socket Budget:** Both S600+ units and the S7-1500R must allow concurrent connections from `SCADA-A`, `SCADA-B`, `Valid8™`, and the Engineering Workstation (`≥ 6` TCP sockets).
2. **S7-1500R on MRP PROFINET Ring:** If one CPU fails or one PROFINET cable is cut, the ring heals `< 200 ms` and the backup CPU takes over seamlessly.
3. **Gas Chromatograph Connection:** Use dual serial/Ethernet outputs from the GC (or poll from S600+ #1 and pass composition redundantly to S600+ #2 over Ethernet/PLC fallback—never double-master one RS-485 pair!).
4. **NTP Clock Synchronization:** One master NTP clock syncs `SCADA-A/B`, `S7-1500R`, `S600+ #1/#2`, and managed switches to UTC so `06:00` Gas Day reports reconcile cleanly.
5. **Hardwired ESD Interlocks:** Emergency Shutdown from the platform DCS enters `ET 200SP` / relay logic via `24 VDC NC` hardwired contacts—**never** rely on Ethernet/SCADA for safety trips!

### 3. Four-Level ISA-101 High-Performance HMI Screen Hierarchy
1. **Level 1 — Skid Overview:** Whole-skid KPIs (Total Station Mass/Energy Flow, Active Stream `1/2` Duty/Standby state, Current Gas Day totals, Valid8™ green/red Pass/Fail banner, Active Unacknowledged Alarms summary, System Comms Health bar). Muted grey background; analog range bars with normal operating bands.
2. **Level 2 — Process Mimics:**
   - *Screen 2A: Gas Metering Streams 1 & 2* (live $P, T, \Delta P$, Ultrasonic/Orifice diagnostics, MOV positions, Gas Chromatograph CV/SG/$Z$ live table).
   - *Screen 2B: Auto-Sampler & Conditioning Skid* (grab count, sample cylinder fill `%`, fast-loop flow, purge status).
   - *Screen 2C: ESD / Interlock & Cause-and-Effect Status* (live green/red interlock permissives—invaluable during commissioning!).
3. **Level 3 — Parameterized UDT Faceplates (Popups):**
   - `FP_MOV`: Auto/Man, Open/Close cmd, `ZSO`/`ZSC` states, transit timer bar, active interlock reason.
   - `FP_AI_Transmitter`: Live PV + raw mA/HART status, HH/H/L/LL alarm thresholds, maintenance override/substitute value (RBAC-locked with audit reason).
   - `FP_StreamSeq`: Current `CASE` state text (`"Step 20: Opening Inlet MOV"`) + step timer + Reset.
4. **Level 4 — Engineering, Verification & Reporting:**
   - **Proserv Valid8™ Verification Screen:** Flow Computer vs. Independent Check Calculation side-by-side (`Dev < 0.001%`, one-click verification log).
   - **Dynamic Uncertainty Envelope** & **GC Calibration / Audit Trail** + **Gas Day / Hourly PDF/CSV Reports** + **Comms & Hardware Diagnostics** (CPU load, MRP ring status, UPS battery, switch port link states).

### 4. Tag Polling Groups (Scan Classes) & Watchdog Logic
- **Fast (`250 ms`):** MOV `ZSO/ZSC` states, prover/sampler grab pulses, ESD/interlock trips.
- **Standard (`1000 ms`):** Line $P, T, \Delta P$, mass/volume/energy rates, Valid8™ inputs.
- **Slow (`10–30 s`):** GC molar percentages ($C_1\text{–}C_{6+}, N_2, CO_2$), lifetime non-resettable totals, switch/UPS/CPU diagnostics.
- **Historian:** Swinging-door / `±0.1%` deadband compression + local **Store-and-Forward** disk buffer on each SCADA collector.
- **Watchdog:** Each S600+ and S7-1500R exposes an incrementing 1-second heartbeat; SCADA verifies heartbeat change `< 5 s` AND driver quality `Good`. On failure: force `####` Bad-Quality overlays, trigger high-priority Comms Loss alarm, and suppress automated report sign-off.

### 5. Three Critical FAT Tests to Prove SCADA-to-Hardware Resilience
1. **Test 1 — SCADA Primary Failover & Historian Continuity:** While trends are logging and a simulated gas flow is running, pull the network/power plug on `SCADA-A`. *Pass Criteria:* `SCADA-B` assumes Active control within `< 5 s`, Operator Workstations automatically rebind without manual restart, zero lost alarms, and SQL Store-and-Forward backfills the trend gap cleanly.
2. **Test 2 — Frozen Application vs. Cable Pull Watchdog Test:**
   - *(a)* Unplug Ethernet cable from `S600+ #1`: HMI must show `Bad Quality / ####` and raise `ALM_S600_1_CommsLoss` within `5 s` while `S600+ #2` and `S7-1500R` remain unaffected.
   - *(b)* Simulate/freeze the `40001` heartbeat register while keeping Ethernet connected: SCADA must raise `ALM_S600_1_AppFrozen` within `5 s` and flag tags `Bad` (proving it never displays stale fiscal numbers silently!).
3. **Test 3 — S7-1500R CPU Failover & PROFINET MRP Ring Break:** Switch `CPU A` to `STOP` during an active stream changeover sequence, then break one leg of the PROFINET ring to `ET 200SP`. *Pass Criteria:* `CPU B` takes over seamlessly (`< 200 ms`), MOV outputs stay energized without chattering/dropping, and SCADA displays the MRP ring redundancy alarm immediately.

### 6. Troubleshooting Considerations
- **Symptom: Valid8™ reports a small `0.3%` discrepancy against S600+ #1:** Check whether both use identical **base conditions** (`15 °C / 1.01325 bara` vs `60 °F / 14.73 psia`), identical `barg→bara` atmospheric offset, or whether GC composition updated on S600+ while Valid8™ polled stale composition.
- **Symptom: Operator Workstation 2 shows stale alarms after switch failover:** Check firewall multicast/sync rules between `SCADA-A` and `SCADA-B` and verify `SCADA-A` and `SCADA-B` NTP clocks match within `< 100 ms`.


---
---

## EXERCISE 1 WORKED SOLUTION: PLC-Based Tank / Surge Vessel Monitoring & Control System

### 1. System Overview & I/O Allocation

| Tag | Device / Signal | Type | Fail-Safe / Range |
| :--- | :--- | :--- | :--- |
| `LT-101` | Radar Level Transmitter | `4–20 mA` AI (+ HART) | `0.0–10.0 m` (`0..27648` raw) |
| `LSHH-101` | Independent High-High Level Switch | `24 VDC` DI (**`NC`**) | `1 = Healthy`, `0 = HH Trip / Wire Break` |
| `LSLL-102` | Independent Low-Low Level Switch | `24 VDC` DI (**`NC`**) | `1 = Healthy`, `0 = LL Trip / Wire Break` |
| `XV-101` | Inlet Motor Operated Valve (MOV) | DO (`Open/Close`) + `ZSO/ZSC` DI | Fail-Safe command closes on `LSHH` |
| `P-101A / B` | Duty/Standby Discharge Pumps | DO (`Run`) + `Run_FB` DI + `Ovrld_OK` (`NC`) | Stop on `LSLL` or `LT-101` fault |

---

### 2. `4–20 mA` Analog Scaling + Wire-Break / Over-Range Fault Logic

Since `4–20 mA` spans `16 mA` across `0..27648` counts, resolution = **`27648 / 16 = 1728 counts/mA`**.
- **Under-range / Wire-Break Fault (`< 3.6 mA` per NAMUR NE43):**
  - `3.6 mA` = `0 - (0.4 × 1728) = -691` counts (covers both gradual signal drop `< 3.6 mA` and Siemens card wire-break `16#8000 = -32768`).
- **Over-range / Short-Circuit Fault (`> 21.0 mA`):**
  - `21.0 mA` = `27648 + (1.0 × 1728) = 29376` counts (covers saturation up to `32767`).

**SCL Function (`FC_ScaleAnalog_4_20mA` or `FB_AnalogInput` with 500 ms debounce timer):**
```iecst
// 1. Check raw ADC fault bands (debounce 500 ms in calling FB to prevent transient spikes)
#rawFault := (#iRawCount < -691) OR (#iRawCount > 29376);

IF #rawFault THEN
    #qFault := TRUE;
    // Clamp or hold last valid / force safe fallback value; NEVER pass -25% into control!
    #qScaled_m := #statLastGoodVal;
ELSE
    #qFault := FALSE;
    // Clamp slight normal under/over-shoot (3.6..4.0 mA -> 0.0 m; 20.0..21.0 mA -> 10.0 m)
    #normFrac := INT_TO_REAL(#iRawCount) / 27648.0;
    #normFrac := LIMIT(MN := 0.0, IN := #normFrac, MX := 1.0);
    #qScaled_m := #normFrac * (#iEU_Max - #iEU_Min) + #iEU_Min; // 0.0 to 10.0 m
    #statLastGoodVal := #qScaled_m;
END_IF;
```
**Fail-Safe Reaction if `LT-101` Faults (`#qFault = TRUE`):** Raise `ALM_LT101_SensorFault`, **inhibit automatic Lead/Lag start** based on bad `LT-101`, and rely on independent hardwired `LSHH-101` / `LSLL-102` (`NC`) switches for vessel protection (or trip safely per FDS!).

---

### 3. Level Control Bands, Hysteresis & Independent Safety Trips

```
 10.0 m ─── Tank Top
  9.0 m ─── [LSHH-101 / Soft HH >= 9.0m] ──► TRIP: Close Inlet MOV XV-101 (Latched Reset!)
  8.0 m ─── [Lag Pump Start >= 8.0m]     ──► Start BOTH Duty + Standby Pumps (Stop Lag @ 5.5m)
  6.5 m ─── [Duty Pump Start >= 6.5m]    ──► Start Duty Pump (Hysteresis band 2.5m <-> 6.5m!)
  2.5 m ─── [Duty Pump Stop  <= 2.5m]    ──► Stop Duty Pump (Anti-chatter 4.0m deadband)
  1.0 m ─── [LSLL-102 / Soft LL <= 1.0m] ──► TRIP: Stop BOTH Pumps immediately (Dry-run protection, Latched!)
  0.0 m ─── Tank Bottom
```

**Key Control & Safety Rules:**
1. **Duty/Standby Alternation:** Swap Duty assignment (`P-101A ↔ P-101B`) every time level drops below `2.5 m` (clean stop) or after `X` run-hours imbalance, AND **fail-over automatically** within `3 s` if the Duty pump trips on overload or fails `Run_FB`.
2. **Lag Pump Hysteresis:** Start Lag pump at `>= 8.0 m`, stop Lag pump at `<= 5.5 m` (never stop Lag at `7.99 m` or it will chatter rapidly!).
3. **Dual-Layer Trips (`NC` Switch OR Soft `LT-101`):**
   - `HH_Trip := (NOT iLSHH_101_OK) OR (NOT ltFault AND (level >= 9.0))` → latches `XV-101` closed + raises `PAHH/LSHH` alarm until operator Reset.
   - `LL_Trip := (NOT iLSLL_102_OK) OR (NOT ltFault AND (level <= 1.0))` → latches `P-101A` and `P-101B` stopped + raises `LSLL` alarm until operator Reset. *(Even better: wire `LSHH-101` and `LSLL-102` via hardwired interposing safety relays in series with `XV-101` Close / Pump Stop so protection holds even if the PLC freezes!)*

---

### 4. TIA Portal Architecture (`OB`, `FB`, `FC`, `DB`, `UDT`)

| Block Type | Block Name | Purpose & Memory |
| :--- | :--- | :--- |
| **`UDT`** | `UDT_Analog`, `UDT_Pump`, `UDT_MOV` | Standard HMI/SCADA faceplates + status/alarm structures |
| **`OB1`** | `Main` | Calls `FB_VesselControl`, `FB_MOV_XV101`, `FB_PumpCtrl` instances |
| **`OB100`** | `Startup` | Clears auto-start latches (`Reset` safe states on power-up—never auto-start pumps!) |
| **`OB82 / OB86`** | `DiagInterrupt` / `RackFault` | Captures AI wire-break or ET 200SP drop; sets `IO_Healthy := FALSE` |
| **`FC`** | `FC_ScaleAnalog` | Stateless `0..27648` linear scaling + `-691 / 29376` fault bounds check |
| **`FB`** | `FB_AnalogInput` | Instance DB holds `500 ms` fault debounce `TON`, `statLastGood`, alarm hysteresis |
| **`FB`** | `FB_PumpControl` | Instance DB holds `Run_FB` `3 s` watchdog `TON`, run-hours counter, Auto/Man mode, fault latch |
| **`FB`** | `FB_MOV_Control` | Instance DB holds `ZSO/ZSC` transit timeout, `ZSO AND ZSC` contradiction alarm |
| **`FB`** | `FB_TankSequencer` | Orchestrates Duty/Standby alternation, `2.5–6.5–8.0 m` bands, and `HH/LL` trip latches (embeds pumps/valves as **Multi-Instance DBs**!) |
| **`DB`** | `DB_SCADA_IF` / `DB_Vessel_IDB` | Single clean interface DB exposed via OPC UA / HMI |

---
---

## EXERCISE 5 WORKED SOLUTION: Valve + Booster Pump Sequence (`0 → 10 → 20 → 30 → 99`)

### 1. State Diagram & Safety Conditions

```
  [0: IDLE] ──(StartCmd & Permissives & !Fault)──► [10: OPEN SUCTION & DISCHARGE VALVES]
     ▲                                                         │
     │ (Reset & !Fault)                      (Suc_ZSO AND Dis_ZSO within 15s)
     │                                                         ▼
  [99: FAULT / SAFE STOP] ◄──(15s Timeout OR Contradiction)── [20: START BOOSTER PUMP]
     ▲                                                         │
     └────────(Trip / Valve Lost / Pump FB Lost)──────────────┴──(Pump_RunFB within 15s)──► [30: RUNNING]
```

### 2. Complete Production-Grade SCL Implementation (`FB_BoosterPumpSeq`)

```iecst
// Continuous Limit-Switch Contradiction Monitoring (Active in ALL states!)
#statSucValveContradict := #iSuc_ZSO AND #iSuc_ZSC;
#statDisValveContradict := #iDis_ZSO AND #iDis_ZSC;
#tValveContradict(IN := #statSucValveContradict OR #statDisValveContradict, PT := T#2s); // 2s debounce

// Global Step Timeout Timer: active during transition states 10, 20, and 40 (stopping)
#tStepTimeout(IN := (#statState = 10) OR (#statState = 20) OR (#statState = 40), PT := T#15s);

// Immediate Fault Escalation from ANY operational state
IF #tValveContradict.Q THEN
    #statFaultCode := 101; // Contradictory ZSO & ZSC
    #statState := 99;
ELSIF #tStepTimeout.Q THEN
    #statFaultCode := #statState; // Captures exact step (10, 20, or 40) that timed out!
    #statState := 99;
ELSIF (#statState <> 0) AND (#statState <> 99) AND (#iInterlockTrip OR NOT #iPumpOvrld_OK) THEN
    #statFaultCode := 102; // Process Interlock or Motor Overload Trip
    #statState := 99;
END_IF;

// State Machine
CASE #statState OF
    0: // IDLE / STOPPED
        #qCmd_PumpRun  := FALSE;
        #qCmd_SucOpen  := FALSE;
        #qCmd_DisOpen  := FALSE;
        #qAlarm_Fault  := FALSE;

        // Permissive: Valves confirmed closed (or ready), no trips, Start rising edge
        IF #iStartPulse AND #iPermissiveOK AND NOT #iInterlockTrip AND #iPumpOvrld_OK THEN
            #statFaultCode := 0;
            #statState := 10;
        END_IF;

    10: // OPEN SUCTION & DISCHARGE VALVES FIRST (Never dead-head or cavitate pump!)
        #qCmd_PumpRun := FALSE;
        #qCmd_SucOpen := TRUE;
        #qCmd_DisOpen := TRUE;

        IF #iSuc_ZSO AND #iDis_ZSO THEN
            #statState := 20;
        END_IF;

    20: // START BOOSTER PUMP & WAIT FOR RUN FEEDBACK (15s watchdog active)
        #qCmd_SucOpen := TRUE;
        #qCmd_DisOpen := TRUE;
        #qCmd_PumpRun := TRUE;

        IF #iPump_RunFB THEN
            #statState := 30;
        END_IF;

    30: // RUNNING (Continuous verification: if valve leaves ZSO or pump FB drops -> Fault!)
        #qCmd_SucOpen := TRUE;
        #qCmd_DisOpen := TRUE;
        #qCmd_PumpRun := TRUE;

        IF NOT #iSuc_ZSO OR NOT #iDis_ZSO OR NOT #iPump_RunFB THEN
            #statFaultCode := 103; // Lost Valve Open or Pump Run Feedback while running
            #statState := 99;
        ELSIF #iStopCmd THEN
            #statState := 40; // Controlled stop: stop pump first, then close valves
        END_IF;

    40: // CONTROLLED SHUTDOWN (Stop pump before closing valves to avoid water hammer!)
        #qCmd_PumpRun := FALSE;
        IF NOT #iPump_RunFB THEN
            #qCmd_SucOpen := FALSE;
            #qCmd_DisOpen := FALSE;
            IF #iSuc_ZSC AND #iDis_ZSC THEN
                #statState := 0;
            END_IF;
        END_IF;

    99: // FAULT / SAFE SHUTDOWN (Latched until Operator Reset!)
        #qCmd_PumpRun := FALSE;
        #qCmd_SucOpen := FALSE;
        #qCmd_DisOpen := FALSE;
        #qAlarm_Fault := TRUE;

        IF #iResetCmd AND NOT #tValveContradict.Q AND NOT #iInterlockTrip AND #iPumpOvrld_OK THEN
            #statFaultCode := 0;
            #qAlarm_Fault  := FALSE;
            #statState := 0;
        END_IF;

ELSE
    #statState := 99;
END_CASE;
```

**Why This Code Impresses Senior Controls Engineers:**
1. **`2 s` Debounce on `ZSO AND ZSC`:** Prevents false contradiction alarms from brief mechanical bounce during stroke start/end, while catching stuck switches/wiring shorts immediately.
2. **State `40` Controlled Shutdown:** Stops the pump *before* closing the discharge/suction valves—directly preventing dead-heading and **water hammer** (connecting cleanly to your real-world surge protection background!).
3. **Diagnostic `#statFaultCode`:** SCADA knows immediately whether the failure was `Step 10 Valve Timeout`, `Step 20 Pump Start Timeout`, `101 Limit Switch Contradiction`, or `103 Mid-Run Feedback Loss`.
