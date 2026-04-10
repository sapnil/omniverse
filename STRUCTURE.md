# Project Structure

```
omniverse/
│
├── plc_simulator/                  # PLC Ladder Logic Simulator
│   ├── __init__.py
│   └── ladder_logic.py            # Main PLC controller with ladder logic
│
├── vplc_testing/                   # VPLC Structured Testing Framework
│   ├── __init__.py
│   └── test_framework.py          # Automated test suite for PLC validation
│
├── can_bus_simulator/              # CAN Bus Telemetry Simulator
│   ├── __init__.py
│   └── can_simulator.py           # Raspberry Pi CAN bus data collection
│
├── omniverse_twin/                 # Omniverse Digital Twin
│   ├── __init__.py
│   └── digital_twin.py            # 3D scene and visualization management
│
├── shared/                         # Shared Components
│   ├── __init__.py
│   └── orchestrator.py            # Main system orchestrator
│
├── web_dashboard/                  # Web Application
│   ├── app.py                     # Flask backend with WebSocket support
│   └── static/
│       └── index.html             # Interactive dashboard UI
│
├── config.json                     # Configuration file
├── requirements.txt                # Python dependencies
├── README.md                       # Comprehensive documentation
├── start.bat                       # Windows startup script
├── demo.py                         # Standalone demo script
└── test_system.py                  # System verification tests
```

## Component Descriptions

### 1. PLC Simulator (plc_simulator/)
- **ladder_logic.py**: Implements PLC ladder logic with 4 rungs per station
  - Rung 1: Emergency Stop Logic
  - Rung 2: Start Condition
  - Rung 3: Running Logic
  - Rung 4: Completion Logic
- Manages 5 assembly stations with state machines
- 10ms scan cycle for real-time control

### 2. VPLC Testing (vplc_testing/)
- **test_framework.py**: Structured testing framework
  - Emergency stop tests
  - Normal cycle tests
  - Interlock validation tests
- Automated pass/fail reporting
- Setup → Execute → Verify pattern

### 3. CAN Bus Simulator (can_bus_simulator/)
- **can_simulator.py**: Simulates Raspberry Pi collecting vehicle data
  - Standard CAN message format
  - OBD-II PID simulation
  - Real-time telemetry generation
  - Error code injection

### 4. Omniverse Twin (omniverse_twin/)
- **digital_twin.py**: Digital twin visualization interface
  - 3D scene state management
  - Robot pose updates
  - Conveyor animation
  - Vehicle tracking
  - USD export capability

### 5. Shared Components (shared/)
- **orchestrator.py**: Main system integration
  - Coordinates all subsystems
  - Manages simulation loop
  - Handles vehicle flow
  - Calculates metrics
  - Provides unified API

### 6. Web Dashboard (web_dashboard/)
- **app.py**: Flask backend
  - REST API endpoints
  - WebSocket real-time updates
  - Control command handling
- **static/index.html**: Interactive UI
  - Real-time metrics display
  - Control buttons
  - 3D visualization
  - Charts and graphs
  - Telemetry cards

## Data Flow

```
┌─────────────────┐
│  Web Dashboard  │ ← User Interface
└────────┬────────┘
         │ WebSocket/REST
         ↓
┌─────────────────┐
│  Orchestrator   │ ← Main Controller
└────────┬────────┘
         │
    ┌────┴────┬────────┬──────────┐
    ↓         ↓        ↓          ↓
┌───────┐ ┌──────┐ ┌──────┐ ┌─────────┐
│  PLC  │ │ CAN  │ │ Twin │ │  VPLC   │
│ Logic │ │ Bus  │ │ Viz  │ │  Test   │
└───────┘ └──────┘ └──────┘ └─────────┘
```

## Key Features by Component

### PLC Simulator
- ✓ Ladder logic implementation
- ✓ State machine control
- ✓ I/O simulation
- ✓ Emergency stop handling
- ✓ Cycle time management

### VPLC Testing
- ✓ Automated test execution
- ✓ Test case management
- ✓ Pass/fail reporting
- ✓ Error tracking

### CAN Bus Simulator
- ✓ Multi-vehicle support
- ✓ Real-time data generation
- ✓ Error code injection
- ✓ Standard CAN format

### Omniverse Twin
- ✓ 3D scene representation
- ✓ Real-time updates
- ✓ Color-coded states
- ✓ Animation support

### Web Dashboard
- ✓ Real-time visualization
- ✓ Interactive controls
- ✓ Metrics tracking
- ✓ Chart display
- ✓ Responsive design

## Metrics Tracked

1. **Production Metrics**
   - Vehicles produced
   - Vehicles in production
   - Average cycle time
   - Throughput (vehicles/min)

2. **System Metrics**
   - Total errors
   - PLC scan cycles
   - System uptime
   - Simulation speed

3. **Efficiency Metrics**
   - Overall efficiency %
   - Error rate %
   - Active stations count

4. **Telemetry Data**
   - RPM
   - Temperature
   - Battery voltage
   - Fuel level
   - Error codes

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/start | Start simulation |
| POST | /api/stop | Stop simulation |
| POST | /api/pause | Pause/resume |
| POST | /api/speed | Set speed |
| POST | /api/emergency-stop | Trigger E-stop |
| POST | /api/reset-emergency | Reset E-stop |
| GET | /api/metrics | Get metrics |
| GET | /api/visualization | Get scene state |
| GET | /api/telemetry | Get vehicle data |
| POST | /api/test | Run tests |

## WebSocket Events

| Event | Direction | Description |
|-------|-----------|-------------|
| connect | Client → Server | Client connected |
| connected | Server → Client | Connection confirmed |
| metrics_update | Server → Client | Metrics data |
| visualization_update | Server → Client | Scene state |
| telemetry_update | Server → Client | Vehicle data |
