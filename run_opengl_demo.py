"""Standalone OpenGL Digital Twin Demo"""
import sys
sys.path.append('.')

from shared.orchestrator import DigitalTwinOrchestrator
import time

def main():
    print("=" * 60)
    print("🏭 OpenGL Digital Twin Demo")
    print("=" * 60)
    print()
    print("Initializing components...")
    
    # Create orchestrator with OpenGL enabled
    orchestrator = DigitalTwinOrchestrator(use_opengl=True)
    print("✓ PLC Simulator initialized")
    
    orchestrator.initialize()
    print("✓ Scene initialized with 5 stations")
    print("✓ CAN Bus Simulator initialized")
    print("✓ OpenGL 3D Viewer starting...")
    print()
    print("=" * 60)
    print("OpenGL Window Controls:")
    print("  - ESC or close window to exit")
    print("  - Window shows 3D assembly line")
    print()
    print("What you'll see:")
    print("  - Grid floor")
    print("  - 5 robot stations (cubes)")
    print("  - Stations turn GREEN when active")
    print("  - Red vehicles (🚗) appear at stations")
    print("  - Robots rotate when working")
    print("=" * 60)
    print()
    
    # Give OpenGL window time to initialize
    time.sleep(2)
    
    # Start simulation
    print("Starting simulation...")
    orchestrator.start()
    print("✓ Simulation running")
    print()
    
    try:
        # Keep running and print metrics
        last_print = time.time()
        while orchestrator.running:
            time.sleep(1)
            
            # Print metrics every 5 seconds
            if time.time() - last_print >= 5:
                metrics = orchestrator.get_metrics()
                viz = orchestrator.get_visualization_state()
                
                print(f"📊 Produced: {metrics['vehicles_produced']} | "
                      f"In Production: {metrics['vehicles_in_production']} | "
                      f"Stations: {len(viz.get('stations', []))} | "
                      f"Vehicles: {len(viz.get('vehicles', []))} | "
                      f"Uptime: {metrics['uptime']}s")
                
                last_print = time.time()
                
    except KeyboardInterrupt:
        print("\n\n🛑 Stopping simulation...")
        orchestrator.stop()
        print("✓ Simulation stopped")

if __name__ == "__main__":
    main()
