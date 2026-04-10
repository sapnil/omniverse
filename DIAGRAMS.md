# 📊 System Diagrams & Visual Guide

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE LAYER                         │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │              Web Browser (http://localhost:5000)               │  │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────────┐ │  │
│  │  │ Controls │ │ Metrics  │ │  Charts  │ │   Telemetry      │ │  │
│  │  │ Buttons  │ │ Display  │ │ Timeline │ │   Vehicle Data   │ │  │
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────────────┘ │  │
│  └───────────────────────────────────────────────────────────────┘  │
└──────────────────────────────┬──────────────────────────────────────┘
                               │ HTTP REST API + WebSocket (Socket.IO)
                               │ Port 5000
┌──────────────────────────────▼──────────────────────────────────────┐
│                      WEB APPLICATION LAYER                           │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │                    Flask Web Server                            │  │
│  │  ┌────────────────┐              ┌────────────────────────┐   │  │
│  │  │  REST API      │              │  WebSocket Server      │   │  │
│  │  │  - /api/start  │              │  - metrics_update      │   │  │
│  │  │  - /api/stop   │              │  - visualization_update│   │  │
│  │  │  - /api/pause  │              │  - telemetry_update    │   │  │
│  │  │  - /api/speed  │              │  - 500ms interval      │   │  │
│  │  └────────────────┘              └────────────────────────┘   │  │
│  └───────────────────────────────────────────────────────────────┘  │
└──────────────────────────────┬──────────────────────────────────────┘
                               │ Python Function Calls
┌──────────────────────────────▼──────────────────────────────────────┐
│                    ORCHESTRATION LAYER                               │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │              Digital Twin Orchestrator                         │  │
│  │  ┌──────────────────┐  ┌──────────────────┐                  │  │
│  │  │ Simulation Loop  │  │  Metrics Engine  │                  │  │
│  │  │ - 10ms cycle     │  │  - Production    │                  │  │
│  │  │ - Speed control  │  │  - Efficiency    │                  │  │
│  │  │ - Vehicle flow   │  │  - System status │                  │  │
│  │  └──────────────────┘  └──────────────────┘                  │  │
│  └───────────────────────────────────────────────────────────────┘  │
└──────┬──────────────┬──────────────┬──────────────┬────────────────┘
       │              │              │              │
       │              │              │              │
┌──────▼──────┐ ┌────▼─────┐ ┌──────▼──────┐ ┌────▼──────────┐
│             │ │          │ │             │ │               │
│  PLC LOGIC  │ │ CAN BUS  │ │ OMNIVERSE   │ │ VPLC TESTING  │
│  SIMULATOR  │ │ SIMULATOR│ │   TWIN      │ │   FRAMEWORK   │
│             │ │          │ │             │ │               │
└─────────────┘ └──────────┘ └─────────────┘ └───────────────┘
```

## Data Flow Diagram

```
┌─────────┐
│  USER   │
│ CLICKS  │
│ "START" │
└────┬────┘
     │
     ▼
┌─────────────────┐
│ HTTP POST       │
│ /api/start      │
└────┬────────────┘
     │
     ▼
┌─────────────────────────┐
│ Orchestrator.start()    │
│ - Create thread         │
│ - Start simulation loop │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────────────────────┐
│         SIMULATION LOOP (10ms)          │
│  ┌───────────────────────────────────┐  │
│  │ 1. Update Station Inputs          │  │
│  │    - Part present                 │  │
│  │    - Cycle start                  │  │
│  └───────────────┬───────────────────┘  │
│                  ▼                       │
│  ┌───────────────────────────────────┐  │
│  │ 2. Execute PLC Scan Cycle         │  │
│  │    - Run all 20 ladder rungs      │  │
│  │    - Update station states        │  │
│  │    - Set outputs                  │  │
│  └───────────────┬───────────────────┘  │
│                  ▼                       │
│  ┌───────────────────────────────────┐  │
│  │ 3. Update CAN Bus Data            │  │
│  │    - Generate telemetry           │  │
│  │    - Simulate vehicle sensors     │  │
│  │    - Inject error codes           │  │
│  └───────────────┬───────────────────┘  │
│                  ▼                       │
│  ┌───────────────────────────────────┐  │
│  │ 4. Update Omniverse Twin          │  │
│  │    - Station colors               │  │
│  │    - Robot poses                  │  │
│  │    - Vehicle positions            │  │
│  └───────────────┬───────────────────┘  │
│                  ▼                       │
│  ┌───────────────────────────────────┐  │
│  │ 5. Calculate Metrics              │  │
│  │    - Production count             │  │
│  │    - Cycle times                  │  │
│  │    - Efficiency                   │  │
│  └───────────────────────────────────┘  │
└─────────────────────────────────────────┘
     │ Every 500ms
     ▼
┌─────────────────────────┐
│ WebSocket Emit          │
│ - metrics_update        │
│ - visualization_update  │
│ - telemetry_update      │
└────┬────────────────────┘
     │
     ▼
┌─────────────────┐
│ Browser Updates │
│ - Metrics       │
│ - Charts        │
│ - Visualization │
│ - Telemetry     │
└─────────────────┘
```

## PLC Ladder Logic Flow

```
STATION STATE MACHINE:

    ┌──────┐
    │ IDLE │ ◄──────────────────────┐
    └───┬──┘                        │
        │                           │
        │ Part Present = TRUE       │
        │ Station Ready = TRUE      │
        │ Cycle Start = TRUE        │
        │                           │
        ▼                           │
    ┌─────────┐                     │
    │ RUNNING │                     │
    └────┬────┘                     │
         │                          │
         │ Timer >= Cycle Time      │
         │                          │
         ▼                          │
    ┌───────────┐                   │
    │ COMPLETED │                   │
    └─────┬─────┘                   │
          │                         │
          │ Move to next station    │
          │                         │
          └─────────────────────────┘

LADDER LOGIC RUNGS (per station):

Rung 1: Emergency Stop
├─┤ Emergency_Stop ├─────────( Robot_Active = FALSE )
                    └─────────( Conveyor_Run = FALSE )
                    └─────────( Error_Light = TRUE )

Rung 2: Start Condition
├─┤/Emergency_Stop├─┤ Part_Present ├─┤ Station_Ready ├─┤ Cycle_Start ├─( State = RUNNING )

Rung 3: Running Logic
├─┤ State==RUNNING ├─────────( Robot_Active = TRUE )
                    └─────────( Conveyor_Run = FALSE )
                    └─────────( Timer += dt )

Rung 4: Completion Logic
├─┤ State==COMPLETED ├────────( Robot_Active = FALSE )
                      └────────( Conveyor_Run = TRUE )
                      └────────( State = IDLE )
```

## Assembly Line Layout

```
┌─────────────────────────────────────────────────────────────────────┐
│                      ASSEMBLY LINE (Top View)                        │
└─────────────────────────────────────────────────────────────────────┘

    [0,0,0]      [10,0,0]     [20,0,0]     [30,0,0]     [40,0,0]
       │            │            │            │            │
       ▼            ▼            ▼            ▼            ▼
   ┌───────┐    ┌───────┐    ┌───────┐    ┌───────┐    ┌───────┐
   │  🤖   │    │  🤖   │    │  🤖   │    │  🤖   │    │  🤖   │
   │Station│    │Station│    │Station│    │Station│    │Station│
   │   1   │    │   2   │    │   3   │    │   4   │    │   5   │
   └───┬───┘    └───┬───┘    └───┬───┘    └───┬───┘    └───┬───┘
       │            │            │            │            │
   Chassis      Body Assy    Paint App    Engine       Final
   Welding                                 Install      Assy
   (3.0s)       (4.5s)       (5.0s)       (6.0s)       (4.0s)
       │            │            │            │            │
       └────────────┴────────────┴────────────┴────────────┘
                    Conveyor Belt ═══════════════════════►
```

## Vehicle Flow Through Stations

```
TIME: 0s
Station 1: [🚗] ← Vehicle enters
Station 2: [ ]
Station 3: [ ]
Station 4: [ ]
Station 5: [ ]

TIME: 3s (Station 1 complete)
Station 1: [ ]
Station 2: [🚗] ← Vehicle moves
Station 3: [ ]
Station 4: [ ]
Station 5: [ ]

TIME: 7.5s (Station 2 complete)
Station 1: [🚗] ← New vehicle
Station 2: [ ]
Station 3: [🚗] ← Vehicle moves
Station 4: [ ]
Station 5: [ ]

TIME: 12.5s (Station 3 complete)
Station 1: [ ]
Station 2: [🚗]
Station 3: [ ]
Station 4: [🚗] ← Vehicle moves
Station 5: [ ]

TIME: 18.5s (Station 4 complete)
Station 1: [🚗]
Station 2: [ ]
Station 3: [🚗]
Station 4: [ ]
Station 5: [🚗] ← Vehicle moves

TIME: 22.5s (Station 5 complete)
Station 1: [ ]
Station 2: [🚗]
Station 3: [ ]
Station 4: [🚗]
Station 5: [ ] → 🚗 ✅ COMPLETED!
```

## CAN Bus Message Structure

```
┌─────────────────────────────────────────┐
│         CAN Message Format              │
├─────────────────────────────────────────┤
│ CAN ID (11-bit)  │  Data (8 bytes)      │
├──────────────────┼──────────────────────┤
│ 0x0C (Speed)     │  [speed_data]        │
│ 0x0D (RPM)       │  [rpm_data]          │
│ 0x05 (Temp)      │  [temp_data]         │
│ 0x42 (Battery)   │  [battery_data]      │
│ 0x2F (Fuel)      │  [fuel_data]         │
└──────────────────┴──────────────────────┘

Example RPM Message:
┌────────┬──────────────────────────┐
│ CAN ID │ 0x0D                     │
├────────┼──────────────────────────┤
│ Data   │ 0x04 0xB0 (1200 RPM)     │
├────────┼──────────────────────────┤
│ Format │ struct.pack('>H', 1200)  │
└────────┴──────────────────────────┘
```

## Dashboard Layout

```
┌─────────────────────────────────────────────────────────────────┐
│                    🏭 AUTOMOTIVE ASSEMBLY DIGITAL TWIN           │
│         Real-time PLC Control • CAN Bus • Omniverse Viz         │
├─────────────────────────────────────────────────────────────────┤
│ [▶ Start] [⏹ Stop] [⏸ Pause] [🚨 E-Stop] [Reset] [Run Tests]  │
│ Simulation Speed: [━━━●━━━━━━] 1.0x              ● Running     │
├─────────────────────────────────────────────────────────────────┤
│ ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐   │
│ │ 📊 Production   │ │ ⚙️ System       │ │ 🎯 Efficiency   │   │
│ │ Produced: 42    │ │ Errors: 3       │ │ Efficiency: 93% │   │
│ │ In Prod: 3      │ │ Cycles: 15420   │ │ Error Rate: 7%  │   │
│ │ Cycle: 22.5s    │ │ Uptime: 350s    │ │ Active: 3/5     │   │
│ │ Throughput: 7/m │ │ Speed: 1.0x     │ │                 │   │
│ └─────────────────┘ └─────────────────┘ └─────────────────┘   │
├─────────────────────────────────────────────────────────────────┤
│                    🏭 Assembly Line Visualization                │
│  ┌──────┐    ┌──────┐    ┌──────┐    ┌──────┐    ┌──────┐    │
│  │  🤖  │    │  🤖  │    │  🤖  │    │  🤖  │    │  🤖  │    │
│  │ 🟢   │    │ ⚪   │    │ 🟢   │    │ ⚪   │    │ 🟢   │    │
│  │Chassis│   │ Body │    │Paint │    │Engine│    │Final │    │
│  │RUNNING│   │ IDLE │    │RUNNING│   │ IDLE │    │RUNNING│   │
│  └──────┘    └──────┘    └──────┘    └──────┘    └──────┘    │
├─────────────────────────────────────────────────────────────────┤
│                    📈 Production Timeline                        │
│  Vehicles │                                                      │
│    50 │                                          ╱─             │
│    40 │                                    ╱────                │
│    30 │                              ╱────                      │
│    20 │                        ╱────                            │
│    10 │                  ╱────                                  │
│     0 └────────────────────────────────────────────────────     │
│         0s    50s   100s  150s  200s  250s  300s  350s          │
├─────────────────────────────────────────────────────────────────┤
│                    🚗 Vehicle Telemetry (CAN Bus)                │
│ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐           │
│ │ VEH_0001 │ │ VEH_0002 │ │ VEH_0003 │ │ VEH_0004 │           │
│ │ RPM: 1200│ │ RPM: 850 │ │ RPM: 1850│ │ RPM: 0   │           │
│ │ Temp: 87°│ │ Temp: 92°│ │ Temp: 88°│ │ Temp: 25°│           │
│ │ Batt: 13.│ │ Batt: 12.│ │ Batt: 13.│ │ Batt: 12.│           │
│ │ Err: None│ │ Err: P030│ │ Err: None│ │ Err: None│           │
│ └──────────┘ └──────────┘ └──────────┘ └──────────┘           │
└─────────────────────────────────────────────────────────────────┘
```

## File Dependency Graph

```
web_dashboard/app.py
    │
    ├─► shared/orchestrator.py
    │       │
    │       ├─► plc_simulator/ladder_logic.py
    │       │
    │       ├─► can_bus_simulator/can_simulator.py
    │       │
    │       ├─► omniverse_twin/digital_twin.py
    │       │
    │       └─► vplc_testing/test_framework.py
    │
    └─► static/index.html
            │
            ├─► Socket.IO Client
            │
            └─► Chart.js
```

## State Transition Diagram

```
┌─────────────────────────────────────────────────────────┐
│                  SYSTEM STATES                          │
└─────────────────────────────────────────────────────────┘

         ┌──────────┐
    ┌───│ STOPPED  │◄──────────────┐
    │   └──────────┘               │
    │        │                      │
    │ start()│                 stop()│
    │        ▼                      │
    │   ┌──────────┐                │
    │   │ RUNNING  │────────────────┘
    │   └──────────┘
    │        │  ▲
    │ pause()│  │ pause()
    │        ▼  │
    │   ┌──────────┐
    └──►│ PAUSED   │
        └──────────┘
             │
    emergency_stop()
             │
             ▼
        ┌──────────┐
        │  ERROR   │
        └──────────┘
             │
    reset_emergency()
             │
             ▼
        ┌──────────┐
        │ STOPPED  │
        └──────────┘
```

## Metrics Calculation Flow

```
┌─────────────────────────────────────────┐
│         METRICS CALCULATION             │
└─────────────────────────────────────────┘

PLC Stations Data
    │
    ├─► Total Completed = Σ(station.completed_count)
    │
    ├─► Total Errors = Σ(station.error_count)
    │
    ├─► Active Stations = Count(state == RUNNING)
    │
    └─► Cycle Times = [station.timer for each station]

Orchestrator Data
    │
    ├─► Vehicles Produced = total_vehicles_produced
    │
    ├─► Vehicles In Production = len(vehicles_in_production)
    │
    └─► Uptime = current_time - start_time

Calculated Metrics
    │
    ├─► Average Cycle Time = uptime / max(1, total_completed)
    │
    ├─► Throughput = total_completed / (uptime / 60)
    │
    ├─► Efficiency = (completed / (completed + errors)) * 100
    │
    └─► Error Rate = (errors / completed) * 100
```

---

These diagrams provide a visual understanding of the system architecture,
data flow, and component interactions. Use them as reference when exploring
or extending the digital twin system.
