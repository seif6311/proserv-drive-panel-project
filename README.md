# Synchronized 3-Drive Line — PROFIdrive, Dancer Tension PID & Panel CAD

A complete industrial automation portfolio project built in **TIA Portal V20 + PLCSIM**, **SIMATIC WinCC Runtime Advanced**, and **IEC 60617 AutoCAD panel schematics** (`DWG` / `DXF` / `PDF`).

It simulates a **3-Drive Continuous Winding / Extrusion Line**:
- **Drive 1 — Main Capstan (Line Master):** Master speed reference (`0–100%` = `0..1500 RPM` = `0..16384` PROFIdrive).
- **Drive 2 — Feeder (Ratio Follower):** Tracks `Master × Feeder_Ratio` (`0.80–1.20`).
- **Drive 3 — Take-Up Winder (Follower + Dancer PID Trim):** Master feedforward + `PID_Compact` trim (`-15% .. +15%`) from a `4–20 mA` dancer arm position sensor (`LT_Dancer`, target `50.0%`).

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

## System Architecture

```text
[S7-1500 CPU 1515-2 PN] ── Standard Telegram 1 (STW1/ZSW1) ──► Drive 1: Master Capstan (Addr 10)
     │  OB1:  Auto-clear Stop, OFF3 Interlock, 3× FB_PROFIdrive_Axis  ├──► Drive 2: Feeder Ratio (Addr 11)
     │  OB30: 50 ms FC_Scale_Dancer + PID_Compact + 3× FB_DriveSim    └──► Drive 3: Take-Up + PID (Addr 12)
     │  OB86: Bus/Station Failure → Synchronous OFF3 Quick Stop
     ▼
[WinCC Runtime Advanced HMI] (Addr 2: 01_Line_Overview + 02_Diagnostics)
```

---

## Repository Contents

| Folder / File | Description |
| :--- | :--- |
| [`plc_program/`](plc_program/) | TIA Portal V20 `.scl` & `.db` sources (`DB_LineData`, `FB_PROFIdrive_Axis`, `FB_DriveSim`, `FC_Scale_Dancer`, `OB1`, `OB30`, `OB86`) |
| [`hmi/`](hmi/) | Running WinCC Runtime screenshot, screen summary & stacked status-circle guide (`Red > Green > Grey`) |
| [`cad_drawings/`](cad_drawings/) | 4× ISO A3 IEC 60617 schematics (`.dxf`, `.dwg`, `.png`) + combined 4-page `.pdf` |
| [`docs/panel-layout/4-sheet-schematics.md`](docs/panel-layout/4-sheet-schematics.md) | Sheet-by-sheet electrical design notes & component summary |
| [`docs/FAT_Checklist_and_Test_Scenarios.md`](docs/FAT_Checklist_and_Test_Scenarios.md) | Factory Acceptance Test (FAT) protocol & `STW1/ZSW1` quick reference |
| [`generate_schematics.py`](generate_schematics.py) | Editable Python (`ezdxf` + `matplotlib`) script to regenerate all 4 DXF/PDF/PNG sheets |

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
