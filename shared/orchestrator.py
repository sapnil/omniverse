"""Main Orchestrator - Integrates PLC, CAN Bus, and Omniverse Twin"""
import time
import threading
from typing import Dict, List
import random

import sys
sys.path.append('.')

from plc_simulator.ladder_logic import create_assembly_line, StationState
from can_bus_simulator.can_simulator import CANBusSimulator
from omniverse_twin.digital_twin import OmniverseTwin
from vplc_testing.test_framework import create_test_suite

class DigitalTwinOrchestrator:
    def __init__(self, use_opengl: bool = False):
        self.plc = create_assembly_line()
        self.can_bus = CANBusSimulator()
        self.omniverse = OmniverseTwin(use_opengl=use_opengl)
        self.test_runner = create_test_suite(self.plc)
        
        self.running = False
        self.paused = False
        self.simulation_speed = 1.0
        self.current_vehicle_id = 0
        self.vehicles_in_production: Dict[int, str] = {}  # station_id -> vehicle_id
        
        # Metrics
        self.total_vehicles_produced = 0
        self.total_errors = 0
        self.average_cycle_time = 0.0
        self.cycle_times: List[float] = []
        self.start_time = None
        
    def initialize(self):
        """Initialize all systems"""
        self.omniverse.initialize_scene(self.plc)
        
        # Add initial vehicles to CAN bus monitoring
        for i in range(5):
            vehicle_id = f"VEH_{i:04d}"
            self.can_bus.add_vehicle(vehicle_id)
    
    def start(self):
        """Start the simulation"""
        self.running = True
        self.start_time = time.time()
        
        # Start simulation thread
        self.sim_thread = threading.Thread(target=self._simulation_loop, daemon=True)
        self.sim_thread.start()
    
    def stop(self):
        """Stop the simulation"""
        self.running = False
    
    def pause(self):
        """Pause the simulation"""
        self.paused = not self.paused
    
    def set_speed(self, speed: float):
        """Set simulation speed multiplier"""
        self.simulation_speed = max(0.1, min(10.0, speed))
    
    def trigger_emergency_stop(self):
        """Trigger emergency stop on all stations"""
        for station in self.plc.stations:
            station.inputs.emergency_stop = True
    
    def reset_emergency_stop(self):
        """Reset emergency stop"""
        for station in self.plc.stations:
            station.inputs.emergency_stop = False
    
    def _simulation_loop(self):
        """Main simulation loop"""
        last_update = time.time()
        
        while self.running:
            if self.paused:
                time.sleep(0.1)
                continue
            
            current_time = time.time()
            dt = (current_time - last_update) * self.simulation_speed
            
            if dt >= self.plc.scan_time:
                # Update PLC logic
                self._update_stations()
                self.plc.scan_cycle()
                
                # Update CAN bus data
                self._update_can_bus()
                
                # Update Omniverse visualization
                self._update_visualization()
                
                last_update = current_time
            
            time.sleep(0.001)
    
    def _update_stations(self):
        """Update station inputs and manage vehicle flow"""
        # First, handle vehicle movement from completed stations
        for station in self.plc.stations:
            if station.state == StationState.COMPLETED:
                vehicle_id = self.vehicles_in_production.get(station.station_id)
                
                if vehicle_id:
                    # Check if this is the last station
                    if station.station_id >= len(self.plc.stations):
                        # Vehicle completed entire line
                        self.total_vehicles_produced += 1
                        del self.vehicles_in_production[station.station_id]
                        
                        # Reset station to IDLE
                        station.state = StationState.IDLE
                        station.inputs.part_present = False
                        station.inputs.cycle_start = False
                        station.outputs.station_complete = False
                        
                        # Remove vehicle from visualization
                        self.omniverse.vehicles_on_line = [
                            v for v in self.omniverse.vehicles_on_line 
                            if v['id'] != vehicle_id
                        ]
                    else:
                        # Try to move to next station
                        next_station_id = station.station_id + 1
                        next_station = self.plc.stations[next_station_id - 1]
                        
                        # Only move if next station is idle and doesn't have a vehicle
                        if (next_station.state == StationState.IDLE and 
                            next_station_id not in self.vehicles_in_production):
                            # Move vehicle to next station
                            self.vehicles_in_production[next_station_id] = vehicle_id
                            del self.vehicles_in_production[station.station_id]
                            
                            # Reset current station to IDLE
                            station.state = StationState.IDLE
                            station.inputs.part_present = False
                            station.inputs.cycle_start = False
                            station.outputs.station_complete = False
                            
                            # Start next station
                            next_station.inputs.part_present = True
                            next_station.inputs.cycle_start = True
                            
                            # Update visualization
                            self.omniverse.add_vehicle_to_line(vehicle_id, next_station_id)
        
        # Then, inject new vehicles at first station
        first_station = self.plc.stations[0]
        if (first_station.state == StationState.IDLE and 
            1 not in self.vehicles_in_production):
            # 30% chance to start new vehicle each scan cycle
            if random.random() < 0.3:
                # Create new vehicle
                self.current_vehicle_id += 1
                vehicle_id = f"VEH_{self.current_vehicle_id:04d}"
                self.vehicles_in_production[1] = vehicle_id
                self.can_bus.add_vehicle(vehicle_id)
                self.omniverse.add_vehicle_to_line(vehicle_id, 1)
                
                # Start first station
                first_station.inputs.part_present = True
                first_station.inputs.cycle_start = True
    
    def _update_can_bus(self):
        """Update CAN bus telemetry data"""
        for station_id, vehicle_id in self.vehicles_in_production.items():
            station = self.plc.stations[station_id - 1]
            self.can_bus.simulate_vehicle_data(vehicle_id, station.state.name)
    
    def _update_visualization(self):
        """Update Omniverse digital twin visualization"""
        for station in self.plc.stations:
            outputs = {
                'robot_active': station.outputs.robot_active,
                'conveyor_run': station.outputs.conveyor_run,
                'station_complete': station.outputs.station_complete,
                'error_light': station.outputs.error_light
            }
            self.omniverse.update_station(station.station_id, station.state.name, outputs)
            
            # Update vehicle position
            vehicle_id = self.vehicles_in_production.get(station.station_id)
            if vehicle_id and station.state == StationState.RUNNING:
                progress = (station.timer / station.cycle_time) * 100
                self.omniverse.update_vehicle_position(vehicle_id, progress)
        
        # Update conveyor
        any_conveyor_running = any(s.outputs.conveyor_run for s in self.plc.stations)
        self.omniverse.update_conveyor(1.0 if any_conveyor_running else 0.0)
    
    def get_metrics(self) -> Dict:
        """Get current system metrics"""
        plc_metrics = self.plc.get_metrics()
        
        # Calculate efficiency
        total_completed = sum(s['completed'] for s in plc_metrics['stations'])
        total_errors = sum(s['errors'] for s in plc_metrics['stations'])
        
        # Calculate average cycle time
        if self.start_time:
            elapsed_time = time.time() - self.start_time
            avg_cycle_time = elapsed_time / max(1, total_completed)
        else:
            avg_cycle_time = 0.0
        
        # Calculate throughput
        throughput = total_completed / max(1, (time.time() - self.start_time) / 60) if self.start_time else 0
        
        return {
            'plc': plc_metrics,
            'vehicles_produced': self.total_vehicles_produced,
            'vehicles_in_production': len(self.vehicles_in_production),
            'total_errors': total_errors,
            'average_cycle_time': round(avg_cycle_time, 2),
            'throughput_per_minute': round(throughput, 2),
            'simulation_speed': self.simulation_speed,
            'running': self.running,
            'paused': self.paused,
            'uptime': round(time.time() - self.start_time, 1) if self.start_time else 0
        }
    
    def get_visualization_state(self) -> Dict:
        """Get current visualization state"""
        return self.omniverse.get_scene_state()
    
    def get_telemetry_data(self) -> List[Dict]:
        """Get all vehicle telemetry data"""
        return self.can_bus.get_all_vehicles_data()
    
    def run_tests(self) -> Dict:
        """Run VPLC test suite"""
        return self.test_runner.run_tests()
