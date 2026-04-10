# 📦 Installation & Setup Guide

## System Requirements

- **Operating System**: Windows 10/11, Linux, or macOS
- **Python**: Version 3.8 or higher
- **RAM**: Minimum 2GB (4GB recommended)
- **Browser**: Chrome, Firefox, Edge, or Safari (latest version)
- **Network**: For web dashboard access

## Step-by-Step Installation

### 1. Install Python

#### Windows:
1. Download Python from https://www.python.org/downloads/
2. Run the installer
3. ✅ **IMPORTANT**: Check "Add Python to PATH"
4. Click "Install Now"
5. Verify installation:
   ```cmd
   python --version
   ```

#### Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install python3 python3-pip
```

#### macOS:
```bash
brew install python3
```

### 2. Verify Python Installation

Open a terminal/command prompt and run:
```bash
python --version
```
or
```bash
python3 --version
```

You should see: `Python 3.8.x` or higher

### 3. Install Project Dependencies

Navigate to the project directory:
```bash
cd c:\Users\sapni\Downloads\omniverse
```

Install required packages:
```bash
pip install -r requirements.txt
```

or if using python3:
```bash
pip3 install -r requirements.txt
```

### 4. Verify Installation

Run the system test:
```bash
python test_system.py
```

Expected output:
```
============================================================
DIGITAL TWIN SYSTEM - COMPONENT TESTS
============================================================
Testing imports...
✓ PLC Simulator imported successfully
✓ VPLC Testing imported successfully
✓ CAN Bus Simulator imported successfully
✓ Omniverse Twin imported successfully
✓ Orchestrator imported successfully

Testing PLC Logic...
✓ PLC Logic tests passed

Testing CAN Bus Simulator...
✓ CAN Bus Simulator tests passed

Testing Omniverse Digital Twin...
✓ Omniverse Digital Twin tests passed

Testing VPLC Framework...
✓ VPLC Framework tests passed

Testing Orchestrator...
✓ Orchestrator tests passed

============================================================
TEST RESULTS: 6 passed, 0 failed
============================================================

✅ All tests passed! System is ready to run.
```

## Running the Application

### Option 1: Web Dashboard (Recommended)

Start the web server:
```bash
cd web_dashboard
python app.py
```

Access the dashboard:
- Open browser to: http://localhost:5000
- Or from network: http://YOUR_IP:5000

### Option 2: Windows Quick Start

Double-click `start.bat` in the project folder.

### Option 3: Standalone Demo

Run without web interface:
```bash
python demo.py
```

## Troubleshooting

### Issue: "Python not found"

**Solution**:
1. Reinstall Python with "Add to PATH" checked
2. Or add Python manually to PATH:
   - Windows: System Properties → Environment Variables → Path
   - Add: `C:\Python3x\` and `C:\Python3x\Scripts\`

### Issue: "pip not found"

**Solution**:
```bash
python -m ensurepip --upgrade
```

### Issue: "Module not found" errors

**Solution**:
```bash
pip install flask flask-cors flask-socketio python-socketio eventlet
```

### Issue: Port 5000 already in use

**Solution 1**: Kill the process using port 5000
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

**Solution 2**: Change the port in `web_dashboard/app.py`:
```python
socketio.run(app, host='0.0.0.0', port=5001, debug=False)
```

### Issue: Dashboard not loading

**Checklist**:
1. ✅ Server is running (check terminal for errors)
2. ✅ Correct URL: http://localhost:5000
3. ✅ Browser console has no errors (F12)
4. ✅ Firewall allows port 5000
5. ✅ Try different browser

### Issue: Real-time updates not working

**Solution**:
1. Check WebSocket connection in browser console
2. Ensure eventlet is installed: `pip install eventlet`
3. Try refreshing the page
4. Check for proxy/firewall blocking WebSocket

### Issue: Simulation runs too slow

**Solution**:
1. Use the speed slider in dashboard
2. Close other applications
3. Reduce update frequency in config.json

### Issue: Import errors in test_system.py

**Solution**:
Ensure you're running from the project root directory:
```bash
cd c:\Users\sapni\Downloads\omniverse
python test_system.py
```

## Dependency Details

### Required Packages:
- **flask** (3.0.0): Web framework
- **flask-cors** (4.0.0): Cross-origin resource sharing
- **flask-socketio** (5.3.5): WebSocket support
- **python-socketio** (5.10.0): Socket.IO implementation
- **eventlet** (0.33.3): Concurrent networking library

### Installation Verification:
```bash
pip list | grep -E "flask|socketio|eventlet"
```

## Network Configuration

### Local Access Only:
Default configuration (localhost:5000)

### Network Access:
1. Find your IP address:
   ```bash
   # Windows
   ipconfig
   
   # Linux/Mac
   ifconfig
   ```

2. Access from other devices:
   ```
   http://YOUR_IP:5000
   ```

3. Ensure firewall allows incoming connections on port 5000

### Firewall Configuration (Windows):
```bash
netsh advfirewall firewall add rule name="Digital Twin" dir=in action=allow protocol=TCP localport=5000
```

## Performance Optimization

### For Better Performance:
1. Close unnecessary applications
2. Use simulation speed 1.0x for real-time
3. Limit browser tabs
4. Use modern browser (Chrome recommended)

### For Slower Systems:
1. Reduce update frequency in config.json
2. Lower simulation speed
3. Close telemetry panel if not needed

## Development Setup

### For Development:
1. Install additional tools:
   ```bash
   pip install pytest black flake8
   ```

2. Enable debug mode in `web_dashboard/app.py`:
   ```python
   socketio.run(app, host='0.0.0.0', port=5000, debug=True)
   ```

3. Use hot reload for frontend changes

## Uninstallation

### Remove Dependencies:
```bash
pip uninstall flask flask-cors flask-socketio python-socketio eventlet -y
```

### Remove Project:
Simply delete the project folder.

## Getting Help

### Check Logs:
- Terminal output shows server logs
- Browser console (F12) shows client errors

### Common Error Messages:

**"Address already in use"**
→ Port 5000 is occupied, change port or kill process

**"Connection refused"**
→ Server not running, start with `python app.py`

**"Module not found"**
→ Dependencies not installed, run `pip install -r requirements.txt`

**"Permission denied"**
→ Run as administrator or use different port (>1024)

## Next Steps

After successful installation:
1. ✅ Read QUICKSTART.md for usage tutorial
2. ✅ Run demo.py for standalone test
3. ✅ Start web dashboard
4. ✅ Explore the interface
5. ✅ Read EXTENSIONS.md for customization

## System Architecture

```
User Browser (Port 5000)
    ↓
Flask Web Server
    ↓
WebSocket (Socket.IO)
    ↓
Orchestrator
    ↓
┌─────────┬──────────┬──────────┬─────────┐
│   PLC   │ CAN Bus  │   Twin   │  VPLC   │
└─────────┴──────────┴──────────┴─────────┘
```

## Support Checklist

Before asking for help:
- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] test_system.py passes all tests
- [ ] Server starts without errors
- [ ] Browser can access localhost:5000
- [ ] WebSocket connection established
- [ ] Checked browser console for errors

## Success Indicators

You'll know it's working when:
1. ✅ Terminal shows: "Starting Digital Twin Dashboard..."
2. ✅ Browser loads the dashboard
3. ✅ Status indicator shows "Stopped"
4. ✅ Click Start → Status changes to "Running"
5. ✅ Stations turn green when active
6. ✅ Metrics update in real-time
7. ✅ Charts show production data

Congratulations! Your digital twin is ready! 🎉
