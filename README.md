# 🏭 Automotive Assembly Digital Twin Demo

An interactive Omniverse-based digital twin demonstration for automotive vehicle assembly with real-time PLC control, CAN bus telemetry, and web-based visualization.

## 🎯 Features

### 1. **PLC Ladder Logic Simulator**
- 5 assembly stations with realistic cycle times
- Ladder logic rungs for emergency stop, start conditions, running logic, and completion
- State machine control (IDLE → RUNNING → COMPLETED → ERROR)
- Real-time I/O simulation

### 2. **VPLC Structured Testing**
- Automated test framework for PLC logic validation
- Test cases for emergency stop, normal cycles, and interlocks
- Pass/fail reporting with detailed results

### 3. **CAN Bus Simulator (Raspberry Pi)**
- Simulates vehicle telemetry data collection
- Real-time monitoring of RPM, temperature, battery voltage, fuel level
- Error code injection and tracking
- Standard CAN message format

### 4. **Omniverse Digital Twin**
- 3D scene representation of assembly line
- Real-time robot pose updates
- Conveyor belt animation
- Vehicle tracking through production stages
- Color-coded station states

### 5. **Web Dashboard**
- Real-time metrics visualization
- Interactive controls (Start/Stop/Pause/Emergency Stop)
- Simulation speed control (0.1x - 5x)
- Production timeline charts
- Live telemetry data display
- WebSocket-based real-time updates

## 📊 Monitored Metrics

- **Production**: Vehicles produced, in-production count, cycle time, throughput
- **Efficiency**: Overall efficiency %, error rate %, active stations
- **System**: PLC scan cycles, uptime, simulation speed
- **Telemetry**: RPM, temperature, battery voltage, error codes per vehicle

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager

### Installation

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Run the application:**
```bash
cd web_dashboard
python app.py
```

3. **Access the dashboard:**
Open your browser to: `http://localhost:5000`

## 🎮 Usage

### Dashboard Controls

1. **▶ Start** - Begin the simulation
2. **⏹ Stop** - Stop the simulation completely
3. **⏸ Pause** - Pause/resume the simulation
4. **🚨 Emergency Stop** - Trigger emergency stop on all stations
5. **Reset E-Stop** - Clear emergency stop condition
6. **Run VPLC Tests** - Execute automated test suite
7. **Simulation Speed Slider** - Adjust speed from 0.1x to 5x

### Assembly Stations

1. **Chassis Welding** (3.0s cycle time)
2. **Body Assembly** (4.5s cycle time)
3. **Paint Application** (5.0s cycle time)
4. **Engine Installation** (6.0s cycle time)
5. **Final Assembly** (4.0s cycle time)

## 🏗️ Architecture

```
omniverse/
├── plc_simulator/          # PLC ladder logic controller
│   └── ladder_logic.py
├── vplc_testing/           # Structured testing framework
│   └── test_framework.py
├── can_bus_simulator/      # CAN bus telemetry simulator
│   └── can_simulator.py
├── omniverse_twin/         # Digital twin visualization
│   └── digital_twin.py
├── shared/                 # Main orchestrator
│   └── orchestrator.py
└── web_dashboard/          # Flask web application
    ├── app.py
    └── static/
        └── index.html
```

## 🔧 Technical Details

### PLC Ladder Logic
- Scan cycle: 10ms
- 4 rungs per station: Emergency Stop, Start Condition, Running Logic, Completion
- Inputs: part_present, station_ready, emergency_stop, cycle_start
- Outputs: robot_active, conveyor_run, station_complete, error_light

### CAN Bus Messages
- Standard CAN IDs for OBD-II PIDs
- Message format: struct-packed binary data
- Update rate: Per PLC scan cycle
- Supported parameters: Speed, RPM, Temperature, Battery, Fuel

### Real-time Communication
- WebSocket (Socket.IO) for bidirectional communication
- Update frequency: 500ms
- REST API for control commands
- JSON data format

## 📈 Performance

- **Simulation Speed**: Adjustable 0.1x - 5x real-time
- **Update Rate**: 500ms for dashboard updates
- **PLC Scan Rate**: 10ms (100Hz)
- **Concurrent Vehicles**: Up to 5 in production simultaneously

## 🧪 Testing

Run the VPLC test suite via:
1. Click "Run VPLC Tests" button in dashboard
2. Or via API: `POST /api/test`

Test coverage:
- Emergency stop functionality
- Normal cycle completion
- Part present interlock
- Station state transitions

## 🌐 API Endpoints

- `POST /api/start` - Start simulation
- `POST /api/stop` - Stop simulation
- `POST /api/pause` - Pause/resume simulation
- `POST /api/speed` - Set simulation speed
- `POST /api/emergency-stop` - Trigger emergency stop
- `POST /api/reset-emergency` - Reset emergency stop
- `GET /api/metrics` - Get current metrics
- `GET /api/visualization` - Get visualization state
- `GET /api/telemetry` - Get vehicle telemetry
- `POST /api/test` - Run VPLC tests

## 🎨 Visualization Features

- **Color-coded stations**: Gray (idle), Green (running), Blue (completed), Red (error)
- **Animated robots**: Pulsing animation when active
- **Real-time charts**: Production timeline with Chart.js
- **Telemetry cards**: Live CAN bus data display
- **Status indicators**: Running/Paused/Stopped with visual feedback

## 🔒 Safety Features

- Emergency stop with immediate halt
- Error detection and tracking
- Interlock logic (part present, station ready)
- State machine validation
- Automated testing framework

## 📦 Deployment

### Local Deployment
```bash
python web_dashboard/app.py
```

### Network Deployment
The app binds to `0.0.0.0:5000`, making it accessible on your local network.
Access via: `http://<your-ip>:5000`

### Production Deployment
For production, use a WSGI server like Gunicorn:
```bash
pip install gunicorn
gunicorn -k eventlet -w 1 -b 0.0.0.0:5000 web_dashboard.app:app
```

## 🎓 Educational Use

This demo is ideal for:
- Industrial automation training
- Digital twin concept demonstration
- PLC programming education
- IoT and Industry 4.0 workshops
- Real-time systems visualization

## 📝 License

This is a demonstration project for educational purposes.

## 🤝 Contributing

This is a demo project. Feel free to extend with:
- Additional assembly stations
- More complex ladder logic
- Advanced visualization (3D rendering)
- Machine learning integration
- Predictive maintenance features

## 📧 Support

For issues or questions, refer to the inline code documentation.

---

**Built with**: Python, Flask, Socket.IO, Chart.js, and ❤️
