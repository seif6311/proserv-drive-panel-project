# 4-Sheet IEC 60617 Electrical Schematic Package
Project 1 — Synchronized Multi-Drive Line with PROFIdrive Control

**Drawing set:** P1-EL-001 through P1-EL-004  
**Standard:** IEC 60617 (graphical symbols), IEC 60204-1 (safety)  
**Scale:** Nominally 1:1 (details fit A3: 420 × 297 mm)  
**Software:** Auto-generated via `ezdxf` 1.4 / AutoCAD MCP Pro 1.9.0  

---

## Sheet 1 — `Sheet_01_400VAC_Power_and_STO.dxf` / PDF

### Scope
320 V~ three-phase main supply → Surge Protection → MCCBs → aR fuses → Line chokes → 3× SINAMICS G120 VFDs → 3× 1500 RPM induction motors + STO dual-channel safety interlock.

### Key Symbols
| Symbol | Meaning |
|:---|:---|
| `-Q0` | 3-pole main isolator (63 A) |
| `-F0` | Type 1+2 SPD (25 kA / 1.5 kV) |
| `-Q1..Q3` | MCCB 25 A, slots 1-3 |
| `-F1..F3` | aR fast semiconductor fuses |
| `-L1..L3` | 3-phase line chokes (DC reactors) |
| `-U1..U3` | SINAMICS G120 VFD (CU250S-2 PN) |
| `-M1..M3` | 5.5–7.5 kW IE1 1500 RPM IE1 motors |

### Notes
- All motor cables shielded (`360° EMC gland`); PE star bonded to panel backplate
- STO CH1/CH2 powered from 24 VDC Ch3 → all 3 VFDs drop to `OFF3` on any E-Stop press

---

## Sheet 2 — `Sheet_02_24VDC_Redundant_PSU_and_Fusing.dxf` / PDF

### Scope
Redundant 24 VDC supply chain → selective electronic fusing → 4× load categories (PLC, HMI, Safety, Analog) with fault isolation.

### Key Blocks
| Block | Function |
|:---|:---|
| `-G1/-G2` | SITOP PSU8200 24 VDC 20 A (dual-redundant) |
| `-G3` | SITOP RED1200 decoupling module |
| `-F1..F4` | Electronic fuses (CH1 PLC, CH2 HMI, CH3 Safety, CH4 Sensors) |
| `-S1 CH1/CH2` | Pilz PNOZ XIC 24 VDC dual-channel |
| `-S2 Reset` | Local momentary reset pushbutton |

---

## Sheet 3 — `Sheet_03_S7_1500_IO_and_Dancer_Sensor.dxf` / PDF

### Scope
S7-1500 CPU 1515-2 PN DC 24 V → DI/DQ/AI modules → Terminal blocks → 4–20 mA field sensor.

### I/O Allocation
| Address | Tag | Description |
|:---|:---|:---|
| I0.0 – I0.7 | DI 16×24 VDC | E-Stop, Wire-Break, Start/Stop, Manual Enable, etc. |
| Q0.0 – Q0.2 | DQ 16×24 VDC | Buzzer / Run lamp / Fault lamp |
| IW64 | AI 4–20 mA | `LT_Dancer` arm position sensor |

### Safety Logic
- Wire-Break limit switch (NC) on AI channel → triggers `OB86` → ALL drives STOP
- `I0.4` Manual Enable must be ON before `START` sequence

---

## Sheet 4 — `Sheet_04_PROFIBUS_PROFINET_Topology.dxf` / PDF

### Scope
Linear PROFINET daisy-chain → 5 nodes (PLC, HMI, Drives 1/2/3) with active terminators.

### Device List
| Addr | Device | Function |
|:---:|:---|:---|
| 1 | CPU 1515-2 PN | Master controller |
| 2 | KTP700 Comfort | HMI operator panel |
| 10 | Drive 1 Capstan | Line Master |
| 11 | Drive 2 Feeder | Ratio follower |
| 12 | Drive 3 Take-Up | PID trim follower |

### Telegram 1 (PROFIdrive)
```
STW1 (PLC→Drive): Bits 2,3,4,5,6,10 = 1 (ready) | Bit 0 = RUN command
ZSW1 (Drive→PLC): Bit 1 Ready | Bit 2 Running | Bit 3 Fault
Speed Ref: 0..16384 raw = 0..100 %
```

---

## Rendering & Editing

- **DXF → AutoCAD Electrical 2027:** Open directly → Import as `Drawing` → Use built-in `Symbols > PLC > Siemens`
- **Headless regeneration:** 
  ```bash
  AUTOCAD_MCP_BACKEND=ezdxf python3 generate_schematics.py
  ```
- **Export to PDF/PNG:** Use AutoCAD's `PLOT` or the script’s built-in `matplotlib` renderer