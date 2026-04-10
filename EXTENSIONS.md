# Extension Examples

This document shows how to extend the digital twin system with custom features.

## Example 1: Add a New Assembly Station

### Step 1: Modify ladder_logic.py

```python
# In create_assembly_line() function, add:
station6 = AssemblyStation(6, "Quality_Inspection", 3.5)
plc.add_station(station6)
```

### Step 2: Update config.json

```json
{
  "id": 6,
  "name": "Quality_Inspection",
  "cycle_time": 3.5,
  "position": [50, 0, 0]
}
```

### Step 3: Update the dashboard
The visualization will automatically include the new station.

## Example 2: Add Custom Telemetry Parameter

### Step 1: Modify VehicleTelemetry in can_simulator.py

```python
@dataclass
class VehicleTelemetry:
    # ... existing fields ...
    tire_pressure: float = 32.0  # Add new field
```

### Step 2: Update simulate_vehicle_data()

```python
def simulate_vehicle_data(self, vehicle_id: str, station_state: str):
    vehicle = self.vehicles.get(vehicle_id)
    if not vehicle:
        return
    
    # Add tire pressure simulation
    vehicle.tire_pressure = 32.0 + random.uniform(-2, 2)
```

### Step 3: Update get_vehicle_data()

```python
return {
    # ... existing fields ...
    'tire_pressure': round(vehicle.tire_pressure, 1)
}
```

## Example 3: Add Custom PLC Logic Rung

### In _create_ladder_logic() method:

```python
# Rung 5: Quality Check Logic
def quality_check_rung():
    if station.state == StationState.COMPLETED:
        # Simulate quality check (95% pass rate)
        if random.random() < 0.95:
            station.outputs.quality_pass = True
        else:
            station.state = StationState.ERROR
            station.error_count += 1

self.rungs.append(
    LadderLogicRung(f"{station.name}_QualityCheck", quality_check_rung)
)
```

## Example 4: Add Custom Metric

### Step 1: Add to orchestrator.py get_metrics()

```python
def get_metrics(self) -> Dict:
    # ... existing code ...
    
    # Calculate custom metric
    stations_utilization = sum(
        1 for s in self.plc.stations 
        if s.state == StationState.RUNNING
    ) / len(self.plc.stations) * 100
    
    return {
        # ... existing metrics ...
        'stations_utilization': round(stations_utilization, 1)
    }
```

### Step 2: Display in dashboard (index.html)

```html
<div class="metric">
    <span class="metric-label">Station Utilization</span>
    <span class="metric-value" id="utilization">0%</span>
</div>
```

```javascript
function updateMetrics(data) {
    // ... existing code ...
    document.getElementById('utilization').textContent = 
        data.stations_utilization + '%';
}
```

## Example 5: Add Custom Test Case

### In test_framework.py create_test_suite():

```python
def test_cycle_time_accuracy():
    test = TestCase(
        name="Cycle_Time_Accuracy_Test",
        description="Verify station completes within expected time",
        setup=lambda: None,
        execute=lambda: None,
        verify=lambda: True
    )
    
    def setup():
        station = plc_controller.stations[0]
        station.reset()
        station.inputs.part_present = True
        station.inputs.cycle_start = True
    
    def execute():
        station = plc_controller.stations[0]
        start_time = time.time()
        
        while station.state != StationState.COMPLETED:
            plc_controller.scan_cycle()
            time.sleep(plc_controller.scan_time)
        
        self.actual_time = time.time() - start_time
    
    def verify():
        station = plc_controller.stations[0]
        expected = station.cycle_time
        tolerance = 0.1  # 100ms tolerance
        return abs(self.actual_time - expected) < tolerance
    
    test.setup = setup
    test.execute = execute
    test.verify = verify
    return test

runner.add_test(test_cycle_time_accuracy())
```

## Example 6: Add REST API Endpoint

### In app.py:

