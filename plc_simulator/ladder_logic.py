"""PLC Ladder Logic Simulator for Automotive Assembly Line"""
import time
from enum import Enum
from dataclasses import dataclass
from typing import Dict, List, Callable

class StationState(Enum):
    IDLE = 0
    RUNNING = 1
    COMPLETED = 2
    ERROR = 3

@dataclass
class PLCInput:
    part_present: bool = False
    station_ready: bool = True
    emergency_stop: bool = False
    cycle_start: bool = False

@dataclass
class PLCOutput:
    robot_active: bool = False
    conveyor_run: bool = False
    station_complete: bool = False
    error_light: bool = False

class LadderLogicRung:
    def __init__(self, name: str, logic: Callable):
        self.name = name
        self.logic = logic
        self.enabled = True

class AssemblyStation:
    def __init__(self, station_id: int, name: str, cycle_time: float):
        self.station_id = station_id
        self.name = name
        self.cycle_time = cycle_time
        self.state = StationState.IDLE
        self.inputs = PLCInput()
        self.outputs = PLCOutput()
        self.timer = 0.0
        self.error_count = 0
        self.completed_count = 0
        
    def reset(self):
        self.state = StationState.IDLE
        self.timer = 0.0
        self.outputs = PLCOutput()

class PLCController:
    def __init__(self):
        self.stations: List[AssemblyStation] = []
        self.rungs: List[LadderLogicRung] = []
        self.scan_time = 0.01  # 10ms scan cycle
        self.running = False
        self.total_cycles = 0
        
    def add_station(self, station: AssemblyStation):
        self.stations.append(station)
        self._create_ladder_logic(station)
        
    def _create_ladder_logic(self, station: AssemblyStation):
        # Rung 1: Emergency Stop Logic
        def emergency_stop_rung():
            if station.inputs.emergency_stop:
                station.outputs.robot_active = False
                station.outputs.conveyor_run = False
                station.outputs.error_light = True
                station.state = StationState.ERROR
        
        # Rung 2: Start Condition
        def start_condition_rung():
            if (not station.inputs.emergency_stop and 
                station.inputs.part_present and 
                station.inputs.station_ready and
                station.inputs.cycle_start and
                station.state == StationState.IDLE):
                station.state = StationState.RUNNING
                station.timer = 0.0
                station.inputs.cycle_start = False  # Reset after starting
        
        # Rung 3: Running Logic
        def running_logic_rung():
            if station.state == StationState.RUNNING:
                station.outputs.robot_active = True
                station.outputs.conveyor_run = False
                station.timer += self.scan_time
                
                if station.timer >= station.cycle_time:
                    station.state = StationState.COMPLETED
                    station.outputs.station_complete = True
                    station.completed_count += 1
        
        # Rung 4: Completion Logic
        def completion_logic_rung():
            if station.state == StationState.COMPLETED:
                station.outputs.robot_active = False
                station.outputs.conveyor_run = True
                # Don't immediately reset - wait for orchestrator to move vehicle
                # The orchestrator will reset inputs when it moves the vehicle
        
        self.rungs.extend([
            LadderLogicRung(f"{station.name}_EmergencyStop", emergency_stop_rung),
            LadderLogicRung(f"{station.name}_StartCondition", start_condition_rung),
            LadderLogicRung(f"{station.name}_Running", running_logic_rung),
            LadderLogicRung(f"{station.name}_Completion", completion_logic_rung)
        ])
    
    def scan_cycle(self):
        """Execute one PLC scan cycle"""
        for rung in self.rungs:
            if rung.enabled:
                rung.logic()
        self.total_cycles += 1
    
    def get_metrics(self) -> Dict:
        metrics = {
            'total_cycles': self.total_cycles,
            'stations': []
        }
        for station in self.stations:
            metrics['stations'].append({
                'id': station.station_id,
                'name': station.name,
                'state': station.state.name,
                'completed': station.completed_count,
                'errors': station.error_count,
                'cycle_time': station.cycle_time,
                'timer': round(station.timer, 2),
                'outputs': {
                    'robot_active': station.outputs.robot_active,
                    'conveyor_run': station.outputs.conveyor_run,
                    'station_complete': station.outputs.station_complete,
                    'error_light': station.outputs.error_light
                }
            })
        return metrics

def create_assembly_line() -> PLCController:
    """Create a simplified automotive assembly line"""
    plc = PLCController()
    
    # Station 1: Chassis Welding
    station1 = AssemblyStation(1, "Chassis_Welding", 3.0)
    plc.add_station(station1)
    
    # Station 2: Body Assembly
    station2 = AssemblyStation(2, "Body_Assembly", 4.5)
    plc.add_station(station2)
    
    # Station 3: Paint Application
    station3 = AssemblyStation(3, "Paint_Application", 5.0)
    plc.add_station(station3)
    
    # Station 4: Engine Installation
    station4 = AssemblyStation(4, "Engine_Installation", 6.0)
    plc.add_station(station4)
    
    # Station 5: Final Assembly
    station5 = AssemblyStation(5, "Final_Assembly", 4.0)
    plc.add_station(station5)
    
    return plc
