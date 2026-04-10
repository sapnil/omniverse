# 🏭 Automotive Assembly Digital Twin - Complete Overview

## 🎯 Project Summary

An interactive, web-based digital twin demonstration for automotive vehicle assembly that simulates a complete production line with:
- **PLC Ladder Logic** controlling 5 robotic assembly stations
- **VPLC Structured Testing** for automated validation
- **CAN Bus Telemetry** simulating Raspberry Pi data collection
- **Omniverse Digital Twin** for 3D visualization
- **Real-time Web Dashboard** with interactive controls

## 🌟 Key Features

### 1. PLC Ladder Logic Simulator
✅ 5 assembly stations with realistic cycle times
✅ 4 ladder logic rungs per station (20 total)
✅ State machine control (IDLE → RUNNING → COMPLETED → ERROR)
✅ Emergency stop functionality
✅ Interlock logic for safety
✅ 10ms scan cycle (100Hz)

### 2. VPLC Structured Testing Framework
✅ Automated test suite execution
✅ 3 core test cases (emergency stop, normal cycle, interlocks)
✅ Setup → Execute → Verify pattern
✅ Pass/fail reporting with error messages
✅ Extensible test framework

### 3. CAN Bus Simulator (Raspberry Pi)
✅ Multi-vehicle telemetry monitoring
✅ Standard CAN message format (OBD-II PIDs)
✅ Real-time data: RPM, temperature, battery, fuel
✅ Error code injection (5% rate)
✅ Struct-packed binary data

### 4. Omniverse Digital Twin
✅ 3D scene representation
✅ Real-time robot pose updates
✅ Color-coded station states
✅ Conveyor belt animation
✅ Vehicle tracking through production
✅ USD export capability

### 5. Web Dashboard
✅ Real-time metrics visualization
✅ Interactive controls (Start/Stop/Pause/E-Stop)
✅ Simulation speed control (0.1x - 5x)
✅ Production timeline charts (Chart.js)
✅ Live telemetry data display
✅ WebSocket real-time updates (500ms)
✅ Responsive design

## 📊 Monitored Metrics

### Production Metrics
- Vehicles produced (total count)
- Vehicles in production (current)
- Average cycle time (seconds)
- Throughput (vehicles/minute)

### System Metrics
- Total errors (cumulative)
- PLC scan cycles (total)
- System uptime (seconds)
- Simulation speed (multiplier)

### Efficiency Metrics
- Overall efficiency (%)
- Error rate (%)
- Active stations (count/5)

### Telemetry Data (per vehicle)
- RPM (revolutions per minute)
- Temperature (°C)
- Battery voltage (V)
- Fuel level (%)
- Error codes (DTC)

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Web Browser (UI)                      │
│  - Dashboard Controls  - Real-time Charts  - Telemetry  │
└────────────────────┬────────────────────────────────────┘
                     │ HTTP/WebSocket (Port 5000)
                     ↓
┌─────────────────────────────────────────────────────────┐
│              Flask Web Server + Socket.IO                │
│  - REST API  - WebSocket Events  - Static Files         │
└────────────────────┬────────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────────┐
│                  Main Orchestrator                       │
│  - Simulation Loop  - Vehicle Flow  - Metrics Calc      │
└──┬──────────┬──────────┬──────────┬─────────────────────┘
   │          │          │          │
   ↓          ↓          ↓          ↓
