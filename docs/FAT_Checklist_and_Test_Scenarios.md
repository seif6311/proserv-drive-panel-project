# Factory Acceptance Test (FAT) Checklist & Demo Scenarios

Project 1 — **Synchronized 3-Drive Line with PROFIdrive Control**  
Environment: **TIA Portal V20 · S7-1500 (CPU 1515-2 PN) · PLCSIM · SIMATIC WinCC Runtime Advanced**

---

## Test Scenarios

| # | Scenario | Action / Input | Expected Result | Status |
| :-: | :--- | :--- | :--- | :-: |
| **1** | **Normal Start & Ratio Sync** | Set `Master_Speed_SP = 40.0%`, `Feeder_Ratio = 1.05`, press **`START LINE`** | Drive 1 ramps to **`40.0%`**, Drive 2 tracks **`42.0%`**, Drive 3 holds Dancer at **`50.0%`**; all 3 circles turn **Green**; `STW1 = 16#047F` | ✅ Verified |
| **2** | **STOP → START Cycle** | Press **`STOP LINE`**, wait for ramp-down to `0%`, then press **`START LINE`** | `OB1` auto-clears `Line_Stop` (no sticky-stop bug); all 3 drives ramp back to target speeds and turn **Green** | ✅ Verified |
| **3** | **PLC Control Bit (`STW1.Bit 10`)** | Force `STW1.Bit 10 = 0` while `Bit 0 = 1` in Watch Table | `FB_DriveSim` ignores the run command (`ZSW1.Bit 2 = 0`, speed stays `0%`) | ☐ |
| **4** | **Dancer Disturbance (PID Trim)** | Set `DB_LineData.Dancer_Raw_Sim = 18000` (`~65%`) while running | `PID_Compact` outputs trim within `-15% .. +15%`; Take-Up smoothly returns Dancer toward `50.0%` | ☐ |
| **5** | **Wire-Break (`NC`) Quick Stop** | Set `DB_LineData.WireBreak_NC = FALSE` | All 3 drives drop `STW1.Bit 2` (`OFF3`) within 1 scan and decelerate synchronously | ☐ |
| **6** | **4–20 mA Sensor Open-Circuit** | Set `DB_LineData.Dancer_Raw_Sim = -32768` | `FC_Scale_Dancer` sets `Dancer_Fault = TRUE`; `PID_Compact` enters Manual (`0.0%` trim) without slamming Take-Up to `100%` | ☐ |
| **7** | **Drive 2 Fault & Red Priority** | Toggle `Force_Drive2_Flt = TRUE`, then press **`FAULT RESET`** | Drive 2 status circle turns **Red** (overrides Green), whole line trips safely; reset clears fault once cause is removed | ☐ |
| **8** | **OB86 Fieldbus Station Drop** | Trigger `OB86` with `Event_Class = 16#39` | `Bus_Fault_OB86` latches, dropping `OFF3` across all 3 drives simultaneously | ☐ |

---

## PROFIdrive Quick Reference (`Standard Telegram 1 / PPO3`)

| Word | Hex / Bit | Meaning |
| :--- | :--- | :--- |
| **`STW1`** (PLC → VFD) | `16#047E` | Standby / Ready (Bits 1–6 & 10 = `1`, Bit 0 = `0`) |
| **`STW1`** (PLC → VFD) | `16#047F` | RUN command (`Bit 0 = 1`) |
| **`STW1.Bit 2`** | `0` | **OFF3 Quick Stop** (E-Stop / Wire-Break / Drive Fault) |
| **`STW1.Bit 7`** | `1` (pulse) | Fault Acknowledge / Reset |
| **`STW1.Bit 10`** | `1` | PLC Control Active (**must always be `1`**) |
| **`ZSW1`** (VFD → PLC) | `Bit 1 / 2 / 3` | Ready / Operation Enabled (Running) / Fault Active |
| **`NSOLL_A / NIST_A`** | `0 .. 16384` | `0.0 .. 100.0%` (`0 .. 1500 RPM`) |
