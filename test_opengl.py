"""Test OpenGL Installation"""
import sys
import os

# Fix Windows console encoding
if sys.platform == 'win32':
    os.system('chcp 65001 > nul')

print("Testing OpenGL Installation...")
print("=" * 50)

# Test GLFW
try:
    import glfw
    print("[OK] GLFW installed:", glfw.get_version_string())
except ImportError as e:
    print("[FAIL] GLFW not installed:", e)
    sys.exit(1)

# Test PyOpenGL
try:
    from OpenGL.GL import *
    from OpenGL.GLU import *
    print("[OK] PyOpenGL installed")
except ImportError as e:
    print("[FAIL] PyOpenGL not installed:", e)
    sys.exit(1)

# Test PyOpenGL-accelerate
try:
    from OpenGL_accelerate import *
    print("[OK] PyOpenGL-accelerate installed")
except ImportError:
    print("[WARN] PyOpenGL-accelerate not installed (optional)")

# Test window creation
try:
    if not glfw.init():
        raise Exception("GLFW init failed")
    
    window = glfw.create_window(640, 480, "Test Window", None, None)
    if not window:
        glfw.terminate()
        raise Exception("Window creation failed")
    
    glfw.make_context_current(window)
    
    # Get OpenGL version
    version = glGetString(GL_VERSION).decode('utf-8')
    renderer = glGetString(GL_RENDERER).decode('utf-8')
    
    print(f"[OK] OpenGL Version: {version}")
    print(f"[OK] Renderer: {renderer}")
    
    glfw.destroy_window(window)
    glfw.terminate()
    
    print("\n" + "=" * 50)
    print("[SUCCESS] All OpenGL components working!")
    print("You can now run: python run_opengl_demo.py")
    
except Exception as e:
    print(f"[FAIL] OpenGL test failed: {e}")
    sys.exit(1)
