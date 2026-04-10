# 🎨 Real NVIDIA Omniverse Integration Guide

## Overview

This guide explains how to upgrade from the current simulation to a **real NVIDIA Omniverse digital twin** with 3D visualization, physics simulation, and USD integration.

---

## 🎯 What You'll Get

### Current System (Simulation)
- ✅ JSON-based scene state
- ✅ 2D web visualization
- ✅ Color-coded station states

### Real Omniverse Integration
- 🎨 **3D photorealistic rendering**
- 🤖 **Animated robot models** (URDF/USD)
- 🏭 **Factory environment** with lighting
- 🚗 **Vehicle models** moving through stations
- ⚙️ **Physics simulation** (collisions, gravity)
- 🔄 **Real-time synchronization** with PLC data
- 📹 **Camera views** and recordings
- 🌐 **Multi-user collaboration**

---

## 📋 Prerequisites

### 1. Hardware Requirements
- **GPU**: NVIDIA RTX 2060 or higher (RTX 3080+ recommended)
- **RAM**: 32GB minimum (64GB recommended)
- **Storage**: 100GB+ SSD for Omniverse
- **OS**: Windows 10/11 or Linux

### 2. Software Requirements
- **NVIDIA Omniverse**: Free download from nvidia.com/omniverse
- **Omniverse Kit SDK**: For custom extensions
- **Python 3.7-3.10**: Compatible with Omniverse
- **USD Python**: Universal Scene Description library

### 3. NVIDIA Account
- Create free account at nvidia.com
- Download Omniverse Launcher

---

## 🚀 Implementation Steps

### Step 1: Install NVIDIA Omniverse

```bash
# Download Omniverse Launcher from:
# https://www.nvidia.com/en-us/omniverse/download/

# Install these Omniverse apps:
- Omniverse Nucleus (local server)
- Omniverse Create (3D authoring)
- Omniverse Code (development)
- Omniverse Kit SDK
```

### Step 2: Install Required Python Packages

```bash
pip install omni-client
pip install pxr  # Pixar USD library
pip install omni.kit.app
```

### Step 3: Set Up USD Scene Structure

Create the factory scene hierarchy:
```
/World
  /Environment
    /Lighting
    /Floor
    /Walls
  /AssemblyLine
    /Station_01_ChassisWelding
      /Robot
      /Workpiece
      /Sensors
    /Station_02_BodyAssembly
      /Robot
      /Workpiece
      /Sensors
    /Station_03_PaintApplication
      /Robot
      /Workpiece
      /Sensors
    /Station_04_EngineInstallation
      /Robot
      /Workpiece
      /Sensors
    /Station_05_FinalAssembly
      /Robot
      /Workpiece
      /Sensors
  /Conveyor
    /Belt
    /Motors
  /Vehicles
    /Vehicle_0001
    /Vehicle_0002
  /Cameras
    /OverviewCamera
    /StationCamera_01
```

---

## 💻 Code Implementation

### 1. Create Omniverse USD Exporter

Create: `omniverse_twin/usd_exporter.py`

