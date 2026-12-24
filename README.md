# Synchronized 3-Drive Line — PROFIdrive, Dancer Tension PID & Panel CAD

> **📄 Quick Executive View:** [**Download 1-Page PDF Case Study**](docs/Project_1_Case_Study_1Page.pdf) · [**System Architecture**](docs/diagrams/system_architecture.png) · [**4-Sheet Panel CAD PDF**](cad_drawings/3_Drive_Panel_Schematics.pdf)

A complete industrial automation portfolio project built in **TIA Portal V20 + PLCSIM**, **SIMATIC WinCC Runtime Advanced**, and **IEC 60617 AutoCAD panel schematics** (`DWG` / `DXF` / `PDF`).

It simulates a **3-Drive Continuous Winding / Extrusion Line**:
- **Drive 1 — Main Capstan (Line Master):** Master speed reference (`0–100%` = `0..1500 RPM` = `0..16384` PROFIdrive).
- **Drive 2 — Feeder (Ratio Follower):** Tracks `Master × Feeder_Ratio` (`0.80–1.20`).
- **Drive 3 — Take-Up Winder (Follower + Dancer PID Trim):** Master feedforward + `PID_Compact` trim (`-15% .. +15%`) from a `4–20 mA` dancer arm position sensor (`LT_Dancer`, target `50.0%`).

---

## System Architecture

![System Architecture — Synchronized 3-Drive PROFIdrive Line](docs/diagrams/system_architecture.png)

---

## Live WinCC Runtime Advanced HMI

![SIMATIC WinCC Runtime Advanced — 01_Line_Overview Running](hmi/01_Line_Overview_Running.png)

*Master at `40.0%`, Feeder Ratio (`×1.05`) at `42.0%`, Take-Up holding Dancer steady at `50.0%` (`+0.0%` PID trim) with all 3 drives running.*

---

## 4-Sheet IEC 60617 Electrical Panel Schematics (`P1-EL-001 .. 004`)

Full combined files: **[PDF (4 pages)](cad_drawings/3_Drive_Panel_Schematics.pdf)** · **[AutoCAD DWG](cad_drawings/3_Drive_Panel_All_4_Sheets.dwg)** · **[DXF](cad_drawings/3_Drive_Panel_All_4_Sheets.dxf)** · **[Generator Script](generate_schematics.py)**

| Sheet 1 — `400 VAC` Power, 3× VFDs & `STO` | Sheet 2 — Redundant `24 VDC` PSU & Selective Fusing |
| :---: | :---: |
| [![Sheet 1](cad_drawings/Sheet_01_400VAC_Power_and_STO.png)](cad_drawings/Sheet_01_400VAC_Power_and_STO.dxf) | [![Sheet 2](cad_drawings/Sheet_02_24VDC_Redundant_PSU_and_Fusing.png)](cad_drawings/Sheet_02_24VDC_Redundant_PSU_and_Fusing.dxf) |

| Sheet 3 — `S7-1500` I/O & `4–20 mA` Dancer Sensor | Sheet 4 — `PROFIBUS / PROFINET` Bus Topology |
| :---: | :---: |
| [![Sheet 3](cad_drawings/Sheet_03_S7_1500_IO_and_Dancer_Sensor.png)](cad_drawings/Sheet_03_S7_1500_IO_and_Dancer_Sensor.dxf) | [![Sheet 4](cad_drawings/Sheet_04_PROFIBUS_PROFINET_Topology.png)](cad_drawings/Sheet_04_PROFIBUS_PROFINET_Topology.dxf) |

---

## Engineering Documentation (`docs/`)

| Document | Contents |
| :--- | :--- |
| [**1-Page PDF Case Study**](docs/Project_1_Case_Study_1Page.pdf) | Printable recruiter summary (architecture, HMI, highlights, 4-sheet CAD) |
| [**I/O List (MD)**](docs/IO_List.md) · [**CSV**](docs/IO_List.csv) | Complete S7-1500 DI/DQ/AI allocation, terminals (`-X1/-X2/-X4`), fail-safe states |
| [**PROFIdrive Telegram 1 Map**](docs/PROFIdrive_Telegram_Map.md) | Node addresses (`1, 2, 10, 11, 12`), `STW1`/`ZSW1` bit-level map, scaling |
| [**Cause & Effect (C&E) Matrix**](docs/Cause_and_Effect_Matrix.md) | Fault/safety causes mapped to `STO`, `OFF3`, `PID_Compact` Manual hold, alarms |
| [**FAT Checklist & Test Scenarios**](docs/FAT_Checklist_and_Test_Scenarios.md) | 8 verification scenarios covering normal sync, disturbances & injected faults |
| [**Demo Script & CV Bullets**](docs/Demo_Script_and_CV_Bullets.md) | 3-minute screen-recording storyboard + ready-to-paste CV bullets |
| [**4-Sheet CAD Notes**](docs/panel-layout/4-sheet-schematics.md) | Electrical panel schematic breakdown & regeneration guide |

---

## Exported PLC Code (`plc_program/`)

All blocks are exported as readable, TIA Portal V20-importable **`.scl` / `.db`** sources so recruiters can review the logic directly in GitHub without opening a `.ap20` archive:

- [`DB_LineData.db`](plc_program/DB_LineData.db) · [`FC_Scale_Dancer.scl`](plc_program/FC_Scale_Dancer.scl) · [`FB_PROFIdrive_Axis.scl`](plc_program/FB_PROFIdrive_Axis.scl) · [`FB_DriveSim.scl`](plc_program/FB_DriveSim.scl) · [`OB1_Main.scl`](plc_program/OB1_Main.scl) · [`OB30_CyclicInterrupt.scl`](plc_program/OB30_CyclicInterrupt.scl) · [`OB86_RackOrStationFailure.scl`](plc_program/OB86_RackOrStationFailure.scl)
- Setup instructions: [`plc_program/README.md`](plc_program/README.md)

---

## Key Engineering Highlights

1. **Standardized PROFIdrive Control:** Reusable `FB_PROFIdrive_Axis` handles `STW1/ZSW1` bit mapping, `Bit 10` (PLC Control) enforcement, `OFF3` quick stop, and fault reset pulses.
2. **Deterministic Tension Control:** `50 ms` `OB30` loop scales `LT_Dancer` (`4–20 mA`) with wire-break detection (`< -691` / `> 29376`) and drops `PID_Compact` safely to Manual (`0.0%` trim) on sensor fault.
3. **Hardware-Free Simulation:** `FB_DriveSim` models 1st-order ramp lag, `OFF3` deceleration, and fault injection directly in **PLCSIM**.
4. **Sticky-Stop Fix:** `OB1` auto-clears `Line_Stop` so HMI `SetBit` buttons never lock out subsequent restarts.
5. **IEC 60617 Panel CAD:** 4-sheet A3 drawing set with `360°` EMC glands, dual-channel `STO` safety relay, redundant `24 VDC` PSUs with selective electronic fusing, knife-disconnect analog terminals, and active bus terminators.

---

## License

MIT — see [LICENSE](LICENSE).
