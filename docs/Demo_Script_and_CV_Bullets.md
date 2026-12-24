# 3-Minute Demo Video Storyboard & CV Bullet Bank

## Ready-to-Use CV Bullets (Action + Tech + Engineering Result)

Pick 2–3 bullets that best match the job description:

- **Controls & Drives:** *Engineered a synchronized 3-drive winding/extrusion control system in Siemens TIA Portal V20 (`S7-1500 CPU 1515-2 PN`) using a reusable PROFIdrive `STW1/ZSW1` SCL function block (`Telegram 1`), ratio-following feeder control (`0.80–1.20×`), and a deterministic `50 ms` `OB30` `PID_Compact` dancer-tension trim loop (`±15%`).*
- **Fault Handling & Safety:** *Implemented `OB86` fieldbus station-drop handling, `NC` wire-break quick-stop interlocks (`OFF3`), and NAMUR-style `4–20 mA` open-circuit diagnostics (`< -691` / `> 29376` raw) that freeze `PID_Compact` in Manual (`0.0%` trim) to prevent web snap and runaway speed.*
- **HMI & Simulation:** *Built a 2-screen SIMATIC WinCC Runtime Advanced HMI with priority-layered status indicators (`Red > Green > Grey`), live dancer trends, and a hardware-free `FB_DriveSim` virtual drive simulator in PLCSIM — resolving sticky-stop latch bugs via single-scan `OB1` auto-clear logic.*
- **Electrical Panel CAD:** *Authored a 4-sheet ISO A3 **IEC 60617** electrical schematic package (`DWG`/`DXF`/`PDF`) covering `400 VAC` power distribution, `aR` semiconductor fusing, dual-channel `STO` (`PNOZ s4`), redundant `24 VDC` PSUs with selective electronic fusing, knife-disconnect `4–20 mA` terminals, and active bus terminators.*

---

## 3-Minute Screen Recording Script (OBS Studio → MP4 / GitHub GIF)

| Time | Scene | What to Show | Talking Point |
| :--- | :--- | :--- | :--- |
| **`0:00 – 0:25`** | **Intro & Architecture** | Show `README.md` with Architecture Diagram + 4-sheet CAD PDF | *"This is a simulated 3-drive winding line in TIA Portal V20 with PROFIdrive control, 50 ms dancer PID, WinCC HMI, and IEC 60617 panel schematics."* |
| **`0:25 – 1:10`** | **Normal Start & Sync** | Hit **`START LINE`** at `40%` master, `1.05` ratio → show `40% / 42% / 40%`, dancer steady at `50%`, all 3 circles **Green** | *"Drive 1 leads at 40%, Drive 2 tracks 1.05× ratio at 42%, and Drive 3 holds dancer position at 50% with `STW1 = 16#047F`."* |
| **`1:10 – 1:45`** | **Dancer Disturbance** | Change `Dancer_Raw_Sim` to `18000` (~`65%`) in Watch Table → show `PID_Trim_Pct` react and trend settle back to `50%` | *"When dancer tension drifts, the 50 ms `OB30` `PID_Compact` loop trims Drive 3 smoothly back to 50%."* |
| **`1:45 – 2:30`** | **Injected Faults** | (1) Set `Dancer_Raw_Sim = -32768` → PID drops to Manual (`0.0%` trim). (2) Toggle `Force_Drive2_Flt = TRUE` → Drive 2 turns **Red**, whole line trips synchronously! | *"On a broken 4–20 mA wire, PID holds safe instead of slamming Take-Up to 100%. On a Drive 2 fault, all 3 drives execute `OFF3` simultaneously."* |
| **`2:30 – 3:00`** | **Reset & STOP/START** | Press **`FAULT RESET`**, then cycle **`STOP LINE` → `START LINE`** cleanly | *"One reset clears the latched fault, and my `OB1` auto-clear logic guarantees clean STOP/START cycles every time."* |
