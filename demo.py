"""Standalone Demo Script - Test without Web Interface"""
import sys
import time
sys.path.append('.')

from shared.orchestrator import DigitalTwinOrchestrator

def print_metrics(metrics):
    """Print formatted metrics to console"""
    print("\n" + "="*60)
    print("AUTOMOTIVE ASSEMBLY DIGITAL TWIN - METRICS")
    print("="*60)
    
    print(f"\n📊 PRODUCTION METRICS:")
    print(f"  Vehicles Produced: {metrics['vehicles_produced']}")
    print(f"  In Production: {metrics['vehicles_in_production']}")
    print(f"  Avg Cycle Time: {metrics['average_cycle_time']}s")
    print(f"  Throughput: {metrics['throughput_per_minute']:.2f}/min")
    
    print(f"\n⚙️ SYSTEM STATUS:")
    print(f"  Total Errors: {metrics['total_errors']}")
    print(f"  PLC Cycles: {metrics['plc']['total_cycles']}")
    print(f"  Uptime: {metrics['uptime']}s")
    print(f"  Speed: {metrics['simulation_speed']}x")
    print(f"  Status: {'RUNNING' if metrics['running'] else 'STOPPED'}")
    
    print(f"\n🏭 STATION STATUS:")
    for station in metrics['plc']['stations']:
        status_icon = "🟢" if station['outputs']['robot_active'] else "⚪"
        print(f"  {status_icon} {station['name']}: {station['state']} "
              f"(Completed: {station['completed']}, Errors: {station['errors']})")
    
    print("\n" + "="*60)

def main():
    """Run standalone demo"""
    print("Initializing Digital Twin System...")
    orchestrator = DigitalTwinOrchestrator()
    orchestrator.initialize()
    
    print("Starting simulation...")
    orchestrator.start()
    
    try:
        # Run for 30 seconds
        for i in range(30):
            time.sleep(1)
            
            if i % 5 == 0:  # Print metrics every 5 seconds
                metrics = orchestrator.get_metrics()
                print_metrics(metrics)
                
                # Print telemetry sample
                telemetry = orchestrator.get_telemetry_data()
                if telemetry:
                    print(f"\n🚗 SAMPLE VEHICLE TELEMETRY:")
                    vehicle = telemetry[0]
                    print(f"  Vehicle: {vehicle['vehicle_id']}")
                    print(f"  RPM: {vehicle['rpm']}")
                    print(f"  Temperature: {vehicle['temperature']}°C")
                    print(f"  Battery: {vehicle['battery_voltage']}V")
                    print(f"  Errors: {vehicle['error_codes'] if vehicle['error_codes'] else 'None'}")
        
        # Run VPLC tests
        print("\n\n🧪 Running VPLC Test Suite...")
        test_results = orchestrator.run_tests()
        print(f"\nTest Results:")
        print(f"  Total: {test_results['total']}")
        print(f"  Passed: {test_results['passed']} ✓")
        print(f"  Failed: {test_results['failed']} ✗")
        
        for result in test_results['results']:
            status = "✓ PASS" if result['passed'] else "✗ FAIL"
            print(f"  {status}: {result['name']}")
            if result['error']:
                print(f"    Error: {result['error']}")
        
    except KeyboardInterrupt:
        print("\n\nStopping simulation...")
    finally:
        orchestrator.stop()
        
        # Final metrics
        print("\n\n📈 FINAL METRICS:")
        final_metrics = orchestrator.get_metrics()
        print_metrics(final_metrics)
        
        print("\n✅ Demo completed successfully!")
        print("To run the full web dashboard, execute: python web_dashboard/app.py")

if __name__ == "__main__":
    main()
