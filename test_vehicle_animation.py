"""Test Vehicle Animation Between Stations"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from omniverse_twin.opengl_viewer import OpenGLViewer
import time
import threading

print("=" * 60)
print("Vehicle Animation Test")
print("=" * 60)
print()

# Create viewer
viewer = OpenGLViewer(width=1280, height=720)

# Create mock scene data with all 5 stations
mock_scene = {
    'stations': [
        {
            'id': 1,
            'name': 'Chassis_Welding',
            'position': (0, 0, 0),
            'robot_pose': {'x': 0, 'y': 0, 'z': 1.5, 'rx': 0, 'ry': 0, 'rz': 0},
            'active': True,
            'color': '#00FF00'
        },
        {
            'id': 2,
            'name': 'Body_Assembly',
            'position': (10, 0, 0),
            'robot_pose': {'x': 10, 'y': 0, 'z': 1.5, 'rx': 0, 'ry': 0, 'rz': 0},
            'active': False,
            'color': '#808080'
        },
        {
            'id': 3,
            'name': 'Paint_Application',
            'position': (20, 0, 0),
            'robot_pose': {'x': 20, 'y': 0, 'z': 1.5, 'rx': 0, 'ry': 0, 'rz': 0},
            'active': False,
            'color': '#808080'
        },
        {
            'id': 4,
            'name': 'Engine_Installation',
            'position': (30, 0, 0),
            'robot_pose': {'x': 30, 'y': 0, 'z': 1.5, 'rx': 0, 'ry': 0, 'rz': 0},
            'active': False,
            'color': '#808080'
        },
        {
            'id': 5,
            'name': 'Final_Assembly',
            'position': (40, 0, 0),
            'robot_pose': {'x': 40, 'y': 0, 'z': 1.5, 'rx': 0, 'ry': 0, 'rz': 0},
            'active': False,
            'color': '#808080'
        }
    ],
    'vehicles': [
        {'id': 'VEH_0001', 'station_id': 1, 'position': [0, 0, 0], 'progress': 0.0}
    ],
    'conveyor_speed': 1.0
}

print("Mock scene created:")
print(f"  - {len(mock_scene['stations'])} stations")
print(f"  - {len(mock_scene['vehicles'])} vehicles")
print()

# Update viewer with mock data
viewer.update_scene(mock_scene)

print("Starting OpenGL viewer with animation...")
print("You should see:")
print("  - 5 stations with labels")
print("  - Vehicle moving through stations")
print("  - Stations turning green when active")
print("  - Smooth vehicle transitions")
print()
print("Press ESC or close window to exit")
print("=" * 60)
print()

# Animation thread
def animate_scene():
    """Animate the scene to show vehicle movement"""
    vehicle = mock_scene['vehicles'][0]
    current_station = 1
    progress = 0.0
    
    while viewer.running:
        time.sleep(0.05)  # 20 FPS animation
        
        # Update progress
        progress += 2.0  # 2% per frame
        
        if progress >= 100.0:
            # Move to next station
            progress = 0.0
            current_station += 1
            
            if current_station > 5:
                current_station = 1  # Loop back
            
            vehicle['station_id'] = current_station
            vehicle['position'] = list(mock_scene['stations'][current_station - 1]['position'])
            
            print(f"[Animation] Vehicle moved to Station {current_station}")
        
        vehicle['progress'] = progress
        
        # Update station colors
        for station in mock_scene['stations']:
            if station['id'] == current_station:
                station['active'] = True
                station['color'] = '#00FF00'
                # Rotate active robot
                station['robot_pose']['rz'] = (station['robot_pose']['rz'] + 3) % 360
            else:
                station['active'] = False
                station['color'] = '#808080'
        
        # Update viewer
        viewer.update_scene(mock_scene)

# Start animation thread
anim_thread = threading.Thread(target=animate_scene, daemon=True)
anim_thread.start()

# Run viewer (blocking)
try:
    viewer.run()
except KeyboardInterrupt:
    print("\nInterrupted by user")
except Exception as e:
    print(f"\nError: {e}")
    import traceback
    traceback.print_exc()

print("\nAnimation test complete!")