```python
@app.route('/api/station/<int:station_id>/reset', methods=['POST'])
def reset_station(station_id):
    """Reset a specific station"""
    if 1 <= station_id <= len(orchestrator.plc.stations):
        station = orchestrator.plc.stations[station_id - 1]
        station.reset()
        return jsonify({'status': 'reset', 'station_id': station_id})
    return jsonify({'error': 'Invalid station ID'}), 400
```

## Example 7: Add Data Logging

### Create a new file: shared/data_logger.py

```python
import csv
import time
from datetime import datetime

class DataLogger:
    def __init__(self, filename='production_log.csv'):
        self.filename = filename
        self.init_log()
    
    def init_log(self):
        with open(self.filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                'timestamp', 'station_id', 'state', 
                'cycle_time', 'completed', 'errors'
            ])
    
    def log_station(self, station):
        with open(self.filename, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.now().isoformat(),
                station.station_id,
                station.state.name,
                station.cycle_time,
                station.completed_count,
                station.error_count
            ])
```

### Use in orchestrator.py:

```python
from shared.data_logger import DataLogger

class DigitalTwinOrchestrator:
    def __init__(self):
        # ... existing code ...
        self.logger = DataLogger()
    
    def _update_stations(self):
        # ... existing code ...
        
        # Log station state changes
        for station in self.plc.stations:
            if station.state == StationState.COMPLETED:
                self.logger.log_station(station)
```

## Example 8: Add Predictive Maintenance

### Create: shared/predictive_maintenance.py

```python
class PredictiveMaintenance:
    def __init__(self):
        self.maintenance_threshold = 100  # cycles
        self.alerts = []
    
    def check_station(self, station):
        total_cycles = station.completed_count + station.error_count
        
        if total_cycles >= self.maintenance_threshold:
            alert = {
                'station_id': station.station_id,
                'station_name': station.name,
                'cycles': total_cycles,
                'message': f'Maintenance recommended for {station.name}'
            }
            self.alerts.append(alert)
            return alert
        return None
    
    def get_alerts(self):
        return self.alerts
    
    def clear_alerts(self):
        self.alerts = []
```

## Example 9: Add Database Storage

### Install SQLAlchemy:
```bash
pip install sqlalchemy
```

### Create: shared/database.py

```python
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

Base = declarative_base()

class ProductionRecord(Base):
    __tablename__ = 'production'
    
    id = Column(Integer, primary_key=True)
    vehicle_id = Column(String)
    station_id = Column(Integer)
    timestamp = Column(DateTime, default=datetime.now)
    cycle_time = Column(Float)
    status = Column(String)

engine = create_engine('sqlite:///production.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
```

## Example 10: Add Email Alerts

### Install smtplib (built-in) and configure:

```python
import smtplib
from email.mime.text import MIMEText

class AlertSystem:
    def __init__(self, smtp_server, from_email, to_email):
        self.smtp_server = smtp_server
        self.from_email = from_email
        self.to_email = to_email
    
    def send_alert(self, subject, message):
        msg = MIMEText(message)
        msg['Subject'] = subject
        msg['From'] = self.from_email
        msg['To'] = self.to_email
        
        with smtplib.SMTP(self.smtp_server) as server:
            server.send_message(msg)
    
    def check_and_alert(self, metrics):
        if metrics['total_errors'] > 10:
            self.send_alert(
                'Production Alert',
                f"High error count: {metrics['total_errors']}"
            )
```

## Tips for Extensions

1. **Keep it modular**: Create separate files for new features
2. **Follow existing patterns**: Match the coding style
3. **Update config.json**: Make features configurable
4. **Add tests**: Create test cases for new functionality
5. **Document**: Add comments and update README
6. **API first**: Expose features via REST API
7. **UI last**: Add dashboard elements after backend works

## Common Extension Points

- **PLC Logic**: Add rungs in `_create_ladder_logic()`
- **Telemetry**: Extend `VehicleTelemetry` dataclass
- **Visualization**: Modify `OmniverseTwin` methods
- **Metrics**: Add calculations in `get_metrics()`
- **Tests**: Add test cases in `create_test_suite()`
- **API**: Add routes in `app.py`
- **UI**: Modify `index.html` and JavaScript

Happy extending! 🚀
