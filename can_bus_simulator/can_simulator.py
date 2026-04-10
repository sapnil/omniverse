"""CAN Bus Simulator for Vehicle Telematics Data"""
import random
import time
from dataclasses import dataclass
from typing import Dict, List
import struct

@dataclass
class CANMessage:
    can_id: int
    data: bytes
    timestamp: float

class VehicleTelemetry:
    def __init__(self, vehicle_id: str):
        self.vehicle_id = vehicle_id
        self.speed = 0.0
        self.rpm = 0
        self.temperature = 20.0
        self.battery_voltage = 12.6
        self.fuel_level = 100.0
        self.odometer = 0.0
        self.error_codes = []
        
class CANBusSimulator:
    """Simulates Raspberry Pi collecting CAN bus data"""
    
    # Standard CAN IDs (simplified OBD-II PIDs)
    CAN_ID_SPEED = 0x0C
    CAN_ID_RPM = 0x0D
    CAN_ID_TEMP = 0x05
    CAN_ID_BATTERY = 0x42
    CAN_ID_FUEL = 0x2F
    CAN_ID_ERRORS = 0x03
    
    def __init__(self):
        self.vehicles: Dict[str, VehicleTelemetry] = {}
        self.message_queue: List[CANMessage] = []
        self.running = False
        
    def add_vehicle(self, vehicle_id: str):
        """Add a vehicle to monitor"""
        self.vehicles[vehicle_id] = VehicleTelemetry(vehicle_id)
        
    def simulate_vehicle_data(self, vehicle_id: str, station_state: str):
        """Simulate realistic vehicle data based on assembly station"""
        vehicle = self.vehicles.get(vehicle_id)
        if not vehicle:
            return
        
        # Simulate data based on assembly progress
        if station_state == "RUNNING":
            vehicle.rpm = random.randint(800, 1200)
            vehicle.temperature = min(90, vehicle.temperature + random.uniform(0.1, 0.5))
            vehicle.battery_voltage = 12.6 + random.uniform(-0.2, 0.2)
        elif station_state == "COMPLETED":
            vehicle.rpm = random.randint(1500, 2000)
            vehicle.temperature = random.uniform(85, 95)
            vehicle.battery_voltage = 13.8 + random.uniform(-0.1, 0.1)
            vehicle.odometer += random.uniform(0.01, 0.05)
        else:
            vehicle.rpm = 0
            vehicle.temperature = max(20, vehicle.temperature - random.uniform(0.1, 0.3))
            vehicle.battery_voltage = 12.6
        
        # Random error injection (5% chance)
        if random.random() < 0.05 and len(vehicle.error_codes) < 3:
            error_code = random.choice(['P0300', 'P0420', 'P0171', 'P0128'])
            if error_code not in vehicle.error_codes:
                vehicle.error_codes.append(error_code)
        
        # Generate CAN messages
        self._generate_can_messages(vehicle)
    
    def _generate_can_messages(self, vehicle: VehicleTelemetry):
        """Generate CAN bus messages from vehicle data"""
        timestamp = time.time()
        
        # Speed message
        speed_data = struct.pack('>H', int(vehicle.speed * 100))
        self.message_queue.append(CANMessage(self.CAN_ID_SPEED, speed_data, timestamp))
        
        # RPM message
        rpm_data = struct.pack('>H', vehicle.rpm)
        self.message_queue.append(CANMessage(self.CAN_ID_RPM, rpm_data, timestamp))
        
        # Temperature message
        temp_data = struct.pack('>f', vehicle.temperature)
        self.message_queue.append(CANMessage(self.CAN_ID_TEMP, temp_data, timestamp))
        
        # Battery voltage
        battery_data = struct.pack('>f', vehicle.battery_voltage)
        self.message_queue.append(CANMessage(self.CAN_ID_BATTERY, battery_data, timestamp))
        
        # Fuel level
        fuel_data = struct.pack('>f', vehicle.fuel_level)
        self.message_queue.append(CANMessage(self.CAN_ID_FUEL, fuel_data, timestamp))
    
    def get_vehicle_data(self, vehicle_id: str) -> Dict:
        """Get current vehicle telemetry data"""
        vehicle = self.vehicles.get(vehicle_id)
        if not vehicle:
            return {}
        
        return {
            'vehicle_id': vehicle.vehicle_id,
            'speed': round(vehicle.speed, 2),
            'rpm': vehicle.rpm,
            'temperature': round(vehicle.temperature, 1),
            'battery_voltage': round(vehicle.battery_voltage, 2),
            'fuel_level': round(vehicle.fuel_level, 1),
            'odometer': round(vehicle.odometer, 2),
            'error_codes': vehicle.error_codes,
            'timestamp': time.time()
        }
    
    def get_all_vehicles_data(self) -> List[Dict]:
        """Get telemetry data for all vehicles"""
        return [self.get_vehicle_data(vid) for vid in self.vehicles.keys()]
    
    def clear_error_codes(self, vehicle_id: str):
        """Clear error codes for a vehicle"""
        vehicle = self.vehicles.get(vehicle_id)
        if vehicle:
            vehicle.error_codes = []
