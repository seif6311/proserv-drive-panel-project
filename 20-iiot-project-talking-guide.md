# IIoT Projects Interview Talking Guide — Proserv Cumbernauld

*(Grounded strictly in your verified files: `Internship Project__Options.pdf`, `Ecommerce_Platform\eisac_api.py`, `Ecommerce_Platform\index.html`, and `Real-Time OEE EISAC\flows (1).json`.)*

---

## 1. Know Your Two IIoT Projects Cleanly (Never Mix Them Up!)

You actually have **two complementary IIoT tracks** from the EISAC internship programme (`Internship Project__Options.pdf` + TIA Portal V20 projects):

1. **Project A — Real-Time OEE Monitoring System (`Real-Time OEE EISAC` + `flows (1).json`):**
   - **Goal:** Monitor machine `Availability`, `Performance`, and `Quality` (`OEE = A × P × Q`) on a Siemens PLC & HMI, stream historical KPIs via **Node-RED** into **InfluxDB v2** (`bucket: OEE`, `measurement: OEE_fixed`), and visualize trends in **Grafana** (+ CSV log export).
   - **Verified Implementation Details:**
     - Node-RED uses `node-red-contrib-s7` over **ISO-on-TCP (Port `102`, Rack `0` / Slot `2`, `1000 ms` poll)** reading `I0.0` (`run`), `DB5,R0` (`Availability`), `DB5,R4` (`Performance`), `DB5,R8` (`Quality`), `MD104` (`Good_Part_Count`), and `MD108` (`Defect_Count`).
     - Uses `change` nodes to tag `msg.topic` and `join` nodes (`count: 3` and `count: 2`) to combine asynchronous PLC tag reads into single atomic JSON payloads before writing to InfluxDB (`port 8086`).
2. **Project B — E-Commerce Platform Integrated with Siemens S7-1200 PLC (`Ecommerce_Platform`):**
   - **Goal:** Bridge an online store (e.g., **WooCommerce**) to industrial actuation on a **Siemens S7-1200 PLC** so customer orders trigger controlled physical sequences (`START_CONVEYOR`, `ACTUATOR_EXTEND`, `VALVE_OPEN`, `MOTOR_START`, `SORTING_ENABLE`, `ALL_STOP`) and return execution status.
   - **Verified Implementation Details:**
     - **`eisac_api.py` (Python Flask REST Middleware, Port `5000`):** Exposes `/api/system/health`, `/api/orders` (`POST`/`GET`), `/api/orders/<id>/status` (`PUT` for PLC completion & `plc_error_code` feedback), `/api/orders/stats`, and `/api/system/webhook` (parses WooCommerce JSON `line_items` by `sku` such as `prd-a1..prd-c1` or keyword fallback, validates inputs, and maps to deterministic integer **`ACTION_CODES` `1–7`**).
     - **`index.html` (Web IIoT Dashboard & Simulator):** Visualizes order lifecycle (`received → processing → transmitting → executing → completed / error / retrying`), digital I/O (`I0.0..I0.7`, `Q0.0..Q0.7`), analog bars, motor speed gauge, Chart.js protocol traffic (`MQTT`, `OPC UA`, `Modbus`), and configurable delay/error-rate simulation. *(Be honest if asked: `index.html` acts as the frontend/simulation console while `eisac_api.py` handles the REST/webhook backend logic and TIA Portal `Ecommerce Platform.ap20` holds the PLC logic.)*

---

## 2. Eight High-Value Technical Talking Points That Impress Proserv Engineers

1. **Clean Separation of Business Logic (`IT`) from Deterministic Control (`OT`):**
   - In `eisac_api.py`, incoming WooCommerce webhooks are **never** allowed to toggle PLC outputs directly. The Flask middleware validates JSON, maps product SKUs to a strict allow-list of integer **`ACTION_CODES` (`1..7`)**, and the **S7-1200 PLC** retains authority over hardware interlocks, execution, and error reporting (`plc_error_code`).
2. **Closed-Loop Feedback (`Order → PLC → Status Update`):**
   - You didn't just send fire-and-forget commands—your API includes `PUT /api/orders/<order_id>/status` accepting both `status` and `plc_error_code`, closing the loop back to the order platform (plus retry handling in the dashboard flow).
3. **Why Non-Optimized Data Blocks (`DB5,R0 / R4 / R8`) Mattered in Node-RED:**
   - Explaining *why* `node-red-contrib-s7` needed explicit byte offsets (`DB5,R0`, `DB5,R4`, `DB5,R8`—each `REAL` occupying 4 bytes) over `ISO-on-TCP Port 102` shows genuine TIA Portal memory mastery—and gives you an easy bridge to why **OPC UA (`4840`)** is preferred in modern Proserv systems (symbolic addressing + X.509 security instead of unencrypted `S7comm`!).
