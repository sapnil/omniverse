"""Test OpenGL Rendering with Mock Data"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from omniverse_twin.opengl_viewer import OpenGLViewer
import time
import threading

print("=" * 60)
print("OpenGL Rendering Test")
print("=" * 60)
print()

# Create viewer
viewer = OpenGLViewer(width=1280, height=720)

# Create mock scene data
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
            'robot_pose': {'x': 10, 'y': 0, 'z': 1.5, 'rx': 0, 'ry': 0, 'rz': 45},
            'active': True,
            'color': '#00FF00'
        },
        {
            'id': 3,
            'name': 'Paint_Application',
            'position': (20, 0, 0),
            'robot_pose': {'x': 20, 'y': 0, 'z': 1.5, 'rx': 0, 'ry': 0, 'rz': 90},
            'active': False,
            'color': '#808080'
        },
        {
            'id': 4,
            'name': 'Engine_Installation',
            'position': (30, 0, 0),
            'robot_pose': {'x': 30, 'y': 0, 'z': 1.5, 'rx': 0, 'ry': 0, 'rz': 135},
            'active': False,
            'color': '#808080'
        },
        {
            'id': 5,
            'name': 'Final_Assembly',
            'position': (40, 0, 0),
            'robot_pose': {'x': 40, 'y': 0, 'z': 1.5, 'rx': 0, 'ry': 0, 'rz': 180},
            'active': False,
            'color': '#808080'
        }
    ],
    'vehicles': [
        {'id': 'VEH_0001', 'station_id': 1, 'position': [0, 0, 0], 'progress': 50.0},
        {'id': 'VEH_0002', 'station_id': 2, 'position': [10, 0, 0], 'progress': 75.0}
    ],
    'conveyor_speed': 1.0
}

print("Mock scene created:")
print(f"  - {len(mock_scene['stations'])} stations")
print(f"  - {len(mock_scene['vehicles'])} vehicles")
print()

# Update viewer with mock data
viewer.update_scene(mock_scene)

print("Starting OpenGL viewer...")
print("You should see:")
print("  - Dark blue/gray background")
print("  - Grid floor")
print("  - 5 robot stations (cubes)")
print("  - 2 green stations (active)")
print("  - 3 gray stations (idle)")
print("  - 2 red vehicles (cars)")
print()
print("Press ESC or close window to exit")
print("=" * 60)
print()

# Animation thread
def animate_scene():
    """Animate the scene to show it's working"""
    rotation = 0
    while viewer.running:
        time.sleep(0.1)
        
        # Rotate active robots
        for station in mock_scene['stations']:
            if station['active']:
                station['robot_pose']['rz'] = (station['robot_pose']['rz'] + 2) % 360
        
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

print("\nTest complete!")
