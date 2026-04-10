# 🚀 Quick Start Guide

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Edge)

## Installation (3 Steps)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Verify Installation
```bash
python test_system.py
```
You should see: "✅ All tests passed! System is ready to run."

### Step 3: Start the Dashboard
```bash
python web_dashboard/app.py
```
Or simply double-click `start.bat` on Windows.

## Access the Dashboard
Open your browser to: **http://localhost:5000**

## First Run Tutorial

### 1. Start the Simulation
Click the **▶ Start** button in the control panel.

### 2. Observe the Assembly Line
Watch the 5 stations as they process vehicles:
- 🟢 Green = Station is actively working
- ⚪ Gray = Station is idle
- 🔵 Blue = Station completed a cycle
- 🔴 Red = Station has an error

### 3. Monitor Metrics
The dashboard shows real-time data:
- **Production Metrics**: Vehicles produced, cycle time, throughput
- **System Status**: Errors, PLC cycles, uptime
- **Efficiency**: Overall efficiency %, error rate

### 4. View Telemetry
Scroll down to see CAN bus data from vehicles:
- RPM, Temperature, Battery Voltage
- Error codes (if any)

### 5. Adjust Simulation Speed
Use the **Simulation Speed** slider to speed up or slow down (0.1x - 5x).

### 6. Test Emergency Stop
Click **🚨 Emergency Stop** to halt all stations immediately.
Click **Reset E-Stop** to resume normal operation.

### 7. Run Tests
Click **Run VPLC Tests** to execute the automated test suite.

## Alternative: Standalone Demo

If you want to test without the web interface:
```bash
python demo.py
```

This runs a 30-second simulation with console output.

## Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### Port 5000 already in use
Edit `web_dashboard/app.py` and change the port:
```python
socketio.run(app, host='0.0.0.0', port=5001, debug=False)
```

### Dashboard not updating
- Check browser console for errors (F12)
- Ensure WebSocket connection is established
- Try refreshing the page

### Simulation runs too fast/slow
Use the speed slider or edit `config.json`:
```json
"simulation": {
  "default_speed": 1.0
}
```

## Understanding the Assembly Line

### Station 1: Chassis Welding (3.0s)
Welds the vehicle chassis frame together.

### Station 2: Body Assembly (4.5s)
Assembles the body panels onto the chassis.

### Station 3: Paint Application (5.0s)
Applies paint coating to the vehicle body.

### Station 4: Engine Installation (6.0s)
Installs the engine and drivetrain components.

### Station 5: Final Assembly (4.0s)
Completes final assembly and quality checks.

## Key Metrics Explained

### Cycle Time
Average time to complete one vehicle through all stations.

### Throughput
Number of vehicles completed per minute.

### Efficiency
Percentage of successful completions vs. total attempts.

### Error Rate
Percentage of errors encountered during production.

## Advanced Features

### Modify Station Cycle Times
Edit `config.json` to change how long each station takes:
```json
{
  "id": 1,
  "name": "Chassis_Welding",
  "cycle_time": 3.0
}
```

### Add More Vehicles
The system automatically manages vehicle flow. Increase simulation speed to see more vehicles.

### Export Scene Data
The Omniverse twin can export scene state to JSON format for external visualization tools.

## Network Access

To access from other devices on your network:
1. Find your IP address: `ipconfig` (Windows) or `ifconfig` (Linux/Mac)
2. Access from other devices: `http://YOUR_IP:5000`

## Next Steps

1. ✅ Run the basic simulation
2. ✅ Experiment with speed controls
3. ✅ Trigger emergency stops
4. ✅ Run VPLC tests
5. ✅ Monitor telemetry data
6. ✅ Customize station parameters

## Support

For detailed documentation, see:
- `README.md` - Full documentation
- `STRUCTURE.md` - Project architecture
- Code comments - Inline documentation

## Demo Video Script

1. Start simulation
2. Show stations activating one by one
3. Adjust speed to 3x
4. Show metrics updating in real-time
5. Trigger emergency stop
6. Reset and resume
7. Run VPLC tests
8. Show telemetry data

Enjoy your digital twin demo! 🏭🚗✨
