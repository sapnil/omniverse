"""Omniverse Digital Twin Integration"""
import json
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict

@dataclass
class RobotPose:
    x: float
    y: float
    z: float
    rx: float
    ry: float
    rz: float

@dataclass
class StationVisualization:
    station_id: int
    name: str
    position: tuple
    robot_pose: RobotPose
    active: bool
    color: str

class OmniverseTwin:
    """Simplified Omniverse Digital Twin Interface"""
    
    def __init__(self, use_opengl: bool = False):
        self.stations: Dict[int, StationVisualization] = {}
        self.conveyor_speed = 0.0
        self.vehicles_on_line: List[Dict] = []
        self.scene_state = {}
        self.opengl_viewer: Optional['OpenGLViewer'] = None
        
        if use_opengl:
            try:
                from .opengl_viewer import OpenGLViewer
                self.opengl_viewer = OpenGLViewer()
                print("[INFO] Starting OpenGL 3D viewer in background thread...")
                self.opengl_viewer.start_viewer()
                print("[INFO] OpenGL viewer started successfully")
            except ImportError as e:
                print(f"[WARN] OpenGL viewer not available: {e}")
                print("[WARN] Install with: pip install glfw PyOpenGL PyOpenGL-accelerate")
            except Exception as e:
                print(f"[ERROR] Failed to start OpenGL viewer: {e}")
                self.opengl_viewer = None
        
    def initialize_scene(self, plc_controller):
        """Initialize the digital twin scene with assembly stations"""
        positions = [
            (0, 0, 0),      # Chassis Welding
            (10, 0, 0),     # Body Assembly
            (20, 0, 0),     # Paint Application
            (30, 0, 0),     # Engine Installation
            (40, 0, 0)      # Final Assembly
        ]
        
        for idx, station in enumerate(plc_controller.stations):
            pos = positions[idx]
            # Robot pose uses absolute world coordinates
            robot_pose = RobotPose(pos[0], pos[1], 1.5, 0, 0, 0)
            
            self.stations[station.station_id] = StationVisualization(
                station_id=station.station_id,
                name=station.name,
                position=positions[idx],
                robot_pose=robot_pose,
                active=False,
                color="#808080"
            )
    
    def update_station(self, station_id: int, state: str, outputs: Dict):
        """Update station visualization based on PLC state"""
        if station_id not in self.stations:
            return
        
        station_viz = self.stations[station_id]
        station_viz.active = outputs.get('robot_active', False)
        
        # Update robot pose based on activity
        if station_viz.active:
            station_viz.robot_pose.rz += 5  # Simulate rotation
            station_viz.color = "#00FF00"  # Green when active
        else:
            station_viz.color = "#808080"  # Gray when idle
        
        # Update color based on state
        if state == "ERROR":
            station_viz.color = "#FF0000"  # Red for error
        elif state == "COMPLETED":
            station_viz.color = "#0000FF"  # Blue for completed
    
    def update_conveyor(self, speed: float):
        """Update conveyor belt speed"""
        self.conveyor_speed = speed
    
    def add_vehicle_to_line(self, vehicle_id: str, station_id: int):
        """Add a vehicle to the assembly line visualization"""
        # Remove vehicle if it already exists (moving to new station)
        self.vehicles_on_line = [v for v in self.vehicles_on_line if v['id'] != vehicle_id]
        
        station = self.stations.get(station_id)
        if station:
            vehicle = {
                'id': vehicle_id,
                'station_id': station_id,
                'position': list(station.position),
                'progress': 0.0
            }
            self.vehicles_on_line.append(vehicle)
    
    def update_vehicle_position(self, vehicle_id: str, progress: float):
        """Update vehicle position along the line"""
        for vehicle in self.vehicles_on_line:
            if vehicle['id'] == vehicle_id:
                vehicle['progress'] = progress
                break
    
    def get_scene_state(self) -> Dict:
        """Get current scene state for visualization"""
        scene = {
            'stations': [
                {
                    'id': s.station_id,
                    'name': s.name,
                    'position': s.position,
                    'robot_pose': asdict(s.robot_pose),
                    'active': s.active,
                    'color': s.color
                }
                for s in self.stations.values()
            ],
            'conveyor_speed': self.conveyor_speed,
            'vehicles': self.vehicles_on_line
        }
        
        # Update OpenGL viewer if active
        if self.opengl_viewer:
            self.opengl_viewer.update_scene(scene)
        
        return scene
    
    def export_usd(self, filepath: str):
        """Export scene to USD format (simplified)"""
        scene_data = self.get_scene_state()
        with open(filepath, 'w') as f:
            json.dump(scene_data, f, indent=2)
        return filepath