```python
"""Real Omniverse USD Exporter"""
from pxr import Usd, UsdGeom, Gf, Sdf
import omni.client
from typing import Dict, List

class OmniverseUSDExporter:
    def __init__(self, nucleus_server: str = "omniverse://localhost"):
        self.nucleus_server = nucleus_server
        self.stage_url = f"{nucleus_server}/Projects/DigitalTwin/assembly_line.usd"
        self.stage = None
        
    def initialize_stage(self):
        """Create USD stage on Omniverse Nucleus"""
        # Create new stage
        omni.client.delete(self.stage_url)
        self.stage = Usd.Stage.CreateNew(self.stage_url)
        
        # Set up axis and units
        UsdGeom.SetStageUpAxis(self.stage, UsdGeom.Tokens.z)
        UsdGeom.SetStageMetersPerUnit(self.stage, 1.0)
        
        # Create root
        world = UsdGeom.Xform.Define(self.stage, "/World")
        
        return self.stage
    
    def create_factory_environment(self):
        """Create factory floor, walls, lighting"""
        # Floor
        floor_path = "/World/Environment/Floor"
        floor = UsdGeom.Mesh.Define(self.stage, floor_path)
        floor.CreatePointsAttr([
            (-50, -20, 0), (50, -20, 0), 
            (50, 20, 0), (-50, 20, 0)
        ])
        floor.CreateFaceVertexCountsAttr([4])
        floor.CreateFaceVertexIndicesAttr([0, 1, 2, 3])
        
        # Lighting
        light_path = "/World/Environment/DomeLight"
        dome_light = UsdLux.DomeLight.Define(self.stage, light_path)
        dome_light.CreateIntensityAttr(1000)
        
    def create_robot_station(self, station_id: int, name: str, position: tuple):
        """Create a robot station with 3D model"""
        station_path = f"/World/AssemblyLine/Station_{station_id:02d}_{name}"
        
        # Station base
        station_xform = UsdGeom.Xform.Define(self.stage, station_path)
        station_xform.AddTranslateOp().Set(Gf.Vec3d(*position))
        
        # Robot (simplified - use actual robot USD model)
        robot_path = f"{station_path}/Robot"
        robot = UsdGeom.Cube.Define(self.stage, robot_path)
        robot.CreateSizeAttr(2.0)
        robot.AddTranslateOp().Set(Gf.Vec3d(0, 0, 1.5))
        
        # Add color based on state
        robot.CreateDisplayColorAttr([(0.5, 0.5, 0.5)])  # Gray default
        
        return station_path
    
    def create_vehicle(self, vehicle_id: str, position: tuple):
        """Create vehicle model"""
        vehicle_path = f"/World/Vehicles/{vehicle_id}"
        
        # Vehicle body (simplified - use actual car USD model)
        vehicle = UsdGeom.Cube.Define(self.stage, vehicle_path)
        vehicle.CreateSizeAttr(4.0)
        vehicle.AddTranslateOp().Set(Gf.Vec3d(*position))
        vehicle.CreateDisplayColorAttr([(0.8, 0.2, 0.2)])  # Red
        
        return vehicle_path
    
    def update_robot_pose(self, station_id: int, pose: Dict):
        """Update robot position and rotation"""
        robot_path = f"/World/AssemblyLine/Station_{station_id:02d}/Robot"
        robot_prim = self.stage.GetPrimAtPath(robot_path)
        
        if robot_prim:
            xform = UsdGeom.Xform(robot_prim)
            
            # Update translation
            translate_op = xform.AddTranslateOp()
            translate_op.Set(Gf.Vec3d(pose['x'], pose['y'], pose['z']))
            
            # Update rotation
            rotate_op = xform.AddRotateXYZOp()
            rotate_op.Set(Gf.Vec3d(pose['rx'], pose['ry'], pose['rz']))
    
    def update_station_color(self, station_id: int, state: str):
        """Update station color based on state"""
        robot_path = f"/World/AssemblyLine/Station_{station_id:02d}/Robot"
        robot_prim = self.stage.GetPrimAtPath(robot_path)
        
        if robot_prim:
            robot = UsdGeom.Mesh(robot_prim)
            
            # Color mapping
            colors = {
                'IDLE': (0.5, 0.5, 0.5),      # Gray
                'RUNNING': (0.0, 1.0, 0.0),   # Green
                'COMPLETED': (0.0, 0.0, 1.0), # Blue
                'ERROR': (1.0, 0.0, 0.0)      # Red
            }
            
            color = colors.get(state, (0.5, 0.5, 0.5))
            robot.CreateDisplayColorAttr([color])
    
    def update_vehicle_position(self, vehicle_id: str, position: tuple):
        """Update vehicle position along conveyor"""
        vehicle_path = f"/World/Vehicles/{vehicle_id}"
        vehicle_prim = self.stage.GetPrimAtPath(vehicle_path)
        
        if vehicle_prim:
            xform = UsdGeom.Xform(vehicle_prim)
            translate_op = xform.AddTranslateOp()
            translate_op.Set(Gf.Vec3d(*position))
    
    def save_stage(self):
        """Save USD stage to Nucleus"""
        self.stage.Save()
        print(f"Stage saved to: {self.stage_url}")
```

### 2. Update Digital Twin Integration

Modify: `omniverse_twin/digital_twin.py`

