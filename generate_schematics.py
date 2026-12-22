"""
Generate a 4-sheet ISO A3 (420 x 297 mm) IEC 60617 electrical schematic package
for Project 1: Synchronized 3-Drive Line with PROFIdrive Control.

Outputs to D:\\interview prep\\portfolio-projects\\project1-panel-cad\\:
  - Sheet_01_400VAC_Power_and_STO.dxf
  - Sheet_02_24VDC_Redundant_PSU_and_Fusing.dxf
  - Sheet_03_S7_1500_IO_and_Dancer_Sensor.dxf
  - Sheet_04_PROFIBUS_PROFINET_Topology.dxf
  - 3_Drive_Panel_All_4_Sheets.dxf
  - Sheet_01..04.png (high-res previews)
  - 3_Drive_Panel_Schematics.pdf (4-page combined PDF)
"""

from __future__ import annotations

import math
from pathlib import Path

import ezdxf
from ezdxf import units
from ezdxf.enums import TextEntityAlignment
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
from ezdxf.addons.drawing.config import Configuration, BackgroundPolicy, ColorPolicy
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

OUT_DIR = Path(r"D:\interview prep\portfolio-projects\project1-panel-cad")
OUT_DIR.mkdir(parents=True, exist_ok=True)

W, H = 420.0, 297.0  # ISO A3 Landscape (mm)
M_LEFT, M_OTHER = 20.0, 10.0  # ISO 5457 frame margins


def setup_doc() -> ezdxf.document.Drawing:
    doc = ezdxf.new("R2018")
    doc.units = units.MM
    doc.header["$INSUNITS"] = 4  # mm

    # Standard IEC electrical schematic layers
    layers = [
        ("FRAME", 7, 0.35),        # White/Black
        ("TITLEBLOCK", 7, 0.25),   # White/Black
        ("GRID_REF", 8, 0.13),     # Dark grey
        ("POWER_L1", 1, 0.50),     # Red
        ("POWER_L2", 2, 0.50),     # Yellow / Amber
        ("POWER_L3", 3, 0.50),     # Green / Brown-ish on CAD
        ("POWER_N", 5, 0.35),      # Blue
        ("PE_EARTH", 3, 0.35),     # Green
        ("CTRL_24V", 1, 0.30),     # Red (+24V)
        ("CTRL_0V", 5, 0.30),      # Blue (0V)
        ("SAFETY_STO", 6, 0.35),   # Magenta
        ("SIGNAL_AI", 4, 0.25),    # Cyan (4-20mA)
        ("FIELDBUS", 6, 0.50),     # Magenta/Violet (PROFINET/PROFIBUS)
        ("SYMBOL", 7, 0.35),       # Component outlines
        ("SYMBOL_THIN", 8, 0.18),  # Internal details
        ("TEXT_TITLE", 7, 0.35),
        ("TEXT_LABEL", 7, 0.20),
        ("TEXT_SMALL", 8, 0.15),
    ]
    for name, color, lw in layers:
        if name not in doc.layers:
            doc.layers.add(name, color=color, lineweight=int(lw * 100))

    # Dashed linetype for shields / mechanical links / enclosure bounds
    if "DASHED" not in doc.linetypes:
        doc.linetypes.add("DASHED", pattern=[6.0, 4.0, -2.0], description="Dashed")
    if "DASHDOT" not in doc.linetypes:
        doc.linetypes.add("DASHDOT", pattern=[8.0, 5.0, -1.5, 0.0, -1.5], description="Dash-Dot")

    # Text styles
    for style_name, font in [("STD", "arial.ttf"), ("MONO", "consola.ttf")]:
        if style_name not in doc.styles:
            try:
                doc.styles.add(style_name, font=font)
            except Exception:
                doc.styles.add(style_name, font="txt")

    return doc


# ---------- Primitive Helpers (all offset by ox, oy for combined sheet layout) ----------

def line(msp, x1, y1, x2, y2, layer="SYMBOL", ox=0, oy=0, linetype=None, color=None):
    dxfattribs = {"layer": layer}
    if linetype:
        dxfattribs["linetype"] = linetype
    if color is not None:
        dxfattribs["color"] = color
    return msp.add_line((ox + x1, oy + y1), (ox + x2, oy + y2), dxfattribs=dxfattribs)


def rect(msp, x, y, w, h, layer="SYMBOL", ox=0, oy=0, linetype=None, color=None):
    pts = [
        (ox + x, oy + y),
        (ox + x + w, oy + y),
        (ox + x + w, oy + y + h),
        (ox + x, oy + y + h),
    ]
    dxfattribs = {"layer": layer}
    if linetype:
        dxfattribs["linetype"] = linetype
    if color is not None:
        dxfattribs["color"] = color
    return msp.add_lwpolyline(pts, close=True, dxfattribs=dxfattribs)


def circle(msp, cx, cy, r, layer="SYMBOL", ox=0, oy=0, color=None):
    dxfattribs = {"layer": layer}
    if color is not None:
        dxfattribs["color"] = color
    return msp.add_circle((ox + cx, oy + cy), r, dxfattribs=dxfattribs)


def arc(msp, cx, cy, r, start_deg, end_deg, layer="SYMBOL", ox=0, oy=0):
    return msp.add_arc((ox + cx, oy + cy), r, start_deg, end_deg, dxfattribs={"layer": layer})


def dot(msp, cx, cy, r=0.8, layer="SYMBOL", ox=0, oy=0):
    hatch = msp.add_hatch(dxfattribs={"layer": layer})
    edge_path = hatch.paths.add_edge_path()
    edge_path.add_arc((ox + cx, oy + cy), r, 0, 360)
    return hatch


def text(
    msp, s, x, y, height=2.5, layer="TEXT_LABEL", ox=0, oy=0,
    align=TextEntityAlignment.MIDDLE_LEFT, rotation=0.0, style="STD", color=None
):
    dxfattribs = {"layer": layer, "height": height, "rotation": rotation, "style": style}
    if color is not None:
        dxfattribs["color"] = color
    t = msp.add_text(s, dxfattribs=dxfattribs)
    t.set_placement((ox + x, oy + y), align=align)
    return t


def earth_sym(msp, cx, cy, ox=0, oy=0, layer="PE_EARTH", label=None):
    line(msp, cx, cy, cx, cy - 3.5, layer, ox, oy)
    line(msp, cx - 3.2, cy - 3.5, cx + 3.2, cy - 3.5, layer, ox, oy)
    line(msp, cx - 2.1, cy - 4.9, cx + 2.1, cy - 4.9, layer, ox, oy)
    line(msp, cx - 1.0, cy - 6.3, cx + 1.0, cy - 6.3, layer, ox, oy)
    if label:
        text(msp, label, cx, cy - 8.5, 2.0, "TEXT_SMALL", ox, oy, TextEntityAlignment.TOP_CENTER)


def fuse_sym(msp, cx, cy, h=8.0, w=3.2, layer="SYMBOL", ox=0, oy=0):
    """IEC 60617 Fuse (vertical)."""
    rect(msp, cx - w / 2, cy - h / 2, w, h, layer, ox, oy)
    line(msp, cx, cy - h / 2 - 2.0, cx, cy + h / 2 + 2.0, layer, ox, oy)


