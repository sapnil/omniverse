"""Start Web Dashboard - Simplified"""
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

print("=" * 60)
print("🏭 AUTOMOTIVE ASSEMBLY DIGITAL TWIN")
print("=" * 60)
print()
print("Starting web dashboard...")
print("- PLC Simulator: Initializing...")
print("- CAN Bus Simulator: Initializing...")
print("- Web Server: Starting on port 5000...")
print()

# Import and run
from web_dashboard.app import app, socketio

print("=" * 60)
print("✓ Dashboard ready!")
print()
print("  Open your browser to: http://localhost:5000")
print()
print("  Press Ctrl+C to stop")
print("=" * 60)
print()

try:
    socketio.run(app, host='0.0.0.0', port=5000, debug=False, allow_unsafe_werkzeug=True)
except KeyboardInterrupt:
    print("\n\nShutting down...")
    print("✓ Server stopped")
