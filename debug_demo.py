"""Debug Demo - Shows vehicle flow in console"""
import sys
import time
sys.path.append('.')

from shared.orchestrator import DigitalTwinOrchestrator

def print_assembly_line(orchestrator):
    """Print visual representation of assembly line"""
    print("\n" + "="*80)
    print("ASSEMBLY LINE STATUS")
    print("="*80)
    
    # Print header
    stations_header = ""
    for station in orchestrator.plc.stations:
        stations_header += f"  Station {station.station_id}  "
    print(stations_header)
    
    # Print vehicle positions
    vehicle_line = ""
    for station in orchestrator.plc.stations:
        vehicle_id = orchestrator.vehicles_in_production.get(station.station_id)
        if vehicle_id:
            vehicle_line += f"   [{vehicle_id[-4:]}]   "
        else:
            vehicle_line += "     [ ]     "
    print(vehicle_line)
    
    # Print station states
    state_line = ""
    for station in orchestrator.plc.stations:
        state = station.state.name[:4].ljust(4)
        state_line += f"   {state}     "
    print(state_line)
    
    # Print timers
    timer_line = ""
    for station in orchestrator.plc.stations:
        timer = f"{station.timer:.1f}s".ljust(4)
        timer_line += f"   {timer}     "
    print(timer_line)
    
    print("="*80)
    print(f"Vehicles Produced: {orchestrator.total_vehicles_produced}")
    print(f"In Production: {len(orchestrator.vehicles_in_production)}")
    print(f"Vehicle Map: {orchestrator.vehicles_in_production}")
    print("="*80)

def main():
    """Run debug demo"""
    print("Initializing Digital Twin System...")
    orchestrator = DigitalTwinOrchestrator()
    orchestrator.initialize()
    
    print("Starting simulation...")
    orchestrator.start()
    
    try:
        # Run for 60 seconds with detailed output
        for i in range(60):
            time.sleep(1)
            
            # Print every 2 seconds
            if i % 2 == 0:
                print_assembly_line(orchestrator)
                
                # Show what's happening
                for station in orchestrator.plc.stations:
                    if station.state.name == "RUNNING":
                        progress = (station.timer / station.cycle_time) * 100
                        print(f"  → Station {station.station_id}: {progress:.0f}% complete")
                    elif station.state.name == "COMPLETED":
                        print(f"  ✓ Station {station.station_id}: COMPLETED - ready to move")
        
    except KeyboardInterrupt:
        print("\n\nStopping simulation...")
    finally:
        orchestrator.stop()
        
        # Final status
        print("\n\n" + "="*80)
        print("FINAL RESULTS")
        print("="*80)
        print_assembly_line(orchestrator)
        
        metrics = orchestrator.get_metrics()
        print(f"\nTotal Vehicles Produced: {metrics['vehicles_produced']}")
        print(f"Total Errors: {metrics['total_errors']}")
        print(f"Average Cycle Time: {metrics['average_cycle_time']}s")
        print(f"Throughput: {metrics['throughput_per_minute']:.2f} vehicles/min")
        
        print("\n✅ Debug demo completed!")

if __name__ == "__main__":
    main()