def mccb_pole(msp, cx, cy, h=10.0, layer="SYMBOL", ox=0, oy=0):
    """IEC 60617 Circuit breaker contact pole (vertical)."""
    # Top stem with cross (magnetic/breaker mark)
    line(msp, cx, cy + h / 2 + 2.5, cx, cy + h / 2, layer, ox, oy)
    line(msp, cx - 1.4, cy + h / 2 - 1.4, cx + 1.4, cy + h / 2 + 1.4, layer, ox, oy)
    line(msp, cx - 1.4, cy + h / 2 + 1.4, cx + 1.4, cy + h / 2 - 1.4, layer, ox, oy)
    # Angled moving contact blade
    line(msp, cx, cy - h / 2, cx - 2.4, cy + h / 2 - 0.6, layer, ox, oy)
    # Bottom stem
    line(msp, cx, cy - h / 2, cx, cy - h / 2 - 2.5, layer, ox, oy)


def inductor_sym(msp, cx, cy, loops=3, r=1.8, layer="SYMBOL", ox=0, oy=0):
    """IEC 60617 Line choke coil (vertical)."""
    total = loops * 2 * r
    y_start = cy + total / 2
    for i in range(loops):
        acy = y_start - (2 * i + 1) * r
        arc(msp, cx, acy, r, -90, 90, layer, ox, oy)
    # Iron core bar
    line(msp, cx + r + 1.2, cy - total / 2, cx + r + 1.2, cy + total / 2, "SYMBOL_THIN", ox, oy)
    # Leads
    line(msp, cx, cy + total / 2, cx, cy + total / 2 + 2.0, layer, ox, oy)
    line(msp, cx, cy - total / 2, cx, cy - total / 2 - 2.0, layer, ox, oy)


def terminal_sym(msp, cx, cy, ox=0, oy=0, r=1.4, layer="SYMBOL", label=None, label_dx=2.6):
    circle(msp, cx, cy, r, layer, ox, oy)
    if label:
        text(msp, label, cx + label_dx, cy, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_LEFT)


def nc_contact_v(msp, cx, cy, h=8.0, layer="SAFETY_STO", ox=0, oy=0):
    """IEC 60617 Normally Closed contact (vertical)."""
    line(msp, cx, cy + h / 2 + 2, cx, cy + h / 2 - 1, layer, ox, oy)
    line(msp, cx, cy + h / 2 - 1, cx + 2.2, cy + h / 2 - 1, layer, ox, oy)
    line(msp, cx, cy - h / 2 - 2, cx, cy - h / 2 + 1, layer, ox, oy)
    line(msp, cx, cy - h / 2 + 1, cx + 1.5, cy + h / 2 - 0.5, layer, ox, oy)


def no_contact_v(msp, cx, cy, h=8.0, layer="CONTROL", ox=0, oy=0):
    """IEC 60617 Normally Open contact (vertical)."""
    line(msp, cx, cy + h / 2 + 2, cx, cy + h / 2 - 1, layer, ox, oy)
    line(msp, cx, cy - h / 2 - 2, cx, cy - h / 2 + 1, layer, ox, oy)
    line(msp, cx, cy - h / 2 + 1, cx - 2.4, cy + h / 2 - 0.5, layer, ox, oy)


