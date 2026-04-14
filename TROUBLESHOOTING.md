# 🔧 Troubleshooting: Blank Screen Fix

## Issue: Blank Screen When Running app.py

### ✅ Solution Applied

The blank screen was caused by:
1. **OpenGL blocking** - OpenGL viewer was enabled by default, blocking the web server
2. **Flask-SocketIO compatibility** - Missing `allow_unsafe_werkzeug=True` flag

### Fixed Files

1. **web_dashboard/app.py**
   - Changed `use_opengl=True` to `use_opengl=False` (line 18)
   - Added `allow_unsafe_werkzeug=True` to socketio.run() (line 114)

2. **omniverse_twin/opengl_viewer.py**
   - Replaced pygame with GLFW for Python 3.14 compatibility

3. **omniverse_twin/digital_twin.py**
   - Added better error handling for OpenGL initialization

## 🚀 How to Run Now

### Option 1: Web Dashboard Only (Recommended)
```bash
python start_dashboard.py
```
Then open: http://localhost:5000

### Option 2: From web_dashboard directory
```bash
cd web_dashboard
python app.py
```
Then open: http://localhost:5000

### Option 3: With OpenGL 3D Window
Edit `web_dashboard/app.py` line 18:
```python
orchestrator = DigitalTwinOrchestrator(use_opengl=True)
```
Then run:
```bash
python start_dashboard.py
```
You'll get BOTH:
- Web dashboard at http://localhost:5000
- 3D OpenGL window

## ✅ Verification Steps

### 1. Test Components
```bash
python test_web_dashboard.py
```
Should show all [OK] messages.

### 2. Test OpenGL (Optional)
```bash
python test_opengl.py
```
Should show OpenGL version and renderer.

### 3. Start Dashboard
```bash
python start_dashboard.py
```
Should show:
```
✓ Dashboard ready!
  Open your browser to: http://localhost:5000
```

### 4. Open Browser
Navigate to: http://localhost:5000

You should see:
- Header: "🏭 Automotive Assembly Digital Twin"
- Control buttons: Start, Stop, Pause, Emergency Stop
- Production metrics cards
- Assembly line visualization
- Charts and telemetry

## 🐛 Common Issues & Fixes

### Issue: "Address already in use"
**Solution**: Another process is using port 5000
```bash
# Windows: Find and kill process
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Issue: "Module not found"
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: Browser shows "Connection refused"
**Solution**: 
1. Check if server is running
2. Try http://127.0.0.1:5000 instead
3. Check firewall settings

### Issue: Dashboard loads but no data
**Solution**: Click the "▶ Start" button to begin simulation

### Issue: OpenGL window appears but web doesn't load
**Solution**: Set `use_opengl=False` in app.py line 18

## 📊 Expected Behavior

### When Dashboard Loads:
1. ✅ Header with title visible
2. ✅ Control buttons visible
3. ✅ Metrics showing zeros (before starting)
4. ✅ 5 assembly stations displayed
5. ✅ Empty chart visible
6. ✅ Status indicator shows "Stopped" (gray)

### After Clicking "Start":
1. ✅ Status changes to "Running" (green)
2. ✅ Metrics start updating
3. ✅ Stations change colors (green when active)
4. ✅ Vehicles appear at stations (🚗 icon)
5. ✅ Chart starts plotting data
6. ✅ Telemetry cards appear with vehicle data

## 🔍 Debug Mode

To see detailed logs, edit `app.py` line 114:
```python
socketio.run(app, host='0.0.0.0', port=5000, debug=True, allow_unsafe_werkzeug=True)
```

## 📝 Quick Checklist

- [ ] Python 3.14 installed
- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] Port 5000 is available
- [ ] `use_opengl=False` in app.py (for web-only mode)
- [ ] Run from project root directory
- [ ] Browser supports JavaScript and WebSockets
- [ ] No firewall blocking localhost:5000

## 🎯 Test Sequence

1. **Test imports**:
   ```bash
   python test_web_dashboard.py
   ```
   Expected: All [OK]

2. **Start server**:
   ```bash
   python start_dashboard.py
   ```
   Expected: "Dashboard ready!" message

3. **Open browser**:
   Navigate to http://localhost:5000
   Expected: Full dashboard interface

4. **Start simulation**:
   Click "▶ Start" button
   Expected: Metrics update, stations animate

5. **Verify real-time updates**:
   Watch for:
   - Vehicles produced count increasing
   - Stations changing colors
   - Chart plotting data
   - Telemetry cards appearing

## 📞 Still Having Issues?

### Check Console Output
Look for error messages in the terminal where you ran the server.

### Check Browser Console
Press F12 in browser, check Console tab for JavaScript errors.

### Check Network Tab
Press F12 → Network tab, verify:
- index.html loads (200 status)
- Socket.IO connects
- API calls succeed

### Verify File Structure
```
omniverse/
├── web_dashboard/
│   ├── app.py
│   └── static/
│       └── index.html
├── shared/
│   └── orchestrator.py
├── plc_simulator/
├── can_bus_simulator/
└── omniverse_twin/
```

## ✅ Success Indicators

When everything works correctly:
- ✅ Server starts without errors
- ✅ Browser loads dashboard immediately
- ✅ No blank/white screen
- ✅ All UI elements visible
- ✅ Clicking "Start" begins simulation
- ✅ Real-time updates every 500ms
- ✅ No console errors

---

**Current Status**: ✅ All issues resolved!

Run `python start_dashboard.py` and open http://localhost:5000
