# PLC Program — TIA Portal V20 (`S7-1500 CPU 1515-2 PN`)

Ready-to-import **SCL** and **DB** external source files for **Project 1**.

## Files

| File | Block | Purpose |
| :--- | :--- | :--- |
| [DB_LineData.db](DB_LineData.db) | `DB_LineData` | Global tag database (commands, setpoints, `STW1/ZSW1`, PID & sim flags) |
| [FC_Scale_Dancer.scl](FC_Scale_Dancer.scl) | `FC_Scale_Dancer` | Scales `4–20 mA` (`0..27648`) to `0..100%` with `< -691` / `> 29376` wire-break fault detection |
| [FB_PROFIdrive_Axis.scl](FB_PROFIdrive_Axis.scl) | `FB_PROFIdrive_Axis` | Reusable Telegram 1 (`PPO3`) axis controller (`STW1/ZSW1`, Bit 10, `OFF3`, fault reset) |
| [FB_DriveSim.scl](FB_DriveSim.scl) | `FB_DriveSim` | Virtual VFD simulator with 1st-order ramp lag & fault injection for PLCSIM |
| [OB1_Main.scl](OB1_Main.scl) | `Main [OB1]` | Auto-clearing `Line_Stop` latch, global `OFF3` interlock, 3× `FB_PROFIdrive_Axis` calls |
| [OB30_CyclicInterrupt.scl](OB30_CyclicInterrupt.scl) | `CyclicInterrupt [OB30]` | `50 ms` deterministic loop: dancer scaling, `PID_Compact`, drift model, 3× `FB_DriveSim` |
| [OB86_RackOrStationFailure.scl](OB86_RackOrStationFailure.scl) | `OB86` | Latches `Bus_Fault_OB86` on station drop (`16#39`) to trigger synchronous `OFF3` stop |

## How to Import into TIA Portal V20

1. Create a project with **CPU 1515-2 PN** (`V3.x` / `V4.x`).
2. Add a Technology Object **`PID_Compact_1`**:
   - **Input:** `Input` *(not `Input_PER`)* · **Output:** `Output` *(not `Output_PER`)*
   - **Process value limits:** `0.0 .. 100.0 %`
   - **Output value limits:** `-15.0 .. +15.0 %`
   - **PID parameters:** `Kp = 0.6`, `Ti = 4.0 s`, `Td = 0.0 s`
   - **Mode after CPU restart:** Automatic (`3`)
3. Copy the `.db` and `.scl` files into **External source files → Add new external file**, then right-click each → **Generate blocks from source**.
4. Confirm **`OB30`** cyclic time is set to **`50000 µs` (`50 ms`)**.
5. Compile, create unique Instance DBs (`IDB_Axis_1/2/3`, `IDB_DriveSim_1/2/3`) if not auto-generated, and start **PLCSIM**.