```python
"""Enhanced Omniverse Digital Twin with Real USD Integration"""
from .usd_exporter import OmniverseUSDExporter

class OmniverseTwin:
    def __init__(self, use_real_omniverse: bool = False):
        self.use_real_omniverse = use_real_omniverse
        
        if use_real_omniverse:
            self.usd_exporter = OmniverseUSDExporter()
            self.usd_exporter.initialize_stage()
            self.usd_exporter.create_factory_environment()
        
        # ... existing code ...
    
    def initialize_scene(self, plc_controller):
        """Initialize scene with real Omniverse or simulation"""
        positions = [
            (0, 0, 0), (10, 0, 0), (20, 0, 0), 
            (30, 0, 0), (40, 0, 0)
        ]
        
        for idx, station in enumerate(plc_controller.stations):
            if self.use_real_omniverse:
                # Create real USD station
                self.usd_exporter.create_robot_station(
                    station.station_id,
                    station.name,
                    positions[idx]
                )
            
            # ... existing simulation code ...
    
    def update_station(self, station_id: int, state: str, outputs: Dict):
        """Update station in real Omniverse or simulation"""
        if self.use_real_omniverse:
            # Update USD scene
            self.usd_exporter.update_station_color(station_id, state)
            
            if outputs.get('robot_active'):
                # Animate robot
                pose = self.stations[station_id].robot_pose
                self.usd_exporter.update_robot_pose(station_id, {
                    'x': pose.x, 'y': pose.y, 'z': pose.z,
                    'rx': pose.rx, 'ry': pose.ry, 'rz': pose.rz
                })
            
            # Save changes
            self.usd_exporter.save_stage()
        
        # ... existing simulation code ...
```

### 3. Create Omniverse Extension

Create: `omniverse_extension/extension.py`

```python
"""Omniverse Kit Extension for Digital Twin"""
import omni.ext
import omni.ui as ui
from omni.kit.viewport.utility import get_active_viewport
import asyncio

class DigitalTwinExtension(omni.ext.IExt):
    def on_startup(self, ext_id):
        """Extension startup"""
        print("[Digital Twin] Extension starting...")
        
        # Create UI window
        self._window = ui.Window("Digital Twin Control", width=300, height=400)
        
        with self._window.frame:
            with ui.VStack():
                ui.Label("Assembly Line Control")
                
                ui.Button("Start Simulation", clicked_fn=self.start_simulation)
                ui.Button("Stop Simulation", clicked_fn=self.stop_simulation)
                ui.Button("Emergency Stop", clicked_fn=self.emergency_stop)
                
                ui.Separator()
                
                ui.Label("Simulation Speed")
                self.speed_slider = ui.FloatSlider(min=0.1, max=5.0)
                
                ui.Separator()
                
                # Metrics display
                self.metrics_label = ui.Label("Metrics: Loading...")
        
        # Start update loop
        self._update_task = asyncio.ensure_future(self.update_loop())
    
    def on_shutdown(self):
        """Extension shutdown"""
        print("[Digital Twin] Extension shutting down...")
        if self._update_task:
            self._update_task.cancel()
        if self._window:
            self._window.destroy()
    
    async def update_loop(self):
        """Update metrics from orchestrator"""
        while True:
            # Fetch metrics from Flask API
            # Update UI labels
            await asyncio.sleep(0.5)
    
    def start_simulation(self):
        """Start simulation via API"""
        import requests
        requests.post("http://localhost:5000/api/start")
    
    def stop_simulation(self):
        """Stop simulation via API"""
        import requests
        requests.post("http://localhost:5000/api/stop")
    
    def emergency_stop(self):
        """Trigger emergency stop"""
        import requests
        requests.post("http://localhost:5000/api/emergency-stop")
```

### 4. Create Extension Configuration

Create: `omniverse_extension/extension.toml`

```toml
[package]
title = "Digital Twin Assembly Line"
description = "Real-time digital twin for automotive assembly"
version = "1.0.0"
authors = ["Your Name"]
repository = ""
keywords = ["digital twin", "plc", "manufacturing"]

[dependencies]
"omni.kit.uiapp" = {}
"omni.kit.viewport.utility" = {}
"omni.usd" = {}

[[python.module]]
name = "extension"
```

