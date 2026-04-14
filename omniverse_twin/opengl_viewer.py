"""OpenGL 3D Digital Twin Viewer"""
import glfw
from OpenGL.GL import *
from OpenGL.GLU import *
import threading
import time
from typing import Dict
import math

try:
    from OpenGL.GLUT import *
    GLUT_AVAILABLE = True
except ImportError:
    GLUT_AVAILABLE = False

class OpenGLViewer:
    def __init__(self, width=1280, height=720):
        self.width = width
        self.height = height
        self.running = False
        self.scene_state = {}
        self.camera_pos = [25, -30, 20]
        self.camera_rot = [30, 0, 45]
        self.window = None
        self.glut_initialized = False
        
    def init_display(self):
        """Initialize OpenGL display"""
        if not glfw.init():
            raise Exception("GLFW initialization failed")
        
        self.window = glfw.create_window(self.width, self.height, "Assembly Line Digital Twin", None, None)
        if not self.window:
            glfw.terminate()
            raise Exception("Window creation failed")
        
        glfw.make_context_current(self.window)
        
        # Initialize GLUT for text rendering if available
        if GLUT_AVAILABLE and not self.glut_initialized:
            try:
                glutInit()
                self.glut_initialized = True
            except:
                pass
        
        # OpenGL settings
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)
        glEnable(GL_COLOR_MATERIAL)
        glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)
        
        # Lighting setup
        glLight(GL_LIGHT0, GL_POSITION, (20, 20, 50, 1))
        glLight(GL_LIGHT0, GL_AMBIENT, (0.5, 0.5, 0.5, 1))
        glLight(GL_LIGHT0, GL_DIFFUSE, (1.0, 1.0, 1.0, 1))
        
        # Background color
        glClearColor(0.1, 0.1, 0.15, 1.0)
        
        # Setup projection
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(45, (self.width / self.height), 0.1, 500.0)
        glMatrixMode(GL_MODELVIEW)
        
    def draw_floor(self):
        """Draw factory floor"""
        glDisable(GL_LIGHTING)
        glColor3f(0.2, 0.2, 0.25)
        glBegin(GL_QUADS)
        glVertex3f(-10, -10, 0)
        glVertex3f(50, -10, 0)
        glVertex3f(50, 10, 0)
        glVertex3f(-10, 10, 0)
        glEnd()
        
        # Draw grid lines
        glColor3f(0.3, 0.3, 0.35)
        glBegin(GL_LINES)
        for i in range(-10, 51, 5):
            glVertex3f(i, -10, 0.01)
            glVertex3f(i, 10, 0.01)
        for i in range(-10, 11, 5):
            glVertex3f(-10, i, 0.01)
            glVertex3f(50, i, 0.01)
        glEnd()
        glEnable(GL_LIGHTING)
        
    def draw_cube(self, size=1.0):
        """Draw a cube with normals for proper lighting"""
        s = size / 2
        
        # Define vertices
        vertices = [
            [-s, -s, -s], [s, -s, -s], [s, s, -s], [-s, s, -s],  # Back
            [-s, -s, s], [s, -s, s], [s, s, s], [-s, s, s]       # Front
        ]
        
        # Define faces with normals
        faces = [
            ([0, 1, 2, 3], [0, 0, -1]),  # Back
            ([4, 5, 6, 7], [0, 0, 1]),   # Front
            ([0, 1, 5, 4], [0, -1, 0]),  # Bottom
            ([2, 3, 7, 6], [0, 1, 0]),   # Top
            ([0, 3, 7, 4], [-1, 0, 0]),  # Left
            ([1, 2, 6, 5], [1, 0, 0])    # Right
        ]
        
        glBegin(GL_QUADS)
        for face, normal in faces:
            glNormal3fv(normal)
            for vertex_idx in face:
                glVertex3fv(vertices[vertex_idx])
        glEnd()
    
    def draw_text_3d(self, x, y, z, text):
        """Draw 3D text at position"""
        if not GLUT_AVAILABLE or not self.glut_initialized:
            return
        
        glDisable(GL_LIGHTING)
        glColor3f(1.0, 1.0, 1.0)
        glRasterPos3f(x, y, z)
        
        try:
            for char in text:
                glutBitmapCharacter(GLUT_BITMAP_HELVETICA_12, ord(char))
        except:
            pass
        
        glEnable(GL_LIGHTING)
    
    def draw_station_label(self, x, y, z, name, station_id):
        """Draw station name label"""
        # Format station name
        display_name = name.replace('_', ' ')
        label = f"Station {station_id}: {display_name}"
        
        # Draw label above station
        self.draw_text_3d(x - 2, y, z + 3, label)
        
    def draw_robot(self, pose: Dict, color: tuple):
        """Draw robot at station"""
        glPushMatrix()
        glTranslatef(pose['x'], pose['y'], pose['z'])
        glRotatef(pose['rz'], 0, 0, 1)
        glColor3f(*color)
        self.draw_cube(2.0)
        glPopMatrix()
        
    def draw_vehicle(self, position: list, vehicle_id: str = ""):
        """Draw vehicle with animation"""
        glPushMatrix()
        glTranslatef(position[0], position[1], position[2] + 0.5)
        
        # Draw vehicle body (red)
        glColor3f(0.8, 0.2, 0.2)
        glScalef(2.0, 1.0, 0.5)
        self.draw_cube(2.0)
        glPopMatrix()
        
        # Draw vehicle ID label
        if vehicle_id:
            self.draw_text_3d(position[0] - 1, position[1], position[2] + 2, vehicle_id)
        
    def draw_scene(self):
        """Draw complete scene"""
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        
        # Set camera position
        gluLookAt(
            self.camera_pos[0], self.camera_pos[1], self.camera_pos[2],  # Eye position
            20, 0, 0,  # Look at center of assembly line
            0, 0, 1    # Up vector
        )
        
        self.draw_floor()
        
        # Draw stations
        stations = self.scene_state.get('stations', [])
        if stations:
            for idx, station in enumerate(stations):
                color_map = {
                    '#808080': (0.5, 0.5, 0.5),
                    '#00FF00': (0.0, 1.0, 0.0),
                    '#0000FF': (0.0, 0.0, 1.0),
                    '#FF0000': (1.0, 0.0, 0.0)
                }
                color = color_map.get(station['color'], (0.5, 0.5, 0.5))
                pose = station['robot_pose']
                
                # Debug: Print first frame station positions
                if not hasattr(self, '_stations_printed'):
                    print(f"[OpenGL] Station {idx+1}: pos=({pose['x']}, {pose['y']}, {pose['z']}) color={station['color']}")
                
                self.draw_robot(pose, color)
                
                # Draw station label
                self.draw_station_label(
                    pose['x'], pose['y'], pose['z'],
                    station.get('name', f'Station_{idx+1}'),
                    station.get('id', idx+1)
                )
            
            if not hasattr(self, '_stations_printed'):
                self._stations_printed = True
        
        # Draw vehicles with animation
        vehicles = self.scene_state.get('vehicles', [])
        if vehicles:
            for vehicle in vehicles:
                # Interpolate vehicle position based on progress
                station_id = vehicle.get('station_id', 1)
                progress = vehicle.get('progress', 0.0) / 100.0
                
                # Find current and next station positions
                current_station = None
                next_station = None
                
                for station in stations:
                    if station['id'] == station_id:
                        current_station = station
                    if station['id'] == station_id + 1:
                        next_station = station
                
                if current_station:
                    current_pos = current_station['position']
                    
                    # If vehicle is moving to next station, interpolate
                    if next_station and progress > 0.8:
                        next_pos = next_station['position']
                        # Smooth transition in last 20% of cycle
                        transition = (progress - 0.8) / 0.2
                        animated_pos = [
                            current_pos[0] + (next_pos[0] - current_pos[0]) * transition,
                            current_pos[1] + (next_pos[1] - current_pos[1]) * transition,
                            current_pos[2] + (next_pos[2] - current_pos[2]) * transition
                        ]
                    else:
                        # Stay at current station
                        animated_pos = list(current_pos)
                    
                    self.draw_vehicle(animated_pos, vehicle.get('id', ''))
        
    def update_scene(self, scene_state: Dict):
        """Update scene state from digital twin"""
        self.scene_state = scene_state
        # Debug: Print when scene updates (only first time and when stations change)
        if not hasattr(self, '_debug_printed'):
            print(f"[OpenGL] Scene updated: {len(scene_state.get('stations', []))} stations, {len(scene_state.get('vehicles', []))} vehicles")
            self._debug_printed = True
        
    def run(self):
        """Main render loop"""
        try:
            self.running = True
            self.init_display()
            print("[OpenGL] Window created successfully")
            print("[OpenGL] Rendering at 60 FPS...")
            print("[OpenGL] Press ESC or close window to exit")
            
            last_time = time.time()
            frame_count = 0
            
            while self.running and not glfw.window_should_close(self.window):
                current_time = time.time()
                delta_time = current_time - last_time
                
                # Handle ESC key
                if glfw.get_key(self.window, glfw.KEY_ESCAPE) == glfw.PRESS:
                    self.running = False
                
                self.draw_scene()
                
                glfw.swap_buffers(self.window)
                glfw.poll_events()
                
                # Print FPS every 5 seconds
                frame_count += 1
                if frame_count % 300 == 0:
                    fps = 300 / (current_time - last_time) if frame_count > 0 else 0
                    stations = len(self.scene_state.get('stations', []))
                    vehicles = len(self.scene_state.get('vehicles', []))
                    print(f"[OpenGL] FPS: {fps:.1f} | Stations: {stations} | Vehicles: {vehicles}")
                    last_time = current_time
                
                # Cap at 60 FPS
                frame_time = time.time() - current_time
                if frame_time < 1.0/60.0:
                    time.sleep(1.0/60.0 - frame_time)
            
            print("[OpenGL] Viewer closed")
            glfw.terminate()
        except Exception as e:
            print(f"[OpenGL ERROR] {e}")
            import traceback
            traceback.print_exc()
        
    def start_viewer(self):
        """Start viewer in separate thread"""
        thread = threading.Thread(target=self.run, daemon=True)
        thread.start()
        return thread
