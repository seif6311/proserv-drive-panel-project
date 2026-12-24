# Cause & Effect (C&E) Matrix — Project 1 (3-Drive PROFIdrive Line)

This matrix maps every initiating **Cause** (safety, sensor, drive, and fieldbus faults) to its deterministic **Effect** across hardware safety (`STO`), PLC control (`STW1`/`PID_Compact`), and HMI/panel indicators.

**Legend:** `X` = Active Action · `P` = Pulse · `—` = No Direct Action

| Cause (Initiating Event) | Trigger / Condition | E1: Hardwired `STO` CH1/CH2 Drop (`-K1`) | E2: All 3 VFDs `OFF3` (`STW1.Bit 2 = 0`) | E3: Clear `Line_Start` | E4: `PID_Compact` → Manual (`0.0%`) | E5: HMI Status Circle → **Red** | E6: `Lamp_Fault_Red` (`Q0.1`) & Horn (`Q0.2`) | Reset Method |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **C1: E-Stop Pushbutton (`-S1`)** | Dual-channel `NC` opens | **X** | **X** | **X** | **X** | **X** | **X** | Release `-S1` + Safety Reset `-S2` + HMI Reset |
| **C2: Wire-Break Limit Switch** | `WireBreak_NC` (`I0.1`) = `0` | — | **X** | **X** | **X** | **X** | **X** | Restore switch + HMI **`FAULT RESET`** |
| **C3: `LT_Dancer` Open-Circuit / Overrange** | `IW64 < -691` or `> 29376` | — | — | — | **X** | — *(Dancer Fault alarm)* | **X** | Repair `4–20 mA` loop (auto-recovers cleanly) |
| **C4: Drive 1 Fault (Capstan)** | `ZSW1.Bit 3 = 1` (`Force_Drive1_Flt`) | — | **X** *(all 3)* | **X** | **X** | **X** *(D1)* | **X** | Clear cause + HMI **`FAULT RESET`** (`Bit 7` P) |
| **C5: Drive 2 Fault (Feeder)** | `ZSW1.Bit 3 = 1` (`Force_Drive2_Flt`) | — | **X** *(all 3)* | **X** | **X** | **X** *(D2)* | **X** | Clear cause + HMI **`FAULT RESET`** (`Bit 7` P) |
| **C6: Drive 3 Fault (Take-Up)** | `ZSW1.Bit 3 = 1` (`Force_Drive3_Flt`) | — | **X** *(all 3)* | **X** | **X** | **X** *(D3)* | **X** | Clear cause + HMI **`FAULT RESET`** (`Bit 7` P) |
| **C7: Fieldbus Station Drop (`OB86`)** | `Event_Class = 16#39` | — | **X** *(all 3)* | **X** | **X** | **X** *(all 3)* | **X** | Restore link + HMI **`FAULT RESET`** |
| **C8: `STW1.Bit 10` Forced `0`** | PLC control bit lost | — | — *(ignores `Bit 0`)* | — | **X** *(D1 not running)* | — *(shows Grey)* | — | Restore `STW1.Bit 10 = 1` |
| **C9: Normal `STOP LINE` Command** | HMI `SetBit Line_Stop` | — | — *(`OFF1` ramp)* | **X** *(auto-cleared)* | **X** | — *(Grey)* | — | Press **`START LINE`** |

> **Design Note:** Notice why **C3 (`LT_Dancer` open-circuit)** drops `PID_Compact` to **Manual (`0.0%` trim)** instead of letting the PID wind up to `+15%` or slam Take-Up to `100%` — preventing web snap or motor overspeed during sensor failure.
