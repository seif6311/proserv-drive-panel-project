# S7-1500 I/O List — Project 1 (3-Drive PROFIdrive Line)

**Controller:** Siemens SIMATIC S7-1500 `CPU 1515-2 PN` (`6ES7 515-2AM02-0AB0`)  
**Drawing Reference:** `P1-EL-003` (`cad_drawings/Sheet_03_S7_1500_IO_and_Dancer_Sensor.dxf`)

## Digital Inputs — Slot 2: `DI 16×24VDC HF` (`6ES7 521-1BH00-0AB0`)

| PLC Addr | Tag (`DB_LineData` / Symbol) | Signal Type | Field Device | Terminal | Fail-Safe State | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `I 0.0` | `EStop_OK_NC` | 24 VDC `NC` | `-K1` Pilz PNOZ s4 (`31-32` FB) | `-X1:1` | `0` = Tripped | Dual-channel E-Stop drops STO CH1/CH2 + triggers `OFF3` |
| `I 0.1` | `WireBreak_NC` | 24 VDC `NC` | Dancer Wire-Break Limit Switch | `-X1:2` | `0` = Tripped | Opens `STW1.Bit 2` (`OFF3`) across all 3 drives in 1 scan |
| `I 0.2` | `Line_Start_PB` | 24 VDC `NO` | Local Start Pushbutton | `-X1:3` | `0` = Released | OR'd with HMI `START LINE` button |
| `I 0.3` | `Line_Stop_PB` | 24 VDC `NC` | Local Stop Pushbutton | `-X1:4` | `0` = Stop | Triggers controlled `OFF1` ramp stop |
| `I 0.4` | `Fault_Reset_PB` | 24 VDC `NO` | Local Reset Pushbutton | `-X1:5` | `0` = Released | Sends `STW1.Bit 7` acknowledge pulse |
| `I 0.5` | `PSU1_OK` | 24 VDC `NO` | `-G1` SITOP PSU8200 Dry Contact | `-X1:6` | `0` = PSU Fault | Alarms HMI without dropping control power |
| `I 0.6` | `PSU2_OK` | 24 VDC `NO` | `-G2` SITOP PSU8200 Dry Contact | `-X1:7` | `0` = PSU Fault | Alarms HMI (redundant PSU monitoring) |
| `I 0.7` | `Panel_Door_SW` | 24 VDC `NC` | Cabinet Door Interlock Switch | `-X1:8` | `0` = Door Open | Warning alarm / maintenance status |

## Digital Outputs — Slot 3: `DQ 16×24VDC / 0.5A` (`6ES7 522-1BH01-0AB0`)

| PLC Addr | Tag / Symbol | Load Type | Field Device | Terminal | Fail-Safe State | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Q 0.0` | `Lamp_Run_Green` | 24 VDC LED | Panel / Stack Light Green | `-X2:1` | `0` = OFF | ON when all 3 drives report `ZSW1.Bit 2 = 1` |
| `Q 0.1` | `Lamp_Fault_Red` | 24 VDC LED | Panel / Stack Light Red | `-X2:2` | `0` = OFF | ON when any drive fault, `Dancer_Fault`, or `Bus_Fault_OB86` |
| `Q 0.2` | `Horn_Alarm` | 24 VDC Piezo | Cabinet Audible Alarm | `-X2:3` | `0` = OFF | Pulses on new unacknowledged trip until reset |

## Analog Inputs — Slot 4: `AI 8×U/I HS` (`6ES7 531-7KF00-0AB0`)

| PLC Addr | Tag | Range | Raw Counts | Field Device | Terminal | Fail-Safe Action |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `IW 64` | `LT_Dancer` (`Dancer_Raw_Sim`) | `4–20 mA` | `0 .. 27648` | Dancer Arm Position Transmitter (2-wire) | `-X4:1/2/SH` | `< -691` or `> 29376` → `Dancer_Fault := TRUE`, `PID_Compact` drops to Manual (`0.0%` trim) |

> **Shielding Note:** Twisted shielded pair (`2×0.5 mm²`) terminated at `-X4:SH` knife-disconnect block with **single-point shield earth** inside the panel only (field end insulated to prevent ground loops).
