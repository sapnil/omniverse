"""Simple test to verify vehicle flow"""
import sys
import time
sys.path.append('.')

from shared.orchestrator import DigitalTwinOrchestrator
from plc_simulator.ladder_logic import StationState

def test_vehicle_flow():
    """Test that vehicles move through stations"""
    print("="*60)
    print("VEHICLE FLOW TEST")
    print("="*60)
    
    # Initialize
    print("\n1. Initializing orchestrator...")
    orch = DigitalTwinOrchestrator()
    orch.initialize()
    
    # Start simulation
    print("2. Starting simulation...")
    orch.start()
    
    # Wait for first vehicle
    print("3. Waiting for first vehicle to enter Station 1...")
    timeout = 5
    start = time.time()
    while len(orch.vehicles_in_production) == 0:
        time.sleep(0.1)
        if time.time() - start > timeout:
            print("   ❌ FAIL: No vehicle entered Station 1 within 5 seconds")
            orch.stop()
            return False
    
    first_vehicle = list(orch.vehicles_in_production.values())[0]
    print(f"   ✓ Vehicle {first_vehicle} entered Station 1")
    
    # Wait for vehicle to complete Station 1
    print("4. Waiting for Station 1 to complete (3 seconds)...")
    time.sleep(4)  # Wait a bit longer than cycle time
    
    station1 = orch.plc.stations[0]
    if station1.completed_count == 0:
        print(f"   ❌ FAIL: Station 1 never completed (state: {station1.state.name}, timer: {station1.timer:.2f}s)")
        orch.stop()
        return False
    
    print(f"   ✓ Station 1 completed (timer: {station1.timer:.2f}s)")
    
    # Check if vehicle moved to Station 2
    print("5. Checking if vehicle moved to Station 2...")
    time.sleep(1)  # Give time for movement
    
    if 2 in orch.vehicles_in_production:
        vehicle_at_2 = orch.vehicles_in_production[2]
        print(f"   ✓ Vehicle {vehicle_at_2} is now at Station 2")
    else:
        print(f"   ❌ FAIL: No vehicle at Station 2")
        print(f"   Current vehicles: {orch.vehicles_in_production}")
        orch.stop()
        return False
    
    # Check Station 1 is IDLE again
    if station1.state == StationState.IDLE:
        print("   ✓ Station 1 reset to IDLE")
    else:
        print(f"   ⚠ WARNING: Station 1 is {station1.state.name}, not IDLE")
    
    # Wait for vehicle to progress through more stations
    print("6. Waiting for vehicle to progress through stations...")
    time.sleep(10)
    
    # Check progress
    print("\n7. Checking progress...")
    print(f"   Vehicles in production: {orch.vehicles_in_production}")
    print(f"   Vehicles produced: {orch.total_vehicles_produced}")
    
    # Verify at least one vehicle moved past Station 2
    max_station = max(orch.vehicles_in_production.keys()) if orch.vehicles_in_production else 0
    if max_station >= 3:
        print(f"   ✓ Vehicles reached Station {max_station}")
    else:
        print(f"   ⚠ WARNING: Vehicles only reached Station {max_station}")
    
    # Stop simulation
    orch.stop()
    
    # Final check
    print("\n" + "="*60)
    print("TEST RESULTS")
    print("="*60)
    
    if station1.completed_count > 0 and max_station >= 2:
        print("✅ PASS: Vehicles are moving through stations!")
        print(f"   - Station 1 completed: {station1.completed_count} times")
        print(f"   - Highest station reached: {max_station}")
        print(f"   - Vehicles produced: {orch.total_vehicles_produced}")
        return True
    else:
        print("❌ FAIL: Vehicles are not moving properly")
        print(f"   - Station 1 completed: {station1.completed_count} times")
        print(f"   - Highest station reached: {max_station}")
        return False

if __name__ == "__main__":
    success = test_vehicle_flow()
    sys.exit(0 if success else 1)