┌──────┐  ┌──────┐  ┌──────┐  ┌──────────┐
│ PLC  │  │ CAN  │  │ Twin │  │   VPLC   │
│Logic │  │ Bus  │  │ Viz  │  │   Test   │
└──────┘  └──────┘  └──────┘  └──────────┘
```

## 🔧 Technical Stack

### Backend
- **Python 3.8+**: Core language
- **Flask 3.0**: Web framework
- **Flask-SocketIO 5.3**: WebSocket support
- **Eventlet 0.33**: Async networking

### Frontend
- **HTML5**: Structure
- **CSS3**: Styling with gradients and animations
- **JavaScript (ES6)**: Interactivity
- **Socket.IO Client**: Real-time communication
- **Chart.js**: Data visualization

### Data Formats
- **JSON**: API responses and configuration
- **Binary (struct)**: CAN bus messages
- **WebSocket**: Real-time updates

## 📁 Project Structure

```
omniverse/
├── plc_simulator/           # PLC ladder logic controller
│   ├── __init__.py
│   └── ladder_logic.py     # 5 stations, 20 rungs, state machines
│
├── vplc_testing/            # Structured testing framework
│   ├── __init__.py
│   └── test_framework.py   # Test runner, 3 test cases
│
├── can_bus_simulator/       # CAN bus telemetry
│   ├── __init__.py
│   └── can_simulator.py    # Vehicle data, CAN messages
│
├── omniverse_twin/          # Digital twin visualization
│   ├── __init__.py
│   └── digital_twin.py     # Scene state, robot poses
│
├── shared/                  # Integration layer
│   ├── __init__.py
│   └── orchestrator.py     # Main controller, metrics
│
├── web_dashboard/           # Web application
│   ├── app.py              # Flask server, REST API, WebSocket
│   └── static/
│       └── index.html      # Interactive dashboard UI
│
├── config.json              # Configuration parameters
├── requirements.txt         # Python dependencies
├── README.md                # Main documentation
├── QUICKSTART.md            # Quick start guide
├── INSTALL.md               # Installation guide
├── STRUCTURE.md             # Architecture details
├── EXTENSIONS.md            # Extension examples
├── start.bat                # Windows launcher
├── demo.py                  # Standalone demo
├── test_system.py           # System verification
└── .gitignore               # Git ignore rules
```

## 🚀 Quick Start (3 Steps)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Verify System
```bash
python test_system.py
```

### 3. Start Dashboard
```bash
python web_dashboard/app.py
```

Access: http://localhost:5000

## 🎮 Usage Guide

### Dashboard Controls

| Control | Function |
|---------|----------|
| ▶ Start | Begin simulation |
| ⏹ Stop | Stop completely |
| ⏸ Pause | Pause/resume |
| 🚨 E-Stop | Emergency stop all stations |
| Reset E-Stop | Clear emergency condition |
| Run Tests | Execute VPLC test suite |
| Speed Slider | Adjust 0.1x - 5x speed |

### Assembly Stations

| Station | Process | Cycle Time |
|---------|---------|------------|
| 1 | Chassis Welding | 3.0s |
| 2 | Body Assembly | 4.5s |
| 3 | Paint Application | 5.0s |
| 4 | Engine Installation | 6.0s |
| 5 | Final Assembly | 4.0s |

### Station States

| Color | State | Description |
|-------|-------|-------------|
| 🟢 Green | RUNNING | Station actively working |
| ⚪ Gray | IDLE | Station waiting for part |
| 🔵 Blue | COMPLETED | Cycle just finished |
| 🔴 Red | ERROR | Emergency stop or fault |

## 🔌 API Reference

### REST Endpoints

```
POST   /api/start              Start simulation
POST   /api/stop               Stop simulation
POST   /api/pause              Pause/resume
POST   /api/speed              Set speed (body: {speed: float})
POST   /api/emergency-stop     Trigger E-stop
POST   /api/reset-emergency    Reset E-stop
GET    /api/metrics            Get current metrics
GET    /api/visualization      Get scene state
GET    /api/telemetry          Get vehicle data
POST   /api/test               Run VPLC tests
```

### WebSocket Events

```
Client → Server:
  connect                      Initial connection

Server → Client:
  connected                    Connection confirmed
  metrics_update               Metrics data (500ms)
  visualization_update         Scene state (500ms)
  telemetry_update            Vehicle data (500ms)
