"""Flask Web API for Digital Twin Dashboard"""
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from flask_socketio import SocketIO, emit
import threading
import time
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from shared.orchestrator import DigitalTwinOrchestrator

app = Flask(__name__, static_folder='static')
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Global orchestrator instance
# Set use_opengl=False for web-only mode, or True to also show 3D window
orchestrator = DigitalTwinOrchestrator(use_opengl=True)
orchestrator.initialize()

# Background thread for real-time updates
def background_updates():
    """Send real-time updates to connected clients"""
    while True:
        if orchestrator.running:
            metrics = orchestrator.get_metrics()
            visualization = orchestrator.get_visualization_state()
            telemetry = orchestrator.get_telemetry_data()
            
            socketio.emit('metrics_update', metrics)
            socketio.emit('visualization_update', visualization)
            socketio.emit('telemetry_update', telemetry)
        
        time.sleep(0.5)

# Start background thread
update_thread = threading.Thread(target=background_updates, daemon=True)
update_thread.start()

@app.route('/')
def index():
    """Serve main dashboard"""
    return send_from_directory('static', 'index.html')

@app.route('/api/start', methods=['POST'])
def start_simulation():
    """Start the simulation"""
    orchestrator.start()
    return jsonify({'status': 'started'})

@app.route('/api/stop', methods=['POST'])
def stop_simulation():
    """Stop the simulation"""
    orchestrator.stop()
    return jsonify({'status': 'stopped'})

@app.route('/api/pause', methods=['POST'])
def pause_simulation():
    """Pause/Resume the simulation"""
    orchestrator.pause()
    return jsonify({'status': 'paused' if orchestrator.paused else 'resumed'})

@app.route('/api/speed', methods=['POST'])
def set_speed():
    """Set simulation speed"""
    data = request.json
    speed = data.get('speed', 1.0)
    orchestrator.set_speed(speed)
    return jsonify({'speed': orchestrator.simulation_speed})

@app.route('/api/emergency-stop', methods=['POST'])
def emergency_stop():
    """Trigger emergency stop"""
    orchestrator.trigger_emergency_stop()
    return jsonify({'status': 'emergency_stop_triggered'})

@app.route('/api/reset-emergency', methods=['POST'])
def reset_emergency():
    """Reset emergency stop"""
    orchestrator.reset_emergency_stop()
    return jsonify({'status': 'emergency_stop_reset'})

@app.route('/api/metrics', methods=['GET'])
def get_metrics():
    """Get current metrics"""
    return jsonify(orchestrator.get_metrics())

@app.route('/api/visualization', methods=['GET'])
def get_visualization():
    """Get visualization state"""
    return jsonify(orchestrator.get_visualization_state())

@app.route('/api/telemetry', methods=['GET'])
def get_telemetry():
    """Get vehicle telemetry data"""
    return jsonify(orchestrator.get_telemetry_data())

@app.route('/api/test', methods=['POST'])
def run_tests():
    """Run VPLC test suite"""
    results = orchestrator.run_tests()
    return jsonify(results)

@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    emit('connected', {'status': 'connected'})

if __name__ == '__main__':
    print("Starting Digital Twin Dashboard...")
    print("Access at: http://localhost:5000")
    socketio.run(app, host='0.0.0.0', port=5000, debug=False, allow_unsafe_werkzeug=True)
