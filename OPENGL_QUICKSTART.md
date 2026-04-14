# 🎮 OpenGL Digital Twin - Quick Start Guide

## ✅ Prerequisites Check

Run this first to verify everything is installed:
```bash
python test_opengl.py
```

Expected output:
```
[OK] GLFW installed
[OK] PyOpenGL installed
[OK] OpenGL Version: 4.x.x
[SUCCESS] All OpenGL components working!
```

## 🚀 Running the OpenGL Demo

### Method 1: Standalone OpenGL Demo (Recommended)
```bash
python run_opengl_demo.py
```

This will:
1. Open a 3D OpenGL window
2. Show the assembly line with 5 stations
3. Start the simulation automatically
4. Print metrics to console every 5 seconds

### Method 2: Test Rendering Only
```bash
python test_opengl_rendering.py
```

This shows a static scene with mock data to verify rendering works.

### Method 3: Web Dashboard + OpenGL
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

## 🎨 What You Should See

### OpenGL Window:
- **Background**: Dark blue/gray
- **Floor**: Grid pattern
- **Stations**: 5 cubes along a line
- **Colors**:
  - Gray = Idle station
  - Green = Active/running station
  - Blue = Completed
  - Red = Error
- **Vehicles**: Red rectangular boxes at stations
- **Animation**: Active robots rotate

### Console Output:
```
[OpenGL] Window created successfully
[OpenGL] Rendering at 60 FPS...
[OpenGL] Scene updated: 5 stations, 0 vehicles
📊 Produced: 0 | In Production: 1 | Stations: 5 | Vehicles: 1
```

## 🐛 Troubleshooting

### Issue: Window opens but is black/blank

**Cause**: Scene not initialized or camera position wrong

**Solution 1**: Verify scene is loaded
```bash
python test_opengl_rendering.py
```
This uses mock data and should always show something.

**Solution 2**: Check console for errors
Look for:
- `[OpenGL] Scene updated: 5 stations`
- `[OpenGL] Rendering at 60 FPS`

If you see these, the scene IS rendering.

**Solution 3**: Wait a few seconds
The simulation takes 2-3 seconds to start producing vehicles.

### Issue: "GLFW initialization failed"

**Solution**: 
```bash
pip install --upgrade glfw
```

### Issue: Window opens then immediately closes

**Cause**: Exception in render loop

**Solution**: Run with error output:
```bash
python run_opengl_demo.py 2>&1 | more
```

Look for `[OpenGL ERROR]` messages.

### Issue: No stations visible

**Cause**: Scene state not being updated

**Check**:
1. Is the simulation started? (orchestrator.start() called?)
2. Is the scene initialized? (orchestrator.initialize() called?)
3. Check console for: `[OpenGL] Scene updated: 5 stations`

**Solution**: Run the test first:
```bash
python test_opengl_rendering.py
```

If this works but the demo doesn't, the issue is with the orchestrator integration.

### Issue: Stations visible but no vehicles

**Cause**: Vehicles haven't been created yet

**Solution**: Wait 5-10 seconds. The simulation:
1. Starts with empty stations
2. Gradually adds vehicles (30% chance per cycle)
3. Takes 3-6 seconds per station

You should see console output like:
```
In Production: 1
In Production: 2
```

### Issue: Low FPS / Laggy

**Solutions**:
1. Close other GPU-intensive applications
2. Update graphics drivers
3. Reduce window size in `opengl_viewer.py`:
   ```python
   viewer = OpenGLViewer(width=800, height=600)
   ```

### Issue: "No module named 'OpenGL'"

**Solution**:
```bash
pip install PyOpenGL PyOpenGL-accelerate
```

## 📊 Understanding the View

### Camera Position
- Looking at center of assembly line (x=20, y=0)
- Positioned at (25, -30, 20) - elevated and to the side
- Shows all 5 stations in view

### Station Positions
```
Station 1: (0, 0, 0)   - Chassis Welding
Station 2: (10, 0, 0)  - Body Assembly
Station 3: (20, 0, 0)  - Paint Application
Station 4: (30, 0, 0)  - Engine Installation
Station 5: (40, 0, 0)  - Final Assembly
```

### Color Meanings
- **Gray (#808080)**: Station idle, waiting for work
- **Green (#00FF00)**: Station running, robot active
- **Blue (#0000FF)**: Station completed cycle
- **Red (#FF0000)**: Station error state

## 🎯 Expected Behavior Timeline

**0-2 seconds**: Window opens, shows gray stations, grid floor

**2-5 seconds**: First vehicle appears at Station 1, turns green

**5-10 seconds**: Vehicle moves through stations, more vehicles added

**10+ seconds**: Multiple vehicles in production, stations cycling colors

**Console every 5s**: Metrics update showing production count

## 🔍 Debug Mode

To see detailed rendering info, the viewer automatically prints:
- FPS every 5 seconds
- Station count
- Vehicle count
- Scene update notifications

Example output:
```
[OpenGL] FPS: 59.8 | Stations: 5 | Vehicles: 3
```

## ✅ Success Checklist

- [ ] `test_opengl.py` passes
- [ ] `test_opengl_rendering.py` shows 5 cubes and 2 vehicles
- [ ] `run_opengl_demo.py` opens window
- [ ] Window shows grid floor
- [ ] 5 stations visible as cubes
- [ ] Console shows "Scene updated: 5 stations"
- [ ] Console shows "Rendering at 60 FPS"
- [ ] After 5 seconds, vehicles appear
- [ ] Stations change color to green when active
- [ ] Metrics print every 5 seconds

## 🎮 Controls

- **ESC**: Close OpenGL window
- **Close Window**: Stop rendering
- **Ctrl+C**: Stop entire simulation

## 📈 Performance Targets

- **FPS**: 55-60 (smooth)
- **CPU**: 5-10%
- **Memory**: ~100MB
- **GPU**: Any OpenGL 2.1+ compatible

## 🔄 Restart If Needed

If something goes wrong:
1. Close OpenGL window (ESC)
2. Press Ctrl+C in console
3. Run again: `python run_opengl_demo.py`

## 📞 Still Not Working?

1. **Verify OpenGL works**:
   ```bash
   python test_opengl_rendering.py
   ```
   If this doesn't show anything, your OpenGL setup has issues.

2. **Check graphics drivers**: Update to latest

3. **Try software rendering**: 
   Set environment variable:
   ```bash
   set LIBGL_ALWAYS_SOFTWARE=1
   python run_opengl_demo.py
   ```

4. **Use web dashboard instead**:
   ```bash
   python start_dashboard.py
   ```
   Open http://localhost:5000 for 2D visualization

---

**Most Common Issue**: Expecting instant results. Wait 5-10 seconds for vehicles to appear!

**Quick Test**: Run `python test_opengl_rendering.py` - if you see cubes, OpenGL works!
