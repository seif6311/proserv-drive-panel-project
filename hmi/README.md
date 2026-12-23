# HMI — SIMATIC WinCC Runtime Advanced

Two-screen operator interface connected to `DB_LineData` in **S7-1500 (CPU 1515-2 PN)**.

![01 Line Overview Running](01_Line_Overview_Running.png)

## Screens

1. **`01_Line_Overview`**
   - **Drive 1 (Master):** Status circle, actual speed (`40.0%`), speed setpoint (`40.0%`), bar graph
   - **Drive 2 (Feeder Ratio):** Status circle, actual speed (`42.0%`), ratio input (`1.05`, range `0.80–1.20`), bar graph
   - **Drive 3 (Take-Up + PID):** Status circle, actual speed (`40.0%`), live `PID_Trim_Pct` readout (`+0.0%`), bar graph
   - **Dancer Position %:** Vertical bar + readout (`50.0%` target = `12.0 mA`)
   - **Live Trend:** Master speed vs. Dancer arm position
   - **Commands:** `START LINE`, `STOP LINE`, `FAULT RESET`

2. **`02_Diagnostics`**
   - Live `STW1` / `ZSW1` hex & bit indicators for Drives 1–3
   - Simulation fault-injection toggles (`Force_Drive1/2/3_Flt`, `WireBreak_NC`, `Dancer_Raw_Sim`)

## Status Circle Priority & Fix Notes
See [status-circles.md](status-circles.md) for the stacked visibility configuration (**Red > Green > Grey**) and the `OB1` auto-clear `Line_Stop` fix.