---

## 🎨 Asset Requirements

### 1. 3D Robot Models
- **Format**: USD, URDF, or FBX
- **Source**: 
  - NVIDIA Omniverse Asset Library
  - RobotStudio models
  - Custom CAD models (convert to USD)
- **Example**: ABB IRB 6700, KUKA KR QUANTEC

### 2. Vehicle Models
- **Format**: USD
- **Source**:
  - Automotive OEM CAD data
  - 3D model marketplaces (TurboSquid, Sketchfab)
  - Simplified box models for testing

### 3. Factory Environment
- **Floor textures**: Concrete, epoxy
- **Lighting**: HDR environment maps
- **Equipment**: Conveyors, workbenches, safety barriers

### 4. Materials & Textures
- **PBR materials**: Metallic, painted surfaces
- **Omniverse MDL**: Material Definition Language

---

## 🔄 Real-Time Synchronization

### WebSocket Bridge for Omniverse

Create: `omniverse_twin/websocket_bridge.py`

```python
"""WebSocket bridge between Flask and Omniverse"""
import asyncio
import websockets
import json

class OmniverseWebSocketBridge:
    def __init__(self, flask_url: str, omniverse_twin):
        self.flask_url = flask_url
        self.omniverse_twin = omniverse_twin
        
    async def listen_to_flask(self):
        """Listen to Flask WebSocket updates"""
        uri = self.flask_url.replace('http', 'ws') + '/socket.io/'
        
        async with websockets.connect(uri) as websocket:
            while True:
                message = await websocket.recv()
                data = json.loads(message)
                
                # Update Omniverse scene
                if data['type'] == 'visualization_update':
                    self.update_omniverse_scene(data['payload'])
    
    def update_omniverse_scene(self, scene_data):
        """Update Omniverse USD scene from Flask data"""
        for station in scene_data['stations']:
            self.omniverse_twin.update_station(
                station['id'],
                station['state'],
                station['outputs']
            )
        
        for vehicle in scene_data['vehicles']:
            self.omniverse_twin.update_vehicle_position(
                vehicle['id'],
                tuple(vehicle['position'])
            )
```

---

## 📊 Performance Optimization

### 1. Level of Detail (LOD)
```python
# Use simplified models when far from camera
def set_lod_based_on_distance(prim, camera_distance):
    if camera_distance > 50:
        prim.GetAttribute('visibility').Set('invisible')
    elif camera_distance > 20:
        # Use low-poly model
        pass
    else:
        # Use high-poly model
        pass
```

### 2. Instancing
```python
# Use USD instancing for repeated objects
def create_instanced_robots(stage, count):
    prototype = stage.DefinePrim("/Prototypes/Robot")
    
    for i in range(count):
        instance = stage.DefinePrim(f"/Robots/Robot_{i}")
        instance.GetReferences().AddReference("", "/Prototypes/Robot")
```

### 3. Async Updates
```python
# Update USD asynchronously to avoid blocking
async def async_update_scene(updates):
    for update in updates:
        await asyncio.sleep(0)  # Yield control
        apply_update(update)
```

---

## 🎥 Camera & Rendering

### Add Multiple Camera Views

```python
def create_cameras(stage):
    """Create overview and station cameras"""
    # Overview camera
    overview_cam = UsdGeom.Camera.Define(stage, "/World/Cameras/Overview")
    overview_cam.CreateFocalLengthAttr(50)
    overview_cam.AddTranslateOp().Set(Gf.Vec3d(20, -30, 20))
    overview_cam.AddRotateXYZOp().Set(Gf.Vec3d(-30, 0, 45))
    
    # Station cameras
    for i in range(1, 6):
        station_cam = UsdGeom.Camera.Define(
            stage, f"/World/Cameras/Station_{i}"
        )
        station_cam.CreateFocalLengthAttr(35)
        station_cam.AddTranslateOp().Set(Gf.Vec3d(i*10, -5, 3))
```

---

## 🚀 Deployment Options

### Option 1: Local Omniverse
- Run on local workstation
- Best for development and testing
- Requires RTX GPU

