# PLC Program - Project 1 Synchronized Multi-Drive Line

**TIA Portal Version:** V20+  
**Simulation:** PLCSIM Advanced or built-in PLCSIM

---

## Quick Start (PLCSIM)

1. Open TIA Portal → Create new project
2. Add S7-1500 CPU 1515-2 PN DC 24V
3. Copy these SCL blocks into your PLC project:
   - `OB1` — Line Start/Stop with auto-clear latch
   - `OB30` — 50 ms dancer PID loop
   - `OB86` — Drive fault monitoring & timestamp logging
   - `FB_PROFIdrive_Axis` — PROFIdrive axis controller (reusable)
   - `FB_DriveSim` — Virtual drive simulator for PLCSIM
   - `FC_Scale_Dancer` — 4–20 mA to % scaling

4. Create Instance DBs for each drive (`IDB_Axis_1`, `IDB_Axis_2`, `IDB_Axis_3`)

---

## OB1 — Line Start/Stop Logic

```iecst
// Auto-clear Line_Stop when not pressed (fixes sticky stop!)
IF NOT HMI_Button_StopLine_Pressed THEN
    #Line_Stop := FALSE;
END_IF;

#Line_Start := NOT #Line_Stop 
           AND #Manual_Enable 
           AND #System_Ready;
```

**HMI Button Actions:**
| Button | Action |
|:---|:---:|
| STOP LINE | `SetBit Line_Stop = 1` |
| START LINE | `SetBit Line_Start = 1` |

---

## OB30 — Dancer Tension PID Loop (50 ms)

```iecst
// 1. Scale LT_Dancer (4-20 mA = 0-27648 raw)
#Dancer_Pct := (REAL(#LT_Dancer_Raw) / 27648.0) * 100.0;

// 2. PID_Compact on 12 mA (50 %) setpoint
#PID_Trim_Pct := PID_Compact(
    SETPOINT := 50.0,
    PV := #Dancer_Pct,
    Kp := #PID_Kp,
    Ki := #PID_Ki,
    KD := #PID_Kd,
    OUT_MIN := -15.0,
    OUT_MAX := +15.0
);

// 3. Compute Take-Up reference
#Drive3_SpeedPct := #Master_SpeedPct + #PID_Trim_Pct;

// 4. Quick Stop Interlock
IF NOT #iQuickStop_NC (STO OK) 
   OR #Drive1_Fault OR #Drive2_Fault OR #Drive3_Fault
   OR #WireBreak_Switch = 0 THEN
    #Line_Stop := TRUE;      // Trip all drives
    #STW1_Bit2 := FALSE;     // OFF3 state
END_IF;
```

---

## FB_PROFIdrive_Axis — Reusable Axis Controller

```iecst
// Decode ZSW1 status word
#qReadyToRun := #iZSW1.%X1;     // Bit 1
#qRunning    := #iZSW1.%X2;     // Bit 2
#qFault      := #iZSW1.%X3;     // Bit 3
#qWarning    := #iZSW1.%X7;     // Bit 7

// Build STW1 control word (Bit 10 = PLC Control ALWAYS 1!)
#tmpSTW1 := 16#047E;            // Standby: bits 2,3,4,5,6,10 = TRUE

IF NOT #iQuickStop_NC THEN
    #tmpSTW1.%X2 := FALSE;      // OFF3
    #tmpSTW1.%X0 := FALSE;
ELSIF #iEnable AND #iStartCmd AND NOT #qFault THEN
    #tmpSTW1.%X0 := TRUE;       // RUN
END_IF;

if #iFaultReset THEN
    #tmpSTW1.%X7 := TRUE;       // Fault reset pulse
END_IF;

#qSTW1 := #tmpSTW1;
```

---

## Status Circle Logic (HMI Tags)

```pascal
// Stacked circles: red (top) → green (middle) → grey (base)
// Red has highest priority when fault is active
Drive1_Run_Circle_Visible  := Drive1_Run = 1 AND Drive1_Flt <> 1;
Drive1_Fault_Circle_Visible := Drive1_Flt = 1;
// Grey base always visible by default
```

See [HMI implementation](../hmi/status-circles.md) for WinCC/WinCC OA specifics.

---

## Verification Checklist

| Test | Expected Result |
|:---|:---:|
| STOP → START cycle | `Line_Stop` auto-cleared, drives ramp up |
| Drive 2 fault | All 3 drives fault simultaneously |
| Wire-break (NC open) | `OB86` triggers `OFF3` → all stops |
| Dancer 4-20mA open | `FC_Scale_Dancer` returns max → fault alarm |
| HMI status circles | Red > Green > Grey (priority order) |