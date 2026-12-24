"""
Generate:
  1. docs/diagrams/system_architecture.png  (clean engineering architecture diagram)
  2. docs/Project_1_Case_Study_1Page.pdf    (1-page A4 recruiter-ready case study PDF)
  3. docs/Project_1_Case_Study_1Page.png    (PNG preview for visual inspection)
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from PIL import Image

REPO = Path(r"D:\interview prep\proserv")
DIAG_DIR = REPO / "docs" / "diagrams"
DIAG_DIR.mkdir(parents=True, exist_ok=True)


def box(ax, x, y, w, h, title, lines, fc="#162235", ec="#38bdf8", tc="#f8fafc",
        sc="#cbd5e1", lw=1.6, title_fs=9.5, body_fs=7.6, header_fc=None, r=0.8):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.25,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3
    )
    ax.add_patch(patch)
    if header_fc:
        hdr_h = h * 0.28
        hdr = FancyBboxPatch(
            (x, y + h - hdr_h), w, hdr_h,
            boxstyle=f"round,pad=0.25,rounding_size={r}",
            facecolor=header_fc, edgecolor=ec, linewidth=lw * 0.8, zorder=4
        )
        ax.add_patch(hdr)
        ax.text(x + w / 2, y + h - hdr_h / 2, title, ha="center", va="center",
                fontsize=title_fs, fontweight="bold", color="#ffffff", zorder=5)
        body_top = y + h - hdr_h - 0.9
    else:
        ax.text(x + w / 2, y + h - 2.3, title, ha="center", va="top",
                fontsize=title_fs, fontweight="bold", color=tc, zorder=5)
        body_top = y + h - 5.2

    if lines:
        step = (body_top - y - 1.2) / max(len(lines), 1)
        for i, ln in enumerate(lines):
            ax.text(x + w / 2, body_top - (i + 0.45) * step, ln,
                    ha="center", va="center", fontsize=body_fs, color=sc, zorder=5)


def arrow(ax, x1, y1, x2, y2, color="#38bdf8", lw=1.8, style="<|-|>", label="", lx=None, ly=None, ls="-", fs=7.2):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle=style, mutation_scale=12,
        color=color, linewidth=lw, linestyle=ls, zorder=2
    )
    ax.add_patch(arr)
    if label:
        tx = (x1 + x2) / 2 if lx is None else lx
        ty = (y1 + y2) / 2 if ly is None else ly
        ax.text(tx, ty, label, ha="center", va="center", fontsize=fs,
                fontweight="bold", color=color,
                bbox=dict(boxstyle="round,pad=0.22", facecolor="#0b1220", edgecolor=color, lw=0.8),
                zorder=6)


def make_architecture_diagram():
    fig = plt.figure(figsize=(12.8, 6.8), dpi=200, facecolor="#0b1220")
    ax = fig.add_axes([0.01, 0.01, 0.98, 0.98], facecolor="#0b1220")
    ax.set_xlim(0, 128)
    ax.set_ylim(0, 68)
    ax.axis("off")

    # Title bar
    ax.text(4, 63.5, "SYSTEM ARCHITECTURE — SYNCHRONIZED 3-DRIVE PROFIdrive LINE",
            fontsize=14, fontweight="bold", color="#f8fafc", va="center")
    ax.text(4, 59.8, "Siemens S7-1500 (CPU 1515-2 PN)  |  Standard Telegram 1 (PPO3)  |  50 ms Dancer Tension PID  |  Dual-Channel STO",
            fontsize=8.6, color="#94a3b8", va="center")
    ax.plot([4, 124], [57.2, 57.2], color="#1e293b", lw=1.4)

    # Layer labels on left
    for ly, lbl in [(48.5, "SUPERVISORY"), (33.5, "CONTROL"), (12.0, "FIELD & DRIVES")]:
        ax.text(2.2, ly, lbl, rotation=90, ha="center", va="center",
                fontsize=7.2, fontweight="bold", color="#64748b")

    # 1. HMI Box (Top center)
    box(ax, 38, 43.0, 52, 11.2, "WINCC RUNTIME ADVANCED HMI  (ADDR 2)",
        ["01_Line_Overview: Speed Bars, Dancer Trend, Start/Stop/Reset",
         "02_Diagnostics: STW1 / ZSW1 Bits, Fault Injection & Alarms",
         "Status Priority: Red (Fault) > Green (Run) > Grey (Stopped)"],
        fc="#111c2d", ec="#22c55e", header_fc="#15803d", title_fs=8.8, body_fs=7.4)

    # 2. Safety Relay (Top left)
    box(ax, 6, 43.0, 24, 11.2, "SAFETY RELAY (-K1)",
        ["Pilz PNOZ s4 (SIL3)", "Dual-Channel E-Stop (NC)", "STO CH1 & CH2 (24 VDC)"],
        fc="#201126", ec="#e879f9", header_fc="#86198f", title_fs=8.4, body_fs=7.3)

    # 3. Redundant 24 VDC PSU (Top right)
    box(ax, 98, 43.0, 25, 11.2, "24 VDC REDUNDANT PSU",
        ["2× SITOP PSU8200 (20 A)", "RED1200 + e-Fuses CH1–4", "PLC / HMI / Safety / AI"],
        fc="#1c1917", ec="#f59e0b", header_fc="#b45309", title_fs=8.2, body_fs=7.3)

    # 4. PLC Box (Center)
    box(ax, 32, 24.5, 64, 14.0, "SIMATIC S7-1500  CPU 1515-2 PN  (ADDR 1)  —  DB_LineData",
        ["OB1  Main: Auto-Clear Stop Latch, Global OFF3 Interlock, 3× FB_PROFIdrive_Axis",
         "OB30 (50 ms): FC_Scale_Dancer  →  PID_Compact (±15% trim)  →  3× FB_DriveSim",
         "OB86: Bus / Station Drop Handler → Synchronous OFF3 Quick Stop (< 1 scan)",
         "I/O: DI 16×24V (I0.0–0.7)  ·  DQ 16×24V (Q0.0–0.2)  ·  AI 8×U/I HS (IW64 4–20 mA)"],
        fc="#0f2338", ec="#38bdf8", header_fc="#0369a1", title_fs=9.0, body_fs=7.35)

    # 5. Field Sensor Box (Left bottom)
    box(ax, 6, 5.5, 22, 13.5, "LT_DANCER SENSOR",
        ["4–20 mA (0..27648 raw)", "Target: 12 mA (50.0%)", "Knife-Disc. -X4 + PE Shield",
         "<-691 / >29376 = Fault"],
        fc="#10222e", ec="#06b6d4", header_fc="#0e7490", title_fs=8.0, body_fs=7.0)

    # 6. Three SINAMICS G120 Drives (Bottom center-right)
    drives = [
        (33, "DRIVE 1: CAPSTAN", "ADDR 10  |  7.5 kW", ["Line Master", "0..100% (0..16384)", "STW1/ZSW1 + M1 3~"]),
        (61, "DRIVE 2: FEEDER",  "ADDR 11  |  5.5 kW", ["Ratio Follower", "Master × 0.80–1.20", "STW1/ZSW1 + M2 3~"]),
        (89, "DRIVE 3: TAKE-UP", "ADDR 12  |  5.5 kW", ["PID Trim Follower", "Master + Trim (±15%)", "STW1/ZSW1 + M3 3~"]),
    ]
    for dx, dtitle, dsub, dlines in drives:
        box(ax, dx, 5.5, 24.5, 13.5, f"{dtitle}\n{dsub}",
            dlines, fc="#171f30", ec="#a78bfa", header_fc="#5b21b6", title_fs=7.2, body_fs=7.1)

    # Connections
    arrow(ax, 64, 43.0, 64, 38.7, color="#22c55e", label="PROFINET / S7 Comm (DB_LineData)", lx=64, ly=40.8, fs=6.9)
    arrow(ax, 30.2, 46.5, 34.0, 38.7, color="#e879f9", style="-|>", label="FB (I0.0)", lx=28.2, ly=40.9, fs=6.6)
    arrow(ax, 108, 43.0, 94.0, 38.7, color="#f59e0b", style="-|>", label="24 VDC CH1", lx=105, ly=40.9, fs=6.6)

    # Sensor -> PLC AI
    arrow(ax, 17, 19.2, 34, 24.4, color="#06b6d4", style="-|>", label="4–20 mA (IW64)", lx=22.0, ly=21.9, fs=6.7)

    # Fieldbus trunk line below PLC
    trunk_y = 21.5
    ax.plot([45.2, 101.2], [trunk_y, trunk_y], color="#a78bfa", lw=2.2, zorder=2)
    arrow(ax, 64, 24.5, 64, trunk_y, color="#a78bfa", style="<|-|>", lw=2.0)
    ax.text(73.2, trunk_y + 1.45, "PROFIdrive  —  Standard Telegram 1 (PPO3: STW1 / ZSW1 / NSOLL_A / NIST_A)  +  24 VDC Active Terminators",
            ha="center", va="center", fontsize=6.8, fontweight="bold", color="#c4b5fd",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="#0b1220", edgecolor="#7c3aed", lw=0.7), zorder=7)
    for dx in (45.2, 73.2, 101.2):
        ax.plot([dx, dx], [trunk_y, 19.2], color="#a78bfa", lw=1.9, zorder=2)

    # Hardwired STO bus to all 3 drives
    ax.plot([10, 10], [43.0, 2.6], color="#e879f9", lw=1.6, ls="--", zorder=2)
    ax.plot([10, 108], [2.6, 2.6], color="#e879f9", lw=1.6, ls="--", zorder=2)
    for dx in (45.2, 73.2, 101.2):
        arrow(ax, dx + 6, 2.6, dx + 6, 5.4, color="#e879f9", style="-|>", lw=1.3, ls="--")
    ax.text(59, 1.35, "HARDWIRED DUAL-CHANNEL STO (CH1 & CH2 — 24 VDC FROM -K1)  |  SIMULTANEOUS SAFE TORQUE OFF (Cat. 3 / PL d)",
            ha="center", va="center", fontsize=6.8, fontweight="bold", color="#f0abfc")

    # Active terminators badges
    for tx, lbl in [(38.5, "TERM A"), (107.8, "TERM B")]:
        ax.text(tx, trunk_y, lbl, ha="center", va="center", fontsize=5.8, fontweight="bold",
                color="#f5d0fe", bbox=dict(boxstyle="round,pad=0.2", facecolor="#3b0764", edgecolor="#e879f9", lw=0.8), zorder=6)

    out = DIAG_DIR / "system_architecture.png"
    fig.savefig(out, dpi=200, facecolor="#0b1220")
    plt.close(fig)
    print(f"SAVED: {out}")


def make_one_page_pdf():
    # A4 Portrait (8.27 x 11.69 in)
    fig = plt.figure(figsize=(8.27, 11.69), dpi=200, facecolor="#ffffff")
    ax = fig.add_axes([0, 0, 1, 1], facecolor="#ffffff")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 141.4)
    ax.axis("off")

    # Top Navy Banner
    banner = FancyBboxPatch((0, 123.5), 100, 18.2, boxstyle="square,pad=0", facecolor="#0f172a", edgecolor="none")
    ax.add_patch(banner)
    ax.plot([0, 100], [123.5, 123.5], color="#0284c7", lw=2.8)
    ax.text(4.5, 135.2, "PORTFOLIO CASE STUDY  ·  PROJECT 1", fontsize=8.0, fontweight="bold", color="#38bdf8")
    ax.text(4.5, 130.5, "Synchronized 3-Drive Line with PROFIdrive,", fontsize=16.5, fontweight="bold", color="#ffffff")
    ax.text(4.5, 126.2, "Dancer Tension PID & IEC 60617 Panel CAD", fontsize=14.2, fontweight="bold", color="#cbd5e1")
    ax.text(95.5, 135.2, "TIA Portal V20  |  S7-1500  |  WinCC", fontsize=7.6, color="#94a3b8", ha="right")
    ax.text(95.5, 131.0, "AutoCAD Electrical  |  PLCSIM", fontsize=7.6, color="#94a3b8", ha="right")
    ax.text(95.5, 126.5, "github.com/seif6311/proserv-drive-panel-project", fontsize=6.9, color="#38bdf8", ha="right")

    # Row 1: Problem & Solution (Left) + KPI Pills (Right)
    ax.text(4.5, 119.5, "1. ENGINEERING PROBLEM & SCOPE", fontsize=9.2, fontweight="bold", color="#0f172a")
    ax.plot([4.5, 57], [118.2, 118.2], color="#e2e8f0", lw=1.0)
    summary = (
        "Continuous winding and extrusion lines require tight speed synchronization across multiple\n"
        "VFDs without snapping or piling material. This project delivers an end-to-end industrial\n"
        "control package: reusable PROFIdrive STW1/ZSW1 SCL blocks on S7-1500, a deterministic\n"
        "50 ms dancer-tension PID loop, fail-safe sensor/bus fault handling, a 2-screen WinCC HMI,\n"
        "and a 4-sheet IEC 60617 electrical panel schematic package — all verified in PLCSIM."
    )
    ax.text(4.5, 116.5, summary, fontsize=7.25, color="#334155", va="top", linespacing=1.42)

    kpis = [
        ("3 Axes", "Capstan · Feeder · Take-Up"),
        ("50 ms", "OB30 Deterministic PID"),
        ("Telegram 1", "STW1/ZSW1 + Bit 10 Lock"),
        ("4 Sheets", "IEC 60617 A3 DWG/DXF/PDF"),
    ]
    for idx, (big, small) in enumerate(kpis):
        row, col = divmod(idx, 2)
        kx = 60.5 + col * 18.2
        ky = 112.0 - row * 9.0
        p = FancyBboxPatch((kx, ky), 16.8, 7.6, boxstyle="round,pad=0.2,rounding_size=0.8",
                           facecolor="#f1f5f9", edgecolor="#cbd5e1", lw=0.8)
        ax.add_patch(p)
        ax.text(kx + 8.4, ky + 4.9, big, ha="center", va="center", fontsize=10.0, fontweight="bold", color="#0369a1")
        ax.text(kx + 8.4, ky + 2.0, small, ha="center", va="center", fontsize=5.8, color="#475569")

    # Row 2: System Architecture Diagram (full width)
    ax.text(4.5, 100.0, "2. SYSTEM ARCHITECTURE", fontsize=9.2, fontweight="bold", color="#0f172a")
    ax.plot([4.5, 95.5], [98.7, 98.7], color="#e2e8f0", lw=1.0)
    arch_img = Image.open(DIAG_DIR / "system_architecture.png")
    ax.imshow(arch_img, extent=[4.5, 95.5, 50.8, 97.6], aspect="auto", zorder=3)

    # Row 3: Live HMI Screenshot (Left) + Engineering Highlights (Right)
    ax.text(4.5, 47.4, "3. LIVE WINCC RUNTIME ADVANCED HMI", fontsize=9.2, fontweight="bold", color="#0f172a")
    ax.plot([4.5, 50.5], [46.1, 46.1], color="#e2e8f0", lw=1.0)
    hmi_img = Image.open(REPO / "hmi" / "01_Line_Overview_Running.png")
    ax.imshow(hmi_img, extent=[4.5, 50.5, 19.6, 45.0], aspect="auto", zorder=3)
    rect_hmi = FancyBboxPatch((4.5, 19.6), 46.0, 25.4, boxstyle="square,pad=0", facecolor="none", edgecolor="#94a3b8", lw=0.8, zorder=4)
    ax.add_patch(rect_hmi)

    ax.text(53.0, 47.4, "4. KEY ENGINEERING HIGHLIGHTS & SAFETY", fontsize=8.5, fontweight="bold", color="#0f172a")
    ax.plot([53.0, 95.5], [46.1, 46.1], color="#e2e8f0", lw=1.0)
    bullets = [
        ("Reusable PROFIdrive Block:", "FB_PROFIdrive_Axis enforces Bit 10\n(PLC Control) and maps STW1/ZSW1 + 0..16384 speed."),
        ("4–20 mA Wire-Break Safety:", "FC_Scale_Dancer detects <-691 or >29376\nand drops PID_Compact to Manual (0.0% trim)."),
        ("Synchronous OFF3 Trip:", "Drive fault, NC wire-break, or OB86 station\ndrop halts all 3 VFDs simultaneously in 1 scan."),
        ("Sticky-Stop Fix (OB1):", "Auto-clears Line_Stop so HMI SetBit buttons\nnever lock out subsequent restarts."),
        ("Full EPC Docs:", "I/O List (MD/CSV), Telegram 1 Bit Map, C&E\nMatrix, and FAT Checklist included in docs/."),
    ]
    by = 43.8
    for hdr, body in bullets:
        ax.text(53.2, by, f"▪  {hdr}", fontsize=7.0, fontweight="bold", color="#0369a1", va="top")
        ax.text(55.4, by - 1.75, body, fontsize=6.4, color="#334155", va="top", linespacing=1.25)
        by -= 5.2

    # Row 4: 4-Sheet IEC 60617 Panel CAD strip
    ax.text(4.5, 16.9, "5. IEC 60617 ELECTRICAL PANEL SCHEMATICS  (P1-EL-001 .. P1-EL-004  ·  A3 DWG / DXF / PDF)",
            fontsize=8.6, fontweight="bold", color="#0f172a")
    ax.plot([4.5, 95.5], [15.7, 15.7], color="#e2e8f0", lw=1.0)
    sheets = [
        ("Sheet_01_400VAC_Power_and_STO.png", "Sheet 1: 400V Power & STO"),
        ("Sheet_02_24VDC_Redundant_PSU_and_Fusing.png", "Sheet 2: 24V PSU & e-Fuses"),
        ("Sheet_03_S7_1500_IO_and_Dancer_Sensor.png", "Sheet 3: S7-1500 I/O & AI"),
        ("Sheet_04_PROFIBUS_PROFINET_Topology.png", "Sheet 4: Bus Topology"),
    ]
    sw = 21.6
    gap = 1.53
    for i, (fname, caption) in enumerate(sheets):
        sx = 4.5 + i * (sw + gap)
        img = Image.open(REPO / "cad_drawings" / fname)
        ax.imshow(img, extent=[sx, sx + sw, 4.6, 14.8], aspect="auto", zorder=3)
        ax.add_patch(FancyBboxPatch((sx, 4.6), sw, 10.2, boxstyle="square,pad=0",
                                    facecolor="none", edgecolor="#94a3b8", lw=0.6, zorder=4))
        ax.text(sx + sw / 2, 3.2, caption, ha="center", va="center", fontsize=6.0, fontweight="bold", color="#475569")

    # Footer
    ax.plot([4.5, 95.5], [1.9, 1.9], color="#cbd5e1", lw=0.7)
    ax.text(4.5, 0.95, "Synchronized 3-Drive PROFIdrive Line — Automation & Controls Engineering Portfolio", fontsize=6.0, color="#64748b", va="center")
    ax.text(95.5, 0.95, "Page 1 of 1", fontsize=6.0, fontweight="bold", color="#64748b", ha="right", va="center")

    pdf_out = REPO / "docs" / "Project_1_Case_Study_1Page.pdf"
    png_out = REPO / "docs" / "Project_1_Case_Study_1Page.png"
    fig.savefig(pdf_out, format="pdf", facecolor="white")
    fig.savefig(png_out, dpi=180, facecolor="white")
    plt.close(fig)
    print(f"SAVED: {pdf_out}")
    print(f"SAVED: {png_out}")


if __name__ == "__main__":
    make_architecture_diagram()
    make_one_page_pdf()