4. **Solving Asynchronous Tag Reads with `join` Nodes:**
   - Polling three tags individually in Node-RED creates 3 separate InfluxDB rows with misaligned timestamps. Using `topic` assignment + a `join` node (`count: 3`) synchronizes `Availability`, `Performance`, and `Quality` into one clean time-series record.
5. **Hardware Selection Discipline (`TIA Selection Tool`):**
   - Per the project specification (`Internship Project__Options.pdf`), using **Siemens TIA Selection Tool** to size the S7-1200 CPU, I/O capacity, Comfort HMI, and power/comms modules—and drawing physical sensor/actuator/PLC wiring diagrams—aligns directly with Proserv's **Hardware** & **Projects** workflow.
6. **Honest Engineering Reflection ("What I'd Upgrade for Industrial / Oil & Gas Production"):**
   - This makes you sound remarkably mature for a 1-year engineer! Mention 4 upgrades you'd make for a real Proserv/energy deployment:
     1. Replace unencrypted `S7comm` (`Port 102`) & plain HTTP (`Port 5000`) with **OPC UA (`SignAndEncrypt`)** or **TLS MQTT Sparkplug B (`Port 8883`)**.
     2. Terminate external webhooks/APIs inside an **IDMZ** (`Purdue Level 3.5`)—never let external e-commerce traffic hit the PLC subnet directly.
     3. Keep all **critical math & safety** (`OEE`, `Total_Parts`, interlocks, `ALL_STOP`) inside the PLC/Flow Computer rather than Node-RED JavaScript (`OEE_fixed` / `Total_Parts`), and add a **bidirectional heartbeat watchdog** + **Store-and-Forward** buffering if InfluxDB/network drops.
     4. Persist order queues in a real database (PostgreSQL/SQLite/Influx) rather than an in-memory Python list (`orders = []` in `eisac_api.py` resets on restart).

---

## 3. Ready-to-Speak Scripts (Choose Based on Question)

### 60-Second Summary (Covers Both Projects Smoothly)
> *"During my EISAC automation work, I implemented IIoT pipelines bridging Siemens PLCs to modern web and time-series tools. On the **Real-Time OEE** system, I read live machine status, part counts, and OEE KPIs (`DB5` reals and `MD` counters) from a Siemens PLC in TIA Portal into **Node-RED** over `ISO-on-TCP`, synchronized the tags using `join` nodes, and logged time-series metrics into **InfluxDB** for **Grafana** dashboards alongside Comfort HMI CSV exports.*
>
> *On the **E-Commerce-to-PLC** integration, I built a Python **Flask REST API** (`eisac_api.py`) that receives WooCommerce order webhooks, validates and maps SKUs into strict integer action codes (`1–7` like conveyor start, actuator extend, valve open, or all-stop), passes commands toward an **S7-1200**, and accepts `PUT` status and `plc_error_code` feedback—paired with a live web monitoring dashboard. For an industrial Proserv environment, of course, I'd harden that architecture by using OPC UA or TLS Sparkplug B, placing the API in an IDMZ, and keeping all deterministic control and safety interlocks strictly inside the PLC."*

---

## 4. Likely Interviewer Follow-Ups & Exact Answers

1. **"How did Node-RED talk to the Siemens PLC, and why would Proserv do it differently?"**
   - *"In my OEE flow, Node-RED used `node-red-contrib-s7` over `ISO-on-TCP` (Port 102, Rack 0/Slot 2) reading non-optimized offsets like `DB5,R0` and `MD104`. That's fast for lab/local prototypes, but `S7comm` has no modern encryption and relies on fixed byte offsets—whereas in a Proserv production panel, we'd use **OPC UA** (`Port 4840` with X.509 certificates and symbolic nodes) or **Modbus TCP** (`Port 502`) segmented behind an industrial firewall."*
2. **"If an external web order says `VALVE_OPEN`, what stops a bug or bad webhook from opening a valve unsafely?"**
   - *"First, the Flask middleware strictly validates payloads against an allow-listed `ACTION_CODES` dictionary—never passing arbitrary text or raw coil addresses. Second, the PLC treats incoming IT commands purely as high-level requests subject to local hardware permissives, interlocks, `Auto/Manual` mode, and hardwired `NC` E-Stop / `ALL_STOP` trips. Third, for real plant OT security, external web services stay in an IDMZ rather than having direct network access to Level 1 PLCs."*
3. **"Did you test it with real hardware or simulation?"**
   - *(Always be 100% honest!)* Explain clearly which parts ran against TIA Portal / PLCSIM / hardware in your EISAC setup vs. the browser dashboard simulator (`index.html`) used to test latency, error-rate retries, and I/O visualization. Honesty + clear technical understanding scores **far** higher than exaggerating!
