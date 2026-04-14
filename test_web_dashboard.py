"""Quick test for web dashboard"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

print("Testing Web Dashboard Components...")
print("=" * 50)

# Test imports
try:
    from flask import Flask
    print("[OK] Flask installed")
except ImportError as e:
    print(f"[FAIL] Flask not installed: {e}")
    sys.exit(1)

try:
    from flask_socketio import SocketIO
    print("[OK] Flask-SocketIO installed")
except ImportError as e:
    print(f"[FAIL] Flask-SocketIO not installed: {e}")
    sys.exit(1)

try:
    from shared.orchestrator import DigitalTwinOrchestrator
    print("[OK] Orchestrator module found")
except ImportError as e:
    print(f"[FAIL] Orchestrator import failed: {e}")
    sys.exit(1)

# Test orchestrator initialization
try:
    orchestrator = DigitalTwinOrchestrator(use_opengl=False)
    orchestrator.initialize()
    print("[OK] Orchestrator initialized")
except Exception as e:
    print(f"[FAIL] Orchestrator initialization failed: {e}")
    sys.exit(1)

# Test metrics
try:
    metrics = orchestrator.get_metrics()
    print(f"[OK] Metrics retrieved: {len(metrics)} keys")
except Exception as e:
    print(f"[FAIL] Metrics failed: {e}")
    sys.exit(1)

# Test visualization
try:
    viz = orchestrator.get_visualization_state()
    print(f"[OK] Visualization state: {len(viz.get('stations', []))} stations")
except Exception as e:
    print(f"[FAIL] Visualization failed: {e}")
    sys.exit(1)

# Check static files
import os
static_path = os.path.join('web_dashboard', 'static', 'index.html')
if os.path.exists(static_path):
    print(f"[OK] Static files found: {static_path}")
else:
    print(f"[WARN] Static file not found: {static_path}")

print("\n" + "=" * 50)
print("[SUCCESS] All components working!")
print("\nYou can now run:")
print("  cd web_dashboard")
print("  python app.py")
print("\nThen open: http://localhost:5000")
