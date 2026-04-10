"""VPLC Structured Testing Framework"""
import time
from typing import List, Dict, Callable
from dataclasses import dataclass

@dataclass
class TestCase:
    name: str
    description: str
    setup: Callable
    execute: Callable
    verify: Callable
    passed: bool = False
    error_msg: str = ""

class VPLCTestRunner:
    def __init__(self, plc_controller):
        self.plc = plc_controller
        self.test_cases: List[TestCase] = []
        self.results = []
        
    def add_test(self, test_case: TestCase):
        self.test_cases.append(test_case)
    
    def run_tests(self) -> Dict:
        """Execute all test cases"""
        self.results = []
        passed = 0
        failed = 0
        
        for test in self.test_cases:
            try:
                # Setup
                test.setup()
                
                # Execute
                test.execute()
                
                # Verify
                test.passed = test.verify()
                
                if test.passed:
                    passed += 1
                    test.error_msg = ""
                else:
                    failed += 1
                    test.error_msg = "Verification failed"
                    
            except Exception as e:
                test.passed = False
                test.error_msg = str(e)
                failed += 1
            
            self.results.append({
                'name': test.name,
                'description': test.description,
                'passed': test.passed,
                'error': test.error_msg
            })
        
        return {
            'total': len(self.test_cases),
            'passed': passed,
            'failed': failed,
            'results': self.results
        }

def create_test_suite(plc_controller) -> VPLCTestRunner:
    """Create structured test suite for PLC logic"""
    runner = VPLCTestRunner(plc_controller)
    
    # Test 1: Emergency Stop
    def test_emergency_stop():
        test = TestCase(
            name="Emergency_Stop_Test",
            description="Verify emergency stop halts all stations",
            setup=lambda: None,
            execute=lambda: None,
            verify=lambda: True
        )
        
        def setup():
            for station in plc_controller.stations:
                station.reset()
                station.inputs.emergency_stop = True
        
        def execute():
            plc_controller.scan_cycle()
        
        def verify():
            for station in plc_controller.stations:
                if station.outputs.robot_active or station.outputs.conveyor_run:
                    return False
                if not station.outputs.error_light:
                    return False
            return True
        
        test.setup = setup
        test.execute = execute
        test.verify = verify
        return test
    
    # Test 2: Normal Cycle
    def test_normal_cycle():
        test = TestCase(
            name="Normal_Cycle_Test",
            description="Verify station completes normal cycle",
            setup=lambda: None,
            execute=lambda: None,
            verify=lambda: True
        )
        
        def setup():
            station = plc_controller.stations[0]
            station.reset()
            station.inputs.part_present = True
            station.inputs.station_ready = True
            station.inputs.cycle_start = True
            station.inputs.emergency_stop = False
        
        def execute():
            station = plc_controller.stations[0]
            cycles = int(station.cycle_time / plc_controller.scan_time) + 10
            for _ in range(cycles):
                plc_controller.scan_cycle()
                time.sleep(plc_controller.scan_time)
        
        def verify():
            station = plc_controller.stations[0]
            return station.completed_count > 0
        
        test.setup = setup
        test.execute = execute
        test.verify = verify
        return test
    
    # Test 3: Part Present Interlock
    def test_part_present_interlock():
        test = TestCase(
            name="Part_Present_Interlock_Test",
            description="Verify station won't start without part present",
            setup=lambda: None,
            execute=lambda: None,
            verify=lambda: True
        )
        
        def setup():
            station = plc_controller.stations[0]
            station.reset()
            station.inputs.part_present = False
            station.inputs.station_ready = True
            station.inputs.cycle_start = True
            station.inputs.emergency_stop = False
        
        def execute():
            for _ in range(10):
                plc_controller.scan_cycle()
        
        def verify():
            station = plc_controller.stations[0]
            return station.state.name == "IDLE"
        
        test.setup = setup
        test.execute = execute
        test.verify = verify
        return test
    
    # Add all tests
    runner.add_test(test_emergency_stop())
    runner.add_test(test_normal_cycle())
    runner.add_test(test_part_present_interlock())
    
    return runner