### Option 2: Omniverse Farm
- Render on remote GPU cluster
- Stream to web browser
- Scalable for multiple users

### Option 3: Omniverse Cloud
- NVIDIA hosted solution
- No local GPU required
- Subscription-based

---

## 📦 Installation Script

Create: `install_omniverse.sh`

```bash
#!/bin/bash

echo "Installing Omniverse Integration..."

# Install Python packages
pip install omni-client
pip install pxr
pip install usd-core

# Download Omniverse Launcher
echo "Please download Omniverse Launcher from:"
echo "https://www.nvidia.com/en-us/omniverse/download/"

# Set environment variables
export OMNI_SERVER="omniverse://localhost"
export OMNI_USER="admin"

echo "Installation complete!"
echo "Next steps:"
echo "1. Install Omniverse Launcher"
echo "2. Install Omniverse Nucleus"
echo "3. Run: python omniverse_twin/usd_exporter.py"
```

---

## 🎯 Integration Checklist

- [ ] Install NVIDIA Omniverse Launcher
- [ ] Install Omniverse Nucleus (local server)
- [ ] Install Omniverse Create or Code
- [ ] Install Python USD library (`pip install pxr`)
- [ ] Install omni-client (`pip install omni-client`)
- [ ] Create USD scene structure
- [ ] Import 3D robot models
- [ ] Import vehicle models
- [ ] Set up factory environment
- [ ] Implement USD exporter
- [ ] Create WebSocket bridge
- [ ] Test real-time synchronization
- [ ] Optimize performance
- [ ] Add camera views
- [ ] Create Omniverse extension (optional)

---

## 💰 Cost Considerations

### Free Options
- ✅ Omniverse Launcher (free)
- ✅ Omniverse Nucleus (free, local)
- ✅ Omniverse Create (free)
- ✅ Omniverse Code (free)

### Paid Options
- 💰 Omniverse Enterprise ($9,000/year)
- 💰 Omniverse Cloud (pricing varies)
- 💰 Premium 3D assets
- 💰 Custom robot models

### Hardware Costs
- 💰 RTX GPU ($500-$2,000)
- 💰 Workstation ($2,000-$10,000)

---

## 📚 Learning Resources

### Official Documentation
- [Omniverse Documentation](https://docs.omniverse.nvidia.com/)
- [USD Documentation](https://graphics.pixar.com/usd/docs/index.html)
- [Omniverse Kit SDK](https://docs.omniverse.nvidia.com/py/kit/index.html)

### Tutorials
- NVIDIA Omniverse YouTube Channel
- USD Tutorials by Pixar
- Omniverse Extensions Tutorial

### Community
- NVIDIA Omniverse Forums
- USD Interest Group
- Discord: NVIDIA Omniverse

---

## 🎓 Next Steps

### Phase 1: Basic Integration (1-2 weeks)
1. Install Omniverse
2. Create simple USD scene
3. Export from Python
4. View in Omniverse Create

### Phase 2: Real-Time Sync (2-3 weeks)
1. Implement USD exporter
2. Create WebSocket bridge
3. Update scene in real-time
4. Test with PLC data

### Phase 3: Advanced Features (3-4 weeks)
1. Add 3D robot models
2. Implement physics
3. Add animations
4. Create Omniverse extension
5. Optimize performance

### Phase 4: Production (2-3 weeks)
1. Deploy to Omniverse Farm
2. Set up multi-user access
3. Create documentation
4. Train users

---

## ⚠️ Important Notes

1. **GPU Required**: Real Omniverse needs NVIDIA RTX GPU
2. **Learning Curve**: USD and Omniverse have steep learning curve
3. **Performance**: Real-time 3D is resource-intensive
4. **Assets**: Quality 3D models are expensive or time-consuming
5. **Licensing**: Check Omniverse licensing for commercial use

---

## 🎉 Benefits of Real Omniverse

✨ **Photorealistic visualization**
✨ **Physics-accurate simulation**
✨ **Multi-user collaboration**
✨ **Industry-standard USD format**
✨ **Scalable to cloud**
✨ **Integration with CAD tools**
✨ **VR/AR ready**
✨ **Professional presentation quality**

---

**Ready to implement? Start with Phase 1 and gradually add features!**
