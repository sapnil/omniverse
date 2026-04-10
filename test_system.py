"""Quick Test Script - Verify All Components"""
import sys
sys.path.append('.')

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    
    try:
        from plc_simulator.ladder_logic import create_assembly_line, PLCController, AssemblyStation
        print("✓ PLC Simulator imported successfully")
    except Exception as e:
        print(f"✗ PLC Simulator import failed: {e}")
        return False
    
    try:
        from vplc_testing.test_framework import create_test_suite, VPLCTestRunner
        print("✓ VPLC Testing imported successfully")
    except Exception as e:
        print(f"✗ VPLC Testing import failed: {e}")
        return False
    
    try:
        from can_bus_simulator.can_simulator import CANBusSimulator, VehicleTelemetry
        print("✓ CAN Bus Simulator imported successfully")
    except Exception as e:
        print(f"✗ CAN Bus Simulator import failed: {e}")
        return False
    
    try:
        from omniverse_twin.digital_twin import OmniverseTwin
        print("✓ Omniverse Twin imported successfully")
    except Exception as e:
        print(f"✗ Omniverse Twin import failed: {e}")
        return False
    
    try:
        from shared.orchestrator import DigitalTwinOrchestrator
        print("✓ Orchestrator imported successfully")
    except Exception as e:
        print(f"✗ Orchestrator import failed: {e}")
        return False
    
    return True

def test_plc_logic():
    """Test PLC ladder logic"""
    print("\nTesting PLC Logic...")
    
    from plc_simulator.ladder_logic import create_assembly_line
    
    plc = create_assembly_line()
    assert len(plc.stations) == 5, "Should have 5 stations"
    assert len(plc.rungs) == 20, "Should have 20 rungs (4 per station)"
    
    # Test scan cycle
    plc.scan_cycle()
    assert plc.total_cycles == 1, "Should have completed 1 scan cycle"
    
    print("✓ PLC Logic tests passed")
    return True

def test_can_bus():
    """Test CAN bus simulator"""
    print("\nTesting CAN Bus Simulator...")
    
    from can_bus_simulator.can_simulator import CANBusSimulator
    
    can_bus = CANBusSimulator()
    can_bus.add_vehicle("TEST_001")
    
    assert "TEST_001" in can_bus.vehicles, "Vehicle should be added"
    
    can_bus.simulate_vehicle_data("TEST_001", "RUNNING")
    data = can_bus.get_vehicle_data("TEST_001")
    
    assert data['vehicle_id'] == "TEST_001", "Vehicle ID should match"
    assert 'rpm' in data, "Should have RPM data"
    assert 'temperature' in data, "Should have temperature data"
    
    print("✓ CAN Bus Simulator tests passed")
    return True

def test_omniverse_twin():
    """Test Omniverse digital twin"""
    print("\nTesting Omniverse Digital Twin...")
    
    from omniverse_twin.digital_twin import OmniverseTwin
    from plc_simulator.ladder_logic import create_assembly_line
    
    twin = OmniverseTwin()
    plc = create_assembly_line()
    twin.initialize_scene(plc)
    
    assert len(twin.stations) == 5, "Should have 5 stations"
    
    scene_state = twin.get_scene_state()
    assert 'stations' in scene_state, "Should have stations in scene"
    assert 'conveyor_speed' in scene_state, "Should have conveyor speed"
    
    print("✓ Omniverse Digital Twin tests passed")
    return True

def test_orchestrator():
    """Test main orchestrator"""
    print("\nTesting Orchestrator...")
    
    from shared.orchestrator import DigitalTwinOrchestrator
    
    orchestrator = DigitalTwinOrchestrator()
    orchestrator.initialize()
    
    assert orchestrator.plc is not None, "PLC should be initialized"
    assert orchestrator.can_bus is not None, "CAN bus should be initialized"
    assert orchestrator.omniverse is not None, "Omniverse should be initialized"
    
    metrics = orchestrator.get_metrics()
    assert 'plc' in metrics, "Should have PLC metrics"
    assert 'vehicles_produced' in metrics, "Should have production metrics"
    
    print("✓ Orchestrator tests passed")
    return True

def test_vplc_framework():
    """Test VPLC testing framework"""
    print("\nTesting VPLC Framework...")
    
    from vplc_testing.test_framework import create_test_suite
    from plc_simulator.ladder_logic import create_assembly_line
    
    plc = create_assembly_line()
    test_runner = create_test_suite(plc)
    
    assert len(test_runner.test_cases) > 0, "Should have test cases"
    
    print("✓ VPLC Framework tests passed")
    return True

def main():
    """Run all tests"""
    print("="*60)
    print("DIGITAL TWIN SYSTEM - COMPONENT TESTS")
    print("="*60)
    
    tests = [
        ("Import Test", test_imports),
        ("PLC Logic Test", test_plc_logic),
        ("CAN Bus Test", test_can_bus),
        ("Omniverse Twin Test", test_omniverse_twin),
        ("VPLC Framework Test", test_vplc_framework),
        ("Orchestrator Test", test_orchestrator),
    ]
    
    passed = 0
    failed = 0
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"✗ {test_name} failed: {e}")
            failed += 1
    
    print("\n" + "="*60)
    print(f"TEST RESULTS: {passed} passed, {failed} failed")
    print("="*60)
    
    if failed == 0:
        print("\n✅ All tests passed! System is ready to run.")
        print("\nNext steps:")
        print("1. Run standalone demo: python demo.py")
        print("2. Run web dashboard: python web_dashboard/app.py")
    else:
        print("\n⚠️ Some tests failed. Please check the errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
