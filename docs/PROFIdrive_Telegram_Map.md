# PROFIdrive Standard Telegram 1 (`PPO3`) Register & Bit Map

**Drawing Reference:** `P1-EL-004` (`cad_drawings/Sheet_04_PROFIBUS_PROFINET_Topology.dxf`)  
**FB Implementation:** [`plc_program/FB_PROFIdrive_Axis.scl`](../plc_program/FB_PROFIdrive_Axis.scl)

---

## Bus Node Address Table

| Address | Device Tag | Hardware | Role | Cyclic PZD |
| :---: | :--- | :--- | :--- | :--- |
| **`1`** | `PLC_1` | `S7-1500 CPU 1515-2 PN` | IO Controller / Bus Master | `OB1` + `OB30 (50 ms)` |
| **`2`** | `HMI_1` | `KTP700 / WinCC Runtime Adv.` | Operator Interface | `DB_LineData` tags |
| **`10`** | `DRIVE 1` (`-U1`) | `SINAMICS G120 (CU250S-2)` | Capstan — Line Master (`7.5 kW`) | Telegram 1 (`4 B Out / 4 B In`) |
| **`11`** | `DRIVE 2` (`-U2`) | `SINAMICS G120 (CU250S-2)` | Feeder — Ratio Follower (`5.5 kW`) | Telegram 1 (`4 B Out / 4 B In`) |
| **`12`** | `DRIVE 3` (`-U3`) | `SINAMICS G120 (CU250S-2)` | Take-Up — PID Trim Follower (`5.5 kW`) | Telegram 1 (`4 B Out / 4 B In`) |

---

## Cyclic Data Words (Standard Telegram 1 — `2 PZD`)

| Direction | Word | Name | Data Type | Scaling / Value |
| :--- | :--- | :--- | :--- | :--- |
| PLC → VFD | `PZD1` | **`STW1`** (Control Word 1) | `WORD` | `16#047E` = Standby · `16#047F` = RUN |
| PLC → VFD | `PZD2` | **`NSOLL_A`** (Speed Reference) | `INT` | `0 .. 16384` = `0.0 .. 100.0%` (`0 .. 1500 RPM`) |
| VFD → PLC | `PZD1` | **`ZSW1`** (Status Word 1) | `WORD` | Decoded bits below |
| VFD → PLC | `PZD2` | **`NIST_A`** (Actual Speed) | `INT` | `0 .. 16384` = `0.0 .. 100.0%` (`0 .. 1500 RPM`) |

---

## `STW1` Control Word Bit Mapping (PLC → Drive)

| Bit | Value in `16#047E` | Value in `16#047F` | Function | Project Logic |
| :---: | :---: | :---: | :--- | :--- |
| `0` | `0` | **`1`** | ON / OFF1 (Normal Ramp) | Set when `iEnable AND iStartCmd AND NOT qFault AND iQuickStop_NC` |
| `1` | `1` | `1` | No Coast Stop (`OFF2`) | Held `1` for normal operation |
| `2` | `1` | `1` | No Quick Stop (`OFF3`) | Dropped to **`0`** on E-Stop, Wire-Break, Drive Fault, or `OB86` |
| `3` | `1` | `1` | Enable Operation | Held `1` |
| `4` | `1` | `1` | Enable Ramp-Function Generator | Held `1` |
| `5` | `1` | `1` | Continue Ramp-Function Generator | Held `1` |
| `6` | `1` | `1` | Enable Speed Setpoint | Held `1` |
| `7` | `0` | `0` / pulse `1` | Fault Acknowledge | Pulsed `1` when operator presses **`FAULT RESET`** |
| `10` | **`1`** | **`1`** | **Control by PLC** | **MUST ALWAYS BE `1`** — drive ignores `Bit 0` if `Bit 10 = 0` |

## `ZSW1` Status Word Bit Mapping (Drive → PLC)

| Bit | Signal in `FB_PROFIdrive_Axis` | HMI Tag (`DB_LineData`) | Meaning |
| :---: | :--- | :--- | :--- |
| `1` | `qReadyToRun` | `DriveX_Ready` | Ready to operate (no fault) |
| `2` | `qRunning` | `DriveX_Run` | Operation enabled → **Green** status circle |
| `3` | `statDriveFlt` | `DriveX_Flt` | Fault active → **Red** status circle (highest priority) |
| `7` | `qWarning` | `DriveX_Warn` | Motor/Drive warning active |
