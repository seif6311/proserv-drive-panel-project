# HMI — WinCC Status Circle Implementation

## Problem
User reported that STOP → START cycle doesn't restart the line.

## Root Cause
`OB1` uses `Line_Stop` latch that is never auto-cleared, and STOP/START buttons have incorrect `ResetBit` usage.

## Solution
See the stacked status circles design below.

---

## Stacked Status Circles Design

### Visual Layer Order (per drive)

```
Z-Order (Back → Front):
┌─────────────────────────────────────┐
│ 1. Grey Base Circle    (#808080)   │ ← Always ON (default)
│ 2. Green Run Circle    (#00FF00)   │ ← Visible when DriveX_Run = 1
│ 3. Red Fault Circle    (#FF0000)   │ ← Visible when DriveX_Flt = 1
└─────────────────────────────────────┘
```

### TIA Portal HMI Property Configuration

| Property | Value |
|:---|:---:|
| **Grey Base** | Fill: `#808080`, Visibility: Always ON, Z-Order: Bottom |
| **Green Run** | Fill: `#00FF00`, Visibility: `DriveX_Run = 1`, Z-Order: Middle |
| **Red Fault** | Fill: `#FF0000`, Visibility: `DriveX_Flt = 1`, Z-Order: Top |

### Priority Rule
```
IF DriveX_Flt = 1    THEN show RED (highest)
ELSE IF DriveX_Run = 1 THEN show GREEN
ELSE                     show GREY (default)
```

---

## STOP/START Logic Fix

### Before (Broken)
- STOP: `SetBit Line_Stop = 1`
- START: `SetBit Line_Start = 1` + `ResetBit Line_Stop = 1`
- → `ResetBit` never fires when line is already stopped

### After (Fixed)
- STOP: `SetBit Line_Stop = 1`
- START: `SetBit Line_Start = 1`
- `OB1` auto-clears `Line_Stop` in next scan cycle

```iecst
// OB1 fixed logic
IF NOT HMI_Button_StopLine_Pressed THEN
    #Line_Stop := FALSE;      // Auto-reset allows restart
END_IF;

#Line_Start := NOT #Line_Stop AND #Manual_Enable AND #System_Ready;
```

---

## Animation on Fault

Add a 400 ms blinker for active faults:

| Time | Color |
|:---|:---:|
| Even cycles | `#FF0000` (red) |
| Odd cycles | `#FFFF00` (yellow) |

Bind to a `Timer` variable updated in `OB35` (100 ms).