def iso_frame_and_titleblock(msp, sheet_no: int, total_sheets: int, title: str, subtitle: str, doc_no: str, ox=0, oy=0):
    """ISO 5457 A3 frame with zone grid (1-8, A-F) + ISO 7200 title block."""
    # Outer cut border
    rect(msp, 0, 0, W, H, "GRID_REF", ox, oy)
    # Inner drawing border
    fx, fy, fw, fh = M_LEFT, M_OTHER, W - M_LEFT - M_OTHER, H - 2 * M_OTHER
    rect(msp, fx, fy, fw, fh, "FRAME", ox, oy)
    # Inner double border for zone ticks
    rect(msp, fx - 5, fy - 5, fw + 10, fh + 10, "FRAME", ox, oy)

    # Columns 1..8
    col_w = fw / 8.0
    for i in range(1, 8):
        x = fx + i * col_w
        line(msp, x, fy + fh, x, fy + fh + 5, "GRID_REF", ox, oy)
        line(msp, x, fy, x, fy - 5, "GRID_REF", ox, oy)
    for i in range(8):
        cx = fx + (i + 0.5) * col_w
        text(msp, str(i + 1), cx, fy + fh + 2.5, 2.5, "GRID_REF", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, str(i + 1), cx, fy - 2.5, 2.5, "GRID_REF", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

    # Rows A..F (top to bottom)
    row_labels = ["A", "B", "C", "D", "E", "F"]
    row_h = fh / 6.0
    for j in range(1, 6):
        y = fy + j * row_h
        line(msp, fx - 5, y, fx, y, "GRID_REF", ox, oy)
        line(msp, fx + fw, y, fx + fw + 5, y, "GRID_REF", ox, oy)
    for j, lbl in enumerate(row_labels):
        cy = fy + fh - (j + 0.5) * row_h
        text(msp, lbl, fx - 2.5, cy, 2.5, "GRID_REF", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, lbl, fx + fw + 2.5, cy, 2.5, "GRID_REF", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

    # ISO 7200 Title Block (bottom-right: 180 x 32 mm)
    tw, th = 180.0, 32.0
    tx, ty = fx + fw - tw, fy
    rect(msp, tx, ty, tw, th, "TITLEBLOCK", ox, oy)
    # Horizontal splits
    line(msp, tx, ty + 20, tx + tw, ty + 20, "TITLEBLOCK", ox, oy)
    line(msp, tx, ty + 10, tx + tw, ty + 10, "TITLEBLOCK", ox, oy)
    # Vertical splits (wide SUB-SYSTEM cell so text never overlaps DOC NO.)
    line(msp, tx + 80, ty, tx + 80, ty + 20, "TITLEBLOCK", ox, oy)
    line(msp, tx + 118, ty, tx + 118, ty + th, "TITLEBLOCK", ox, oy)
    line(msp, tx + 150, ty, tx + 150, ty + 20, "TITLEBLOCK", ox, oy)

    # Title block content
    text(msp, "PROJECT: SYNC 3-DRIVE PROFIdrive LINE (S7-1500 / SINAMICS G120)", tx + 3, ty + 28.2, 2.0, "TEXT_SMALL", ox, oy)
    text(msp, title, tx + 3, ty + 23.3, 3.0, "TEXT_TITLE", ox, oy)
    text(msp, "STANDARD", tx + 121, ty + 28.2, 1.8, "TEXT_SMALL", ox, oy)
    text(msp, "IEC 60617 / IEC 60204-1", tx + 121, ty + 23.5, 2.3, "TEXT_LABEL", ox, oy)

    text(msp, "SUB-SYSTEM", tx + 3, ty + 17.0, 1.7, "TEXT_SMALL", ox, oy)
    text(msp, subtitle, tx + 3, ty + 12.8, 1.85, "TEXT_LABEL", ox, oy)
    text(msp, "DOC NO.", tx + 83, ty + 17.0, 1.7, "TEXT_SMALL", ox, oy)
    text(msp, doc_no, tx + 83, ty + 12.8, 2.2, "TEXT_LABEL", ox, oy)
    text(msp, "REV", tx + 121, ty + 17.0, 1.7, "TEXT_SMALL", ox, oy)
    text(msp, "A", tx + 134, ty + 12.8, 2.8, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "SIZE", tx + 153, ty + 17.0, 1.7, "TEXT_SMALL", ox, oy)
    text(msp, "A3", tx + 165, ty + 12.8, 2.8, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

    text(msp, "DRAWN / CAD", tx + 3, ty + 7.2, 1.7, "TEXT_SMALL", ox, oy)
    text(msp, "Automation Eng. | Portfolio Proj 1", tx + 3, ty + 3.0, 1.9, "TEXT_LABEL", ox, oy)
    text(msp, "DATE", tx + 83, ty + 7.2, 1.7, "TEXT_SMALL", ox, oy)
    text(msp, "2026-12-22", tx + 83, ty + 3.0, 2.1, "TEXT_LABEL", ox, oy)
    text(msp, "SCALE", tx + 121, ty + 7.2, 1.8, "TEXT_SMALL", ox, oy)
    text(msp, "NTS", tx + 134, ty + 3.0, 2.2, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "SHEET", tx + 153, ty + 7.2, 1.8, "TEXT_SMALL", ox, oy)
    text(msp, f"{sheet_no} / {total_sheets}", tx + 165, ty + 3.0, 2.6, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)


# ---------- SHEET 1: 400 VAC 3-PHASE POWER + 3 VFDs + STO ----------

def draw_sheet_1(msp, ox=0, oy=0):
    iso_frame_and_titleblock(
        msp, 1, 4,
        "400 VAC POWER DISTRIBUTION, 3x VFDs & STO",
        "Main Isolator, SPD, MCCB, aR Fuses, Chokes, Motors",
        "P1-EL-001", ox, oy
    )

    # Top header banner
    text(msp, "3x400 VAC / 50 Hz / TN-S SUPPLY — MAIN BUSBARS", 30, 276, 3.0, "TEXT_TITLE", ox, oy)

    # 3-phase + PE horizontal busbars
    bus_x1, bus_x2 = 28, 396
    bus_y = {"L1": 265, "L2": 258, "L3": 251, "PE": 244}
    bus_layer = {"L1": "POWER_L1", "L2": "POWER_L2", "L3": "POWER_L3", "PE": "PE_EARTH"}
    for ph in ("L1", "L2", "L3", "PE"):
        line(msp, bus_x1, bus_y[ph], bus_x2, bus_y[ph], bus_layer[ph], ox, oy)
        text(msp, ph, bus_x1 - 1.5, bus_y[ph], 2.4, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)

    # Supply entry label on left (clear of -Q0 label)
    text(msp, "INCOMING", 24, 234, 1.9, "TEXT_SMALL", ox, oy)
    text(msp, "3~ 400V, 50Hz", 24, 229.8, 1.9, "TEXT_LABEL", ox, oy)
    text(msp, "4x16 mm² Cu", 24, 225.8, 1.8, "TEXT_SMALL", ox, oy)

    # Main Isolator Q0 (3-pole + padlockable handle)
    q0_x = 68
    rect(msp, q0_x - 10, 240, 20, 30, "SYMBOL_THIN", ox, oy, linetype="DASHED")
    for idx, ph in enumerate(("L1", "L2", "L3")):
        px = q0_x - 6 + idx * 6
        line(msp, px, bus_y[ph] + 4, px, bus_y[ph] - 3, bus_layer[ph], ox, oy)
        dot(msp, px, bus_y[ph], 0.9, bus_layer[ph], ox, oy)
        # Switch blade symbol
        circle(msp, px, bus_y[ph] - 1, 0.7, "SYMBOL", ox, oy)
    text(msp, "-Q0", q0_x - 12, 255, 2.4, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)
    text(msp, "MAIN ISOLATOR", q0_x, 235.5, 1.95, "TEXT_LABEL", ox, oy, TextEntityAlignment.TOP_CENTER)
    text(msp, "3-Pole 63A (Door)", q0_x, 231.5, 1.75, "TEXT_SMALL", ox, oy, TextEntityAlignment.TOP_CENTER)

    # SPD Type 1+2 Surge Protection (-F0)
    spd_x = 58
    rect(msp, 35, 165, 46, 40, "SYMBOL", ox, oy)
    text(msp, "-F0  SPD", 58, 199, 2.5, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "Type 1+2, 400V", 58, 194, 2.0, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "25kA / 1.5kV Up", 58, 189.5, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    for idx, ph in enumerate(("L1", "L2", "L3")):
        sx = 47 + idx * 11
        dot(msp, sx, bus_y[ph], 0.85, bus_layer[ph], ox, oy)
        line(msp, sx, bus_y[ph], sx, 184, bus_layer[ph], ox, oy)
        # Varistor box inside SPD
        rect(msp, sx - 2.6, 173, 5.2, 10, "SYMBOL", ox, oy)
        line(msp, sx - 3.5, 173, sx + 3.5, 183, "SYMBOL_THIN", ox, oy)
        line(msp, sx, 173, sx, 165, "PE_EARTH", ox, oy)
    line(msp, 47, 169, 69, 169, "PE_EARTH", ox, oy)
    earth_sym(msp, 58, 165, ox, oy, label="PE BAR")

    # Safety Relay K1 + E-Stop Dual-Channel STO block (bottom-left)
    sr_x, sr_y, sr_w, sr_h = 30, 62, 64, 88
    rect(msp, sr_x, sr_y, sr_w, sr_h, "SAFETY_STO", ox, oy)
    text(msp, "-K1 SAFETY RELAY", sr_x + sr_w / 2, sr_y + sr_h - 5, 2.4, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "Dual-Channel STO", sr_x + sr_w / 2, sr_y + sr_h - 10, 2.0, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "Pilz PNOZ s4 (SIL3)", sr_x + sr_w / 2, sr_y + sr_h - 14.5, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

    # Supply + Dual-channel inputs inside K1
    text(msp, "A1 (+24V Ch3)", sr_x + 3, sr_y + 64, 1.9, "TEXT_SMALL", ox, oy)
    text(msp, "A2 (0V)", sr_x + 3, sr_y + 58, 1.9, "TEXT_SMALL", ox, oy)
    text(msp, "S11-S12: E-Stop CH1", sr_x + 3, sr_y + 49, 1.9, "TEXT_SMALL", ox, oy)
    text(msp, "S21-S22: E-Stop CH2", sr_x + 3, sr_y + 42, 1.9, "TEXT_SMALL", ox, oy)
    text(msp, "S33-S34: Reset (NO)", sr_x + 3, sr_y + 34, 1.9, "TEXT_SMALL", ox, oy)
    line(msp, sr_x + 2, sr_y + 28, sr_x + sr_w - 2, sr_y + 28, "SYMBOL_THIN", ox, oy, linetype="DASHED")
    text(msp, "13-14: STO CH1 Out", sr_x + 3, sr_y + 21, 2.0, "TEXT_LABEL", ox, oy)
    text(msp, "23-24: STO CH2 Out", sr_x + 3, sr_y + 13, 2.0, "TEXT_LABEL", ox, oy)
    text(msp, "31-32: FB -> PLC DI", sr_x + 3, sr_y + 5, 1.9, "TEXT_SMALL", ox, oy)

    # STO horizontal bus lines from K1 to all 3 VFDs
    sto1_y, sto2_y = sr_y + 21, sr_y + 13
    line(msp, sr_x + sr_w, sto1_y, 385, sto1_y, "SAFETY_STO", ox, oy)
    line(msp, sr_x + sr_w, sto2_y, 385, sto2_y, "SAFETY_STO", ox, oy)
    text(msp, "STO_CH1 (24VDC)", 100, sto1_y + 2.2, 1.9, "TEXT_SMALL", ox, oy, color=6)
    text(msp, "STO_CH2 (24VDC)", 100, sto2_y - 2.6, 1.9, "TEXT_SMALL", ox, oy, color=6)

    # Three Drive Columns
    drives = [
        {"cx": 148, "tag": "1", "name": "DRIVE 1: CAPSTAN", "role": "(LINE MASTER)", "kw": "7.5 kW", "addr": "PN/PB Addr 10"},
        {"cx": 244, "tag": "2", "name": "DRIVE 2: FEEDER", "role": "(RATIO FOLLOWER)", "kw": "5.5 kW", "addr": "PN/PB Addr 11"},
        {"cx": 340, "tag": "3", "name": "DRIVE 3: TAKE-UP", "role": "(PID TRIM)", "kw": "5.5 kW", "addr": "PN/PB Addr 12"},
    ]

    for d in drives:
        cx = d["cx"]
        t = d["tag"]
        pxs = [cx - 10, cx, cx + 10]

        # Vertical feeds from L1, L2, L3 busbars to MCCB
        for idx, ph in enumerate(("L1", "L2", "L3")):
            px = pxs[idx]
            dot(msp, px, bus_y[ph], 0.85, bus_layer[ph], ox, oy)
            line(msp, px, bus_y[ph], px, 224, bus_layer[ph], ox, oy)

        # MCCB (-Q1 / -Q2 / -Q3)
        for idx, ph in enumerate(("L1", "L2", "L3")):
            mccb_pole(msp, pxs[idx], 217, h=9.0, layer=bus_layer[ph], ox=ox, oy=oy)
        # Mechanical interlock dashed line
        line(msp, pxs[0] - 1.2, 217, pxs[2] - 1.2, 217, "SYMBOL_THIN", ox, oy, linetype="DASHED")
        text(msp, f"-Q{t}", cx - 15, 220, 2.5, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)
        text(msp, "MCCB 25A", cx - 15, 215.5, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)

        # Wire down to aR fuses
        for idx, ph in enumerate(("L1", "L2", "L3")):
            line(msp, pxs[idx], 209.5, pxs[idx], 201, bus_layer[ph], ox, oy)

        # aR Ultra-Fast Semiconductor Fuses (-F1 / -F2 / -F3)
        for idx, ph in enumerate(("L1", "L2", "L3")):
            fuse_sym(msp, pxs[idx], 195, h=8.0, w=3.2, layer=bus_layer[ph], ox=ox, oy=oy)
        text(msp, f"-F{t}", cx - 15, 197, 2.4, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)
        text(msp, "aR 25A", cx - 15, 193, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)

        # Wire down to Line Choke
        for idx, ph in enumerate(("L1", "L2", "L3")):
            line(msp, pxs[idx], 189, pxs[idx], 181, bus_layer[ph], ox, oy)

        # 3-Phase AC Line Choke (-L1 / -L2 / -L3)
        for idx, ph in enumerate(("L1", "L2", "L3")):
            inductor_sym(msp, pxs[idx], 174, loops=3, r=1.7, layer=bus_layer[ph], ox=ox, oy=oy)
        text(msp, f"-L{t}", cx - 15, 176, 2.4, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)
        text(msp, "Line Choke", cx - 15, 172, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)

        # Wire into VFD top terminals
        for idx, ph in enumerate(("L1", "L2", "L3")):
            line(msp, pxs[idx], 167, pxs[idx], 157, bus_layer[ph], ox, oy)
            text(msp, ph, pxs[idx] + 1.2, 159.5, 1.7, "TEXT_SMALL", ox, oy)

        # VFD Rectangle (-U1 / -U2 / -U3)
        vw, vh = 56, 48
        vx, vy = cx - vw / 2, 111
        rect(msp, vx, vy, vw, vh, "SYMBOL", ox, oy)
        # Diagonal AC/DC/AC rectifier-inverter bar
        line(msp, vx, vy + vh - 12, vx + vw, vy + vh - 12, "SYMBOL_THIN", ox, oy)
        text(msp, f"-U{t}  SINAMICS G120", cx, vy + vh - 4.5, 2.3, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, d["name"], cx, vy + vh - 9.0, 2.0, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

        # Drive specs inside box
        text(msp, d["role"], cx, vy + 31, 2.0, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, f"CU250S-2 | {d['kw']}", cx, vy + 25.5, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, f"{d['addr']}", cx, vy + 20.5, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, "Telegram 1 (STW1/ZSW1)", cx, vy + 15.5, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

        # Bottom motor terminal labels
        for idx, lbl in enumerate(("U2", "V2", "W2")):
            text(msp, lbl, pxs[idx], vy + 3.2, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

        # STO terminal taps into side of VFD
        sto_tap_x = vx + 8
        dot(msp, cx - 28 + 12, sto1_y, 0.8, "SAFETY_STO", ox, oy)
        dot(msp, cx - 28 + 20, sto2_y, 0.8, "SAFETY_STO", ox, oy)
        line(msp, cx - 16, sto1_y, cx - 16, vy, "SAFETY_STO", ox, oy)
        line(msp, cx - 8, sto2_y, cx - 8, vy, "SAFETY_STO", ox, oy)
        text(msp, "STO1", cx - 16, vy + 8.5, 1.6, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER, color=6)
        text(msp, "STO2", cx - 8, vy + 8.5, 1.6, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER, color=6)

        # Shielded motor cables (below STO bus)
        for idx, ph in enumerate(("L1", "L2", "L3")):
            line(msp, pxs[idx], vy, pxs[idx], 74, bus_layer[ph], ox, oy)

        # 360° EMC Shield Gland Oval around cable bundle
        rect(msp, cx - 15, 91, 30, 8, "PE_EARTH", ox, oy, linetype="DASHED")
        text(msp, "360° EMC", cx + 17, 95, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_LEFT)
        text(msp, "GLAND", cx + 17, 91.5, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_LEFT)
        line(msp, cx + 15, 95, cx + 15, 81, "PE_EARTH", ox, oy, linetype="DASHED")
        earth_sym(msp, cx + 15, 81, ox, oy)

        # 3-Phase Induction Motor (-M1 / -M2 / -M3) — well clear of title block!
        my = 63.5
        circle(msp, cx, my, 10.5, "SYMBOL", ox, oy)
        text(msp, "M", cx, my + 2.2, 4.2, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, "3~", cx, my - 3.6, 2.8, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, f"-M{t}  {d['kw']}", cx + 13, my + 2, 2.3, "TEXT_TITLE", ox, oy)
        text(msp, "1500 RPM / 400V", cx + 13, my - 2.5, 1.9, "TEXT_SMALL", ox, oy)
        # Motor PE earth
        line(msp, cx, my - 10.5, cx, my - 13.5, "PE_EARTH", ox, oy)
        earth_sym(msp, cx, my - 13.5, ox, oy)

    # Bottom-left notes
    text(msp, "NOTES (SHEET 1):", 28, 37, 2.2, "TEXT_TITLE", ox, oy)
    text(msp, "1. All motor cables shielded (CY / ÖLFLEX SERVO), terminated 360° at EMC gland & motor.", 28, 32, 1.9, "TEXT_SMALL", ox, oy)
    text(msp, "2. E-Stop drops K1 (PNOZ s4) -> opens STO CH1 & CH2 to all 3 VFDs simultaneously (Cat.3/PLd).", 28, 27.5, 1.9, "TEXT_SMALL", ox, oy)
    text(msp, "3. Line chokes reduce THD & protect VFD rectifier front-ends; aR fuses protect semiconductors.", 28, 23, 1.9, "TEXT_SMALL", ox, oy)
    text(msp, "4. Single-point PE star bar bonded to panel backplate; keep motor & signal cables >= 200 mm apart.", 28, 18.5, 1.9, "TEXT_SMALL", ox, oy)


# ---------- SHEET 2: 24 VDC REDUNDANT PSU & SELECTIVE ELECTRONIC FUSING ----------

def draw_sheet_2(msp, ox=0, oy=0):
    iso_frame_and_titleblock(
        msp, 2, 4,
        "24 VDC REDUNDANT PSU & SELECTIVE FUSING",
        "Dual PSU, Redundancy Module, e-Fuses Ch1-Ch4, Safety",
        "P1-EL-002", ox, oy
    )

    text(msp, "230 VAC CONTROL SUPPLY -> REDUNDANT 24 VDC / 20 A DISTRIBUTION", 30, 276, 3.0, "TEXT_TITLE", ox, oy)

    # 230 VAC Feeder lines (top)
    line(msp, 36, 265, 220, 265, "POWER_L1", ox, oy)
    line(msp, 36, 259, 220, 259, "POWER_N", ox, oy)
    line(msp, 36, 253, 220, 253, "PE_EARTH", ox, oy)
    text(msp, "L (230V)", 34.5, 265, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)
    text(msp, "N", 34.5, 259, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)
    text(msp, "PE", 34.5, 253, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)

    # PSU 1 and PSU 2
    psus = [
        {"x": 45, "tag": "-G1", "title": "PSU 1 (PRIMARY)", "spec": "SITOP PSU8200 / 24VDC 20A"},
        {"x": 145, "tag": "-G2", "title": "PSU 2 (REDUNDANT)", "spec": "SITOP PSU8200 / 24VDC 20A"},
    ]
    for p in psus:
        px, py, pw, ph = p["x"], 195, 72, 40
        # MCBs feeding PSU
        for idx, (bus_y, lyr) in enumerate([(265, "POWER_L1"), (259, "POWER_N")]):
            tx = px + 14 + idx * 14
            dot(msp, tx, bus_y, 0.8, lyr, ox, oy)
            line(msp, tx, bus_y, tx, py + ph + 10, lyr, ox, oy)
            mccb_pole(msp, tx, py + ph + 5, h=6.5, layer=lyr, ox=ox, oy=oy)
            line(msp, tx, py + ph, tx, py + ph + 1.5, lyr, ox, oy)
        # PE feed
        pe_x = px + 48
        dot(msp, pe_x, 253, 0.8, "PE_EARTH", ox, oy)
        line(msp, pe_x, 253, pe_x, py + ph, "PE_EARTH", ox, oy)
        text(msp, f"-Q{p['tag'][2:]} MCB C10", px + 3, py + ph + 6, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)

        # PSU Box
        rect(msp, px, py, pw, ph, "SYMBOL", ox, oy)
        text(msp, f"{p['tag']}  {p['title']}", px + pw / 2, py + ph - 6, 2.3, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, p["spec"], px + pw / 2, py + ph - 12, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        # AC/DC symbol
        line(msp, px + 8, py + 10, px + 28, py + 22, "SYMBOL_THIN", ox, oy)
        text(msp, "~", px + 13, py + 20, 3.0, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, "=", px + 23, py + 12, 3.0, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, "OK Relay -> DI", px + 49, py + 16, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, "+24V", px + 18, py + 3.2, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, "0V", px + 46, py + 3.2, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

    # Redundancy Module (-G3)
    rx, ry, rw, rh = 75, 140, 112, 32
    rect(msp, rx, ry, rw, rh, "SYMBOL", ox, oy)
    text(msp, "-G3  DIODE / MOSFET REDUNDANCY MODULE", rx + rw / 2, ry + rh - 6, 2.4, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "SITOP RED1200 (2x20A In -> 1x40A Out, Decoupled)", rx + rw / 2, ry + rh - 12, 2.0, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "IN1+         IN2+         OUT+ (+24V)         0V COMMON", rx + rw / 2, ry + 7, 1.9, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

    # Connections from PSUs to Redundancy Module
    line(msp, 63, 195, 63, 182, "CTRL_24V", ox, oy)
    line(msp, 63, 182, 95, 182, "CTRL_24V", ox, oy)
    line(msp, 95, 182, 95, ry + rh, "CTRL_24V", ox, oy)

    line(msp, 163, 195, 163, 182, "CTRL_24V", ox, oy)
    line(msp, 163, 182, 130, 182, "CTRL_24V", ox, oy)
    line(msp, 130, 182, 130, ry + rh, "CTRL_24V", ox, oy)

    # 0V lines combined
    line(msp, 91, 195, 91, 177, "CTRL_0V", ox, oy)
    line(msp, 191, 195, 191, 177, "CTRL_0V", ox, oy)
    line(msp, 91, 177, 191, 177, "CTRL_0V", ox, oy)
    line(msp, 170, 177, 170, ry + rh, "CTRL_0V", ox, oy)

    # Main 24 VDC & 0V Busbars
    bus24_y, bus0_y = 122, 114
    line(msp, 125, ry, 125, bus24_y, "CTRL_24V", ox, oy)
    line(msp, 170, ry, 170, bus0_y, "CTRL_0V", ox, oy)

    line(msp, 36, bus24_y, 396, bus24_y, "CTRL_24V", ox, oy)
    line(msp, 36, bus0_y, 396, bus0_y, "CTRL_0V", ox, oy)
    text(msp, "+24VDC", 34.5, bus24_y, 1.9, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT, color=1)
    text(msp, "0VDC", 34.5, bus0_y, 1.9, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT, color=5)
    # 0V Reference Earth (PELV)
    dot(msp, 40, bus0_y, 0.85, "CTRL_0V", ox, oy)
    line(msp, 40, bus0_y, 40, 102, "PE_EARTH", ox, oy)
    earth_sym(msp, 40, 102, ox, oy, label="PELV 0V-PE")

    # Selective Electronic Fuse Module (4 Channels)
    channels = [
        {"cx": 96,  "ch": "CH1", "amp": "6 A", "load": "PLC CPU & I/O", "detail": "S7-1500 CPU 1515-2 PN\n+ DI / DQ / AI Modules"},
        {"cx": 182, "ch": "CH2", "amp": "4 A", "load": "HMI & COMMS", "detail": "KTP700 HMI + Scalance\nSwitch + Bus Terminators"},
        {"cx": 268, "ch": "CH3", "amp": "4 A", "load": "SAFETY / STO", "detail": "Pilz PNOZ s4 Relay +\nE-Stop + STO CH1/CH2"},
        {"cx": 354, "ch": "CH4", "amp": "2 A", "load": "ANALOG / SENSORS", "detail": "LT_Dancer 4-20 mA +\nWire-Break Limit Switch"},
    ]

    for ch in channels:
        cx = ch["cx"]
        dot(msp, cx - 10, bus24_y, 0.85, "CTRL_24V", ox, oy)
        line(msp, cx - 10, bus24_y, cx - 10, 96, "CTRL_24V", ox, oy)
        fuse_sym(msp, cx - 10, 88, h=8.0, w=3.6, layer="CTRL_24V", ox=ox, oy=oy)
        line(msp, cx - 10, 82, cx - 10, 68, "CTRL_24V", ox, oy)

        dot(msp, cx + 10, bus0_y, 0.85, "CTRL_0V", ox, oy)
        line(msp, cx + 10, bus0_y, cx + 10, 68, "CTRL_0V", ox, oy)

        text(msp, f"-F{ch['ch'][-1]} ({ch['ch']})", cx - 15, 92, 2.2, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)
        text(msp, f"e-Fuse {ch['amp']}", cx - 15, 87.5, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)

        # Load box
        rect(msp, cx - 32, 42, 64, 26, "SYMBOL", ox, oy)
        text(msp, ch["load"], cx, 62.5, 2.2, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        lines = ch["detail"].split("\n")
        text(msp, lines[0], cx, 55.0, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, lines[1], cx, 49.0, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

    # Safety E-Stop & Reset overview (right upper area)
    rect(msp, 240, 145, 152, 95, "SAFETY_STO", ox, oy, linetype="DASHED")
    text(msp, "CH3: DUAL-CHANNEL E-STOP & RESET CIRCUIT", 316, 234, 2.3, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER, color=6)

    # Two NC E-stop channels
    line(msp, 255, 222, 255, 170, "SAFETY_STO", ox, oy)
    nc_contact_v(msp, 255, 204, h=8.0, layer="SAFETY_STO", ox=ox, oy=oy)
    text(msp, "-S1 CH1 (NC)", 262, 204, 2.0, "TEXT_LABEL", ox, oy)
    text(msp, "E-Stop Pushbutton", 262, 199.5, 1.8, "TEXT_SMALL", ox, oy)

    line(msp, 315, 222, 315, 170, "SAFETY_STO", ox, oy)
    nc_contact_v(msp, 315, 204, h=8.0, layer="SAFETY_STO", ox=ox, oy=oy)
    text(msp, "-S1 CH2 (NC)", 322, 204, 2.0, "TEXT_LABEL", ox, oy)
    line(msp, 257, 204, 315, 204, "SYMBOL_THIN", ox, oy, linetype="DASHED")

    # Reset NO button
    line(msp, 285, 188, 285, 170, "CONTROL", ox, oy)
    no_contact_v(msp, 285, 180, h=7.0, layer="CONTROL", ox=ox, oy=oy)
    text(msp, "-S2 Reset (NO)", 292, 180, 1.9, "TEXT_LABEL", ox, oy)

    # Bottom terminals to K1
    text(msp, "To -K1: S11/S12", 255, 165, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "S33/S34", 285, 165, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "S21/S22", 315, 165, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

    text(msp, "TRIP: Opening -S1 drops", 250, 155, 1.9, "TEXT_SMALL", ox, oy)
    text(msp, "STO CH1 & CH2 on Sheet 1", 250, 150.5, 1.9, "TEXT_SMALL", ox, oy)

    # Bottom-left notes
    text(msp, "NOTES (SHEET 2):", 28, 32, 2.2, "TEXT_TITLE", ox, oy)
    text(msp, "1. Selective electronic fusing isolates short circuits (e.g., sensor fault on CH4) without rebooting S7-1500 PLC (CH1).", 28, 26.5, 1.9, "TEXT_SMALL", ox, oy)
    text(msp, "2. PELV grounding: 0 VDC bonded to PE at ONE single star point (-X0) per IEC 60204-1.", 28, 21.5, 1.9, "TEXT_SMALL", ox, oy)


# ---------- SHEET 3: S7-1500 I/O WIRING & DANCER 4-20 mA SENSOR ----------

def draw_sheet_3(msp, ox=0, oy=0):
    iso_frame_and_titleblock(
        msp, 3, 4,
        "S7-1500 I/O WIRING & DANCER 4-20 mA SENSOR",
        "DI/DQ/AI Modules, NC E-Stop, Wire-Break, Shield Earth",
        "P1-EL-003", ox, oy
    )

    text(msp, "SIMATIC S7-1500 (CPU 1515-2 PN) — FIELD I/O & ANALOG SCHEMATIC", 30, 276, 3.0, "TEXT_TITLE", ox, oy)

    # DI Module (Left)
    dx, dy, dw, dh = 30, 105, 105, 155
    rect(msp, dx, dy, dw, dh, "SYMBOL", ox, oy)
    text(msp, "SLOT 2: DI 16x24VDC HF", dx + dw / 2, dy + dh - 6, 2.3, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "6ES7 521-1BH00-0AB0", dx + dw / 2, dy + dh - 11, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    line(msp, dx, dy + dh - 15, dx + dw, dy + dh - 15, "SYMBOL_THIN", ox, oy)

    di_points = [
        ("I 0.0", "EStop_OK_NC", "From -K1 31-32 (NC)"),
        ("I 0.1", "WireBreak_NC", "Line Break Limit (NC)"),
        ("I 0.2", "Line_Start_PB", "Local Start (NO)"),
        ("I 0.3", "Line_Stop_PB", "Local Stop (NC)"),
        ("I 0.4", "Fault_Reset_PB", "Local Reset (NO)"),
        ("I 0.5", "PSU1_OK", "From -G1 Dry Contact"),
        ("I 0.6", "PSU2_OK", "From -G2 Dry Contact"),
        ("I 0.7", "Panel_Door_SW", "Cabinet Interlock (NC)"),
    ]
    for i, (addr, tag, desc) in enumerate(di_points):
        ry = dy + dh - 28 - i * 15
        terminal_sym(msp, dx + dw, ry, ox, oy, r=1.4)
        text(msp, addr, dx + 5, ry, 2.2, "TEXT_TITLE", ox, oy)
        text(msp, tag, dx + 22, ry + 1.8, 2.1, "TEXT_LABEL", ox, oy)
        text(msp, desc, dx + 22, ry - 2.6, 1.8, "TEXT_SMALL", ox, oy)
        # Field wire stubs to right
        lyr = "SAFETY_STO" if "EStop" in tag or "WireBreak" in tag else "CTRL_24V"
        line(msp, dx + dw + 1.4, ry, dx + dw + 24, ry, lyr, ox, oy)
        terminal_sym(msp, dx + dw + 25.4, ry, ox, oy, r=1.3, label=f"-X1:{i+1}", label_dx=2.5)

    # DQ Module (Middle-bottom)
    qx, qy, qw, qh = 30, 32, 105, 62
    rect(msp, qx, qy, qw, qh, "SYMBOL", ox, oy)
    text(msp, "SLOT 3: DQ 16x24VDC / 0.5A", qx + qw / 2, qy + qh - 6, 2.2, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "6ES7 522-1BH01-0AB0", qx + qw / 2, qy + qh - 11, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    line(msp, qx, qy + qh - 15, qx + qw, qy + qh - 15, "SYMBOL_THIN", ox, oy)
    dq_points = [
        ("Q 0.0", "Lamp_Run_Green", "Beacon / Panel Run"),
        ("Q 0.1", "Lamp_Fault_Red", "Beacon / Panel Fault"),
        ("Q 0.2", "Horn_Alarm", "Audible Warning"),
    ]
    for i, (addr, tag, desc) in enumerate(dq_points):
        ry = qy + qh - 26 - i * 13
        terminal_sym(msp, qx + qw, ry, ox, oy, r=1.4)
        text(msp, addr, qx + 5, ry, 2.2, "TEXT_TITLE", ox, oy)
        text(msp, tag, qx + 22, ry + 1.6, 2.1, "TEXT_LABEL", ox, oy)
        text(msp, desc, qx + 22, ry - 2.6, 1.8, "TEXT_SMALL", ox, oy)
        line(msp, qx + qw + 1.4, ry, qx + qw + 24, ry, "CTRL_24V", ox, oy)
        terminal_sym(msp, qx + qw + 25.4, ry, ox, oy, r=1.3, label=f"-X2:{i+1}", label_dx=2.5)

    # AI Module (Right)
    ax, ay, aw, ah = 215, 118, 92, 142
    rect(msp, ax, ay, aw, ah, "SYMBOL", ox, oy)
    text(msp, "SLOT 4: AI 8xU/I HS", ax + aw / 2, ay + ah - 6, 2.3, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "6ES7 531-7KF00-0AB0", ax + aw / 2, ay + ah - 11, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "4-20 mA (0..27648)", ax + aw / 2, ay + ah - 16, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    line(msp, ax, ay + ah - 20, ax + aw, ay + ah - 20, "SYMBOL_THIN", ox, oy)

    # IW64 Dancer channel terminals
    text(msp, "IW 64", ax + 5, 224, 2.5, "TEXT_TITLE", ox, oy)
    text(msp, "LT_Dancer", ax + 24, 226, 2.2, "TEXT_LABEL", ox, oy)
    text(msp, "0..100% Arm Pos.", ax + 24, 221.5, 1.8, "TEXT_SMALL", ox, oy)
    text(msp, "CH0+ (I+)", ax + aw - 3, 212, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)
    text(msp, "CH0- (I-)", ax + aw - 3, 194, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)
    text(msp, "MANA (0V)", ax + aw - 3, 176, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_RIGHT)

    terminal_sym(msp, ax + aw, 212, ox, oy, r=1.4)
    terminal_sym(msp, ax + aw, 194, ox, oy, r=1.4)
    terminal_sym(msp, ax + aw, 176, ox, oy, r=1.4)

    # Knife-Disconnect Terminal Block (-X4)
    kx = 334
    rect(msp, kx - 10, 168, 20, 54, "SYMBOL_THIN", ox, oy, linetype="DASHED")
    text(msp, "-X4", kx, 231, 2.3, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "KNIFE-DISC.", kx, 226.2, 1.7, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    for ty_val, lbl in [(212, "1"), (194, "2"), (176, "SH")]:
        line(msp, ax + aw + 1.4, ty_val, kx - 4, ty_val, "SIGNAL_AI" if lbl != "SH" else "PE_EARTH", ox, oy, linetype="DASHED" if lbl == "SH" else None)
        # Knife disconnect switch blade symbol
        circle(msp, kx - 3.2, ty_val, 0.9, "SYMBOL", ox, oy)
        circle(msp, kx + 3.2, ty_val, 0.9, "SYMBOL", ox, oy)
        line(msp, kx - 2.6, ty_val + 0.5, kx + 2.6, ty_val + 2.6, "SYMBOL", ox, oy)
        ldx = 5.5 if lbl == "SH" else 0
        text(msp, lbl, kx + ldx, ty_val - 4.0, 1.7, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

    # Shielded Twisted Pair cable to LT_Dancer Transmitter (right side)
    line(msp, kx + 4, 212, 360, 212, "SIGNAL_AI", ox, oy)
    line(msp, kx + 4, 194, 360, 194, "SIGNAL_AI", ox, oy)
    # Single-point shield earth at X4 ONLY (not at field end!)
    line(msp, kx + 4, 176, 360, 176, "PE_EARTH", ox, oy, linetype="DASHED")
    line(msp, kx, 174.5, kx, 149, "PE_EARTH", ox, oy, linetype="DASHED")
    earth_sym(msp, kx, 149, ox, oy, label="SINGLE-POINT")
    text(msp, "SHIELD EARTH", kx, 136, 1.7, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

    # 2-wire 4-20 mA Transmitter Circle
    tx_cx, tx_cy = 372, 203
    circle(msp, tx_cx, tx_cy, 12, "SIGNAL_AI", ox, oy)
    text(msp, "LT", tx_cx, tx_cy + 3.0, 3.0, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "DANCER", tx_cx, tx_cy - 1.5, 1.9, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "4-20mA", tx_cx, tx_cy - 5.5, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "+24V (Ch4)", tx_cx, tx_cy + 16, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "Shield Open", tx_cx, tx_cy - 18, 1.7, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "(No Loop!)", tx_cx, tx_cy - 21.5, 1.7, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

    # Analog Fault Diagnostic Box (below AI module)
    rect(msp, 215, 48, 178, 56, "SYMBOL_THIN", ox, oy, linetype="DASHED")
    text(msp, "WIRE-BREAK & SCALING DIAGNOSTICS (FC_Scale_Dancer)", 304, 98, 2.2, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    text(msp, "• Normal range:     4..20 mA   ->  0..27648 raw   ->  0.0..100.0 %", 222, 89, 2.0, "TEXT_LABEL", ox, oy, style="MONO")
    text(msp, "• Target setpoint: 12.0 mA    ->  13824 raw      ->  50.0 %", 222, 82, 2.0, "TEXT_LABEL", ox, oy, style="MONO")
    text(msp, "• Open circuit:    < -691 raw (-32768) -> Dancer_Fault = TRUE", 222, 75, 2.0, "TEXT_LABEL", ox, oy, style="MONO")
    text(msp, "• Overrange fault: > 29376 raw         -> Dancer_Fault = TRUE", 222, 68, 2.0, "TEXT_LABEL", ox, oy, style="MONO")
    text(msp, "• Safe action:     PID_Compact drops to Manual (0.0% trim)", 222, 61, 2.0, "TEXT_LABEL", ox, oy, style="MONO")
    text(msp, "• Knife-disconnect -X4 allows mA loop calibration without lifting wires.", 222, 54, 1.9, "TEXT_SMALL", ox, oy)

    # Diagnostic legend text
    text(msp, "CH0 = IW64 | Use twisted shielded pair 2x0.5 mm²", 215, 111, 1.9, "TEXT_SMALL", ox, oy)


# ---------- SHEET 4: PROFIBUS / PROFINET BUS TOPOLOGY ----------

def draw_sheet_4(msp, ox=0, oy=0):
    iso_frame_and_titleblock(
        msp, 4, 4,
        "PROFIBUS / PROFINET BUS TOPOLOGY",
        "Nodes 1, 2, 10, 11, 12 + Active Terminators + STW1/ZSW1",
        "P1-EL-004", ox, oy
    )

    text(msp, "LINEAR DAISY-CHAIN FIELDBUS TOPOLOGY (ADDRESSES 1, 2, 10, 11, 12)", 30, 276, 3.0, "TEXT_TITLE", ox, oy)

    # Main bus trunk line
    bus_y = 196
    line(msp, 58, bus_y, 362, bus_y, "FIELDBUS", ox, oy)
    text(msp, "SHIELDED BUS CABLE — PROFINET Cat5e SF/UTP or PROFIBUS DP 12 Mbps (Violet)", 210, bus_y + 5.5, 2.1, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_CENTER, color=6)

    # Active Bus Terminators at both ends
    for tx, lbl in [(46, "TERM A\n(END)"), (374, "TERM B\n(END)")]:
        rect(msp, tx - 12, bus_y - 16, 24, 32, "FIELDBUS", ox, oy)
        parts = lbl.split("\n")
        text(msp, parts[0], tx, bus_y + 6, 2.1, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, parts[1], tx, bus_y + 1, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, "24VDC", tx, bus_y - 5, 1.8, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, "Active", tx, bus_y - 9.5, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        # 24V Ch2 power supply tap
        line(msp, tx, bus_y - 16, tx, bus_y - 26, "CTRL_24V", ox, oy)
        text(msp, "Ch2", tx, bus_y - 29.5, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

    # Five Bus Nodes
    nodes = [
        {"cx": 90,  "addr": "ADDR 1",  "name": "PLC_1",      "hw": "CPU 1515-2 PN",   "role": "IO Controller / Master", "io": "OB30 @ 50 ms PID"},
        {"cx": 152, "addr": "ADDR 2",  "name": "HMI_1",      "hw": "KTP700 / WinCC",  "role": "Operator Interface",     "io": "2 Screens + Alarms"},
        {"cx": 214, "addr": "ADDR 10", "name": "DRIVE 1",    "hw": "SINAMICS G120",   "role": "Capstan (Master)",       "io": "PZD1/2: Tel. 1"},
        {"cx": 276, "addr": "ADDR 11", "name": "DRIVE 2",    "hw": "SINAMICS G120",   "role": "Feeder (Ratio ×1.05)",   "io": "PZD1/2: Tel. 1"},
        {"cx": 338, "addr": "ADDR 12", "name": "DRIVE 3",    "hw": "SINAMICS G120",   "role": "Take-Up (+PID Trim)",    "io": "PZD1/2: Tel. 1"},
    ]

    for n in nodes:
        cx = n["cx"]
        dot(msp, cx, bus_y, 1.2, "FIELDBUS", ox, oy)
        line(msp, cx, bus_y, cx, 166, "FIELDBUS", ox, oy)
        rect(msp, cx - 26, 124, 52, 42, "SYMBOL", ox, oy)
        rect(msp, cx - 26, 157, 52, 9, "FIELDBUS", ox, oy)
        text(msp, n["addr"], cx, 161.5, 2.2, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, n["name"], cx, 151.5, 2.5, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, n["hw"], cx, 144.5, 1.9, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, n["role"], cx, 137.0, 1.8, "TEXT_LABEL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
        text(msp, n["io"], cx, 130.0, 1.8, "TEXT_SMALL", ox, oy, TextEntityAlignment.MIDDLE_CENTER)

    # Telegram 1 (PPO3) Reference Table (bottom-left)
    rect(msp, 28, 42, 185, 66, "SYMBOL", ox, oy)
    text(msp, "STANDARD TELEGRAM 1 (PPO3) — PROFIdrive PZD MAPPING", 120.5, 102, 2.2, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    line(msp, 28, 96, 213, 96, "SYMBOL_THIN", ox, oy)
    rows = [
        ("STW1 (PLC->VFD)", "16#047E = Ready / Standby | 16#047F = RUN"),
        ("STW1.Bit 0",      "ON / OFF1 (Normal Start/Stop Ramp)"),
        ("STW1.Bit 2",      "OFF3 Quick Stop (0 = Wire-Break / E-Stop)"),
        ("STW1.Bit 7",      "Fault Acknowledge (Pulse)"),
        ("STW1.Bit 10",     "PLC Control Active (ALWAYS 1!)"),
        ("ZSW1 (VFD->PLC)", "Bit 1=Ready, Bit 2=Running, Bit 3=Fault"),
        ("NSOLL_A / NIST_A","0..16384 raw  <=>  0.0..100.0 % (1500 RPM)"),
    ]
    for i, (k, v) in enumerate(rows):
        ry = 89 - i * 7.0
        text(msp, k, 33, ry, 1.9, "TEXT_LABEL", ox, oy, style="MONO")
        text(msp, v, 86, ry, 1.85, "TEXT_SMALL", ox, oy, style="MONO")

    # Cable / Terminator / Diagnostics box (bottom-right)
    rect(msp, 224, 42, 172, 66, "SYMBOL", ox, oy)
    text(msp, "COMMISSIONING, SHIELDING & DIAGNOSTICS", 310, 102, 2.2, "TEXT_TITLE", ox, oy, TextEntityAlignment.MIDDLE_CENTER)
    line(msp, 224, 96, 396, 96, "SYMBOL_THIN", ox, oy)
    notes = [
        "• Bus Termination: Active 24VDC terminators at BOTH ends",
        "  prevent loss of bias if Drive 1 or Drive 3 is powered off.",
        "• Shield Continuity: 360° brass clamp on Sub-D / RJ45",
        "  metal connector housings across entire daisy-chain.",
        "• Segregation: >= 200 mm from 400VAC motor cables;",
        "  cross at 90° only where unavoidable.",
        "• Fault Handler: OB86 detects station drop -> triggers",
        "  Line Quick Stop (OFF3) on all 3 drives within 1 scan.",
    ]
    for i, s in enumerate(notes):
        ry = 89 - i * 6.0
        text(msp, s, 229, ry, 1.85, "TEXT_SMALL", ox, oy)

    text(msp, "NOTE: All 4 sheets form drawing set P1-EL-001..004 for Project 1 (TIA Portal V20 + PLCSIM verified).", 28, 30, 2.0, "TEXT_SMALL", ox, oy)


# ---------- Render Helpers ----------

def render_dxf_to_ax(doc: ezdxf.document.Drawing, ax):
    ctx = RenderContext(doc)
    backend = MatplotlibBackend(ax)
    cfg = Configuration(
        background_policy=BackgroundPolicy.WHITE,
        color_policy=ColorPolicy.COLOR,
        min_lineweight=0.15,
    )
    Frontend(ctx, backend, config=cfg).draw_layout(doc.modelspace(), finalize=True)
    ax.set_aspect("equal")
    ax.axis("off")


def main():
    sheets = [
        ("Sheet_01_400VAC_Power_and_STO", draw_sheet_1),
        ("Sheet_02_24VDC_Redundant_PSU_and_Fusing", draw_sheet_2),
        ("Sheet_03_S7_1500_IO_and_Dancer_Sensor", draw_sheet_3),
        ("Sheet_04_PROFIBUS_PROFINET_Topology", draw_sheet_4),
    ]

    pdf_path = OUT_DIR / "3_Drive_Panel_Schematics.pdf"
    with PdfPages(pdf_path) as pdf:
        for fname, draw_fn in sheets:
            doc = setup_doc()
            draw_fn(doc.modelspace(), ox=0, oy=0)
            dxf_path = OUT_DIR / f"{fname}.dxf"
            doc.saveas(dxf_path)

            # High-res A3 landscape PNG & PDF page
            fig = plt.figure(figsize=(16.54, 11.69), dpi=180)
            ax = fig.add_axes([0.01, 0.01, 0.98, 0.98])
            render_dxf_to_ax(doc, ax)
            png_path = OUT_DIR / f"{fname}.png"
            fig.savefig(png_path, dpi=180, facecolor="white")
            pdf.savefig(fig, facecolor="white")
            plt.close(fig)
            print(f"SAVED: {dxf_path}  |  {png_path}")

    # Combined 4-sheet DXF (2x2 grid in Model Space)
    comb = setup_doc()
    gap = 30.0
    offsets = [
        (0, H + gap),
        (W + gap, H + gap),
        (0, 0),
        (W + gap, 0),
    ]
    for (_, draw_fn), (ox, oy) in zip(sheets, offsets):
        draw_fn(comb.modelspace(), ox=ox, oy=oy)
    comb_path = OUT_DIR / "3_Drive_Panel_All_4_Sheets.dxf"
    comb.saveas(comb_path)
    print(f"SAVED: {comb_path}")
    print(f"SAVED: {pdf_path}")


if __name__ == "__main__":
    main()
