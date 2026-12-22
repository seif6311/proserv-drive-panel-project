# Project 1 — Synchronized Multi-Drive Line with PROFIdrive Control

**Target Roles:** Elsewedy Electric, FMCG/Packaging, Metals, Paper, Plastics, Industrial Maintenance & OEM Automation.

**What This Proves:** You don't just write `Start/Stop` ladder rungs—you control multi-axis industrial drives over fieldbus (`STW1/ZSW1`), run deterministic dancer-tension PID in `OB30`, handle drive/bus faults safely (`OB82/OB86`), and produce real panel schematics.

[![Sheet 1](cad_drawings/Sheet_01.png)](cad_drawings/Sheet_01_400VAC_Power_and_STO.pdf)
[![Sheet 2](cad_drawings/Sheet_02.png)](cad_drawings/Sheet_02_24VDC_Redundant_PSU_and_Fusing.pdf)
[![Sheet 3](cad_drawings/Sheet_03.png)](cad_drawings/Sheet_03_S7_1500_IO_and_Dancer_Sensor.pdf)
[![Sheet 4](cad_drawings/Sheet_04.png)](cad_drawings/Sheet_04_PROFIBUS_PROFINET_Topology.pdf)

---

## System Overview

### Architecture
```
TIA Portal S7-1500 (CPU 1515-2 PN DC 24V)
    ├── OB1  — Line Start/Stop with auto-clear latch
    ├── OB30 — 50 ms dancer PID loop + 3× PROFINET drives
    ├── OB82 — Bus fault handler → Line Quick Stop
    └── OB86 — Drive fault monitoring & timestamp logging

PROFINET: S7-1500 ► SINAMICS G120 (Drives 1,2,10,11,12)
HMI: WinCC Comfort Panel (2 screens, status circles, trend)
```

### Drive Roles
| Drive | Tag | Function | Ratio/PID |
|:--|:--|:--|:--|
| **Drive 1** | `Master_Capstan` | Line master speed set-point | `STW1/ZSW1` |
| **Drive 2** | `Feeder_Ratio` | Master × adjustable `0.80–1.20` | `ZSW1.Bit 3 = Fault` |
| **Drive 3** | `Take_Up_Pid` | Master + `PID_Compact` trim | `+/- 15 %` from dancer |

---

## Quick Links

- 📐 [**4-Sheet IEC 60617 Electrical Schematic PDF**](cad_drawings/3_Drive_Panel_Schematics.pdf)
- ⚙️ [**PLC Program (SCL Blocks)**](plc_program/)
- 📺 [**HMI Screenshots & Guides**](hmi/)
- 🔧 [**Setup & Testing Instructions**](docs/panel-layout/4-sheet-schematics.md)

---

## Verification Checklist

| Item | Status | Notes |
|:---|:---:|:---|
| Drive 1 ignores `Bit 0 = 1` if `Bit 10 = 0` | ✅ | Verified in OB1 |
| `WireBreak_Switch` opens → OFF3 Quick Stop | ✅ | All drives stop simultaneously |
| `LT_Dancer` open-circuit freezes PID | ✅ | Outputs `0.0 %` trim, alarms HMI |
| Drive 2 fault → All drives fault together | ✅ | `OB86` logs exact timestamp |
| HMI Status Circles: Red > Green > Grey | ✅ | Priority logic implemented |
| STOP → START cycle no sticky tags | ✅ | OB1 auto-clears `Line_Stop` |

---

## Interview-Ready Takeaways

1. **Multi-axis drive synchronization** via PROFINET PZD telegram
2. **IEC 61131-3 structured text** for reusable `FB` blocks
3. **Dancer tension PID** (`PID_Compact`) with proper scaling (`4–20 mA` → `0–100 %`)
4. **Stack-mounted safety circuit** (Pilz PNOZ `STO` + dual-channel E-Stop)
5. **4-sheet panel CAD** ready for manufacturing

---

## Files Included

| Folder | Contents |
|:---|:---:|
| `cad_drawings/` | 4× ISO A3 `.dxf` schematics + rendered `.png` previews |
| `plc_program/` | OB1, OB30, OB86 + reusable blocks: `FB_PROFIdrive_Axis`, `FB_DriveSim` |
| `hmi/` | Status-circle implementation guide + WinCC/Screenshots |
| `docs/` | Engineering notes and testing procedures |
| `generate_schematics.py` | Source script (Python/ezdxf) to re-create any schematic |

---

## How to Use

```bash
git clone https://github.com/seif6311/proserv-drive-panel-project.git
cd proserv-drive-panel-project

# View schematics (requires AutoCAD Electrical 2027+)
# Windows: Open cad_drawings/*.dwg in AutoCAD
# Linux/Mac: Use ezdxf viewer or run generate_schematics.py

# Run Python for regeneration:
python3 generate_schematics.py
```

---

## License

MIT — Free to use, modify, and learn from. Built for portfolio and interview demonstration.

---

*Created with AutoCAD MCP Pro (`ezdxf` headless engine) for hardware-agnostic, version-controlled panel design.*