```

## 📈 Performance Characteristics

- **PLC Scan Rate**: 100 Hz (10ms cycle)
- **Dashboard Update**: 2 Hz (500ms)
- **Simulation Speed**: 0.1x - 5.0x adjustable
- **Concurrent Vehicles**: Up to 5 in production
- **Memory Usage**: ~50-100 MB
- **CPU Usage**: ~5-10% (1x speed)
- **Network Latency**: <50ms (local)

## 🧪 Testing Coverage

### VPLC Test Cases
1. **Emergency Stop Test**: Verifies all stations halt
2. **Normal Cycle Test**: Validates complete cycle
3. **Part Present Interlock**: Ensures safety logic

### System Tests
1. Import verification
2. PLC logic validation
3. CAN bus functionality
4. Omniverse twin operations
5. VPLC framework
6. Orchestrator integration

## 🎓 Educational Value

### Learning Objectives
- Industrial automation concepts
- PLC ladder logic programming
- Digital twin architecture
- Real-time data visualization
- IoT data collection (CAN bus)
- Web-based SCADA systems
- Industry 4.0 principles

### Use Cases
- University courses (automation, IoT)
- Training programs (manufacturing)
- Trade shows and demos
- Proof of concept presentations
- Research and development

## 🔒 Safety Features

- Emergency stop with immediate halt
- Interlock logic (part present, station ready)
- Error detection and tracking
- State machine validation
- Automated testing framework
- Graceful error handling

## 🌐 Deployment Options

### Local Development
```bash
python web_dashboard/app.py
```
Access: http://localhost:5000

### Network Deployment
Accessible on LAN at: http://YOUR_IP:5000

### Production Deployment
```bash
pip install gunicorn
gunicorn -k eventlet -w 1 -b 0.0.0.0:5000 web_dashboard.app:app
```

### Docker Deployment (Future)
```dockerfile
FROM python:3.9
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
CMD ["python", "web_dashboard/app.py"]
```

## 📊 Data Flow

```
1. User clicks "Start" in browser
   ↓
2. HTTP POST to /api/start
   ↓
3. Orchestrator starts simulation thread
   ↓
4. PLC scan cycle executes (10ms)
   ↓
5. Stations update states
   ↓
6. CAN bus generates telemetry
   ↓
7. Omniverse updates visualization
   ↓
8. Metrics calculated
   ↓
9. WebSocket emits updates (500ms)
   ↓
10. Browser receives and displays data
```

## 🎨 Customization Options

### Configuration (config.json)
- Station cycle times
- PLC scan rate
- Update frequency
- Error injection rate
- Server port

### Extensions (see EXTENSIONS.md)
- Add new stations
- Custom telemetry parameters
- Additional PLC rungs
- New metrics
- Custom test cases
- Data logging
- Predictive maintenance
- Database integration

## 📚 Documentation

- **README.md**: Main documentation
- **QUICKSTART.md**: 5-minute tutorial
- **INSTALL.md**: Detailed installation
- **STRUCTURE.md**: Architecture details
- **EXTENSIONS.md**: Customization guide
- **Inline Comments**: Code documentation

## 🤝 Contributing

This is a demonstration project. Extensions welcome:
- Additional assembly stations
- More complex ladder logic
- Advanced 3D visualization
- Machine learning integration
- Predictive maintenance
- OPC UA integration
- Cloud connectivity

## 📝 License

Educational demonstration project.
Free to use, modify, and extend.

## 🎯 Project Goals Achieved

✅ PLC ladder logic simulation
✅ VPLC structured testing
✅ CAN bus telemetry collection
✅ Omniverse digital twin integration
✅ Real-time web visualization
✅ Interactive controls
✅ Efficiency metrics monitoring
✅ Shareable web application
✅ Parameter adjustment (speed slider)
✅ Start/stop controls
✅ Emergency stop functionality

## 🚀 Future Enhancements

- 3D rendering with Three.js or Babylon.js
- Real Omniverse USD integration
- OPC UA protocol support
- MQTT for IoT connectivity
- Machine learning for predictive maintenance
- Historical data analysis
- Multi-line simulation
- Mobile app interface
- Cloud deployment (AWS/Azure)
- Docker containerization

## 📞 Support

For issues or questions:
1. Check INSTALL.md for troubleshooting
2. Review inline code comments
3. Run test_system.py for diagnostics
4. Check browser console (F12) for errors

## 🎉 Success Metrics

Your system is working when:
- ✅ All tests pass (test_system.py)
- ✅ Dashboard loads at localhost:5000
- ✅ Stations animate when running
- ✅ Metrics update in real-time
- ✅ Charts show production data
- ✅ Telemetry displays vehicle data
- ✅ Controls respond immediately

---

**Built with ❤️ for Industry 4.0 education and demonstration**

**Technologies**: Python • Flask • Socket.IO • Chart.js • HTML5 • CSS3 • JavaScript

**Version**: 1.0.0

**Last Updated**: 2024
