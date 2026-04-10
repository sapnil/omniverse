# 🔧 Vehicle Flow Troubleshooting Guide

## Quick Diagnosis

Run the debug demo to see what's happening:

```bash
python debug_demo.py
```

This will show you:
- Vehicle positions at each station
- Station states (IDLE, RUNNING, COMPLETED)
- Timers and progress
- Vehicle movement in real-time

## Common Issues & Fixes

### Issue 1: Vehicles Not Entering Station 1

**Symptoms**:
- No vehicles appear at Station 1
- "In Production" stays at 0
- All stations remain IDLE

**Diagnosis**:
```bash
python debug_demo.py
# Watch for: "Station 1: IDLE" but no vehicles appearing
```

**Causes**:
1. Injection probability too low (30% chance per scan)
2. Station 1 not in IDLE state
3. Vehicle already exists at Station 1

**Fix**:
Increase injection rate in `shared/orchestrator.py`:
```python
if random.random() < 0.5:  # Increase from 0.3 to 0.5 (50%)
```

---

### Issue 2: Vehicles Stuck at Station 1

**Symptoms**:
- Vehicles appear at Station 1
- Station 1 shows RUNNING
- Timer increases but never completes
- Vehicles never move to Station 2

**Diagnosis**:
```bash
python debug_demo.py
# Watch for: Station 1 timer reaching 3.0s but state not changing to COMPLETED
```

**Causes**:
1. Cycle time comparison issue
2. State not transitioning to COMPLETED
3. PLC scan cycle not running

**Fix**:
Check PLC ladder logic in `plc_simulator/ladder_logic.py`:
```python
# In running_logic_rung:
if station.timer >= station.cycle_time:
    station.state = StationState.COMPLETED
    station.outputs.station_complete = True
    station.completed_count += 1
```

---

### Issue 3: Vehicles Complete But Don't Move

**Symptoms**:
- Station shows COMPLETED state
- Vehicle stays at completed station
- Next station is IDLE but vehicle doesn't transfer

**Diagnosis**:
```bash
python debug_demo.py
# Watch for: "Station X: COMPLETED - ready to move" but vehicle not moving
```

**Causes**:
1. Orchestrator not detecting COMPLETED state
2. Next station check failing
3. Vehicle tracking dictionary issue

**Fix Applied**:
The orchestrator now properly:
1. Detects COMPLETED state
2. Checks if next station is IDLE and empty
3. Moves vehicle and resets current station
4. Updates next station inputs

---

### Issue 4: Multiple Vehicles at Same Station

**Symptoms**:
- Same station shows multiple vehicle IDs
- "In Production" count higher than actual
- Duplicate vehicles in visualization

**Diagnosis**:
```bash
python debug_demo.py
# Check "Vehicle Map" for duplicate station IDs
```

**Causes**:
1. Vehicle not removed from old station
2. Duplicate tracking in dictionary
3. Visualization not clearing old vehicles

**Fix Applied**:
```python
# In omniverse_twin/digital_twin.py:
def add_vehicle_to_line(self, vehicle_id: str, station_id: int):
    # Remove vehicle if it already exists
    self.vehicles_on_line = [
        v for v in self.vehicles_on_line 
        if v['id'] != vehicle_id
    ]
    # Then add at new station
```

---

### Issue 5: Vehicles Disappear

**Symptoms**:
- Vehicle appears then vanishes
- "In Production" decreases unexpectedly
- Vehicles not reaching final station

**Diagnosis**:
```bash
python debug_demo.py
# Watch for vehicles disappearing from Vehicle Map
```

**Causes**:
1. Premature deletion from tracking dictionary
2. Station reset happening too early
3. Visualization clearing vehicles incorrectly

**Fix Applied**:
Stations now only reset AFTER vehicle is successfully moved or completed.

---

## Step-by-Step Debugging

### Step 1: Verify PLC Logic

```python
# Test individual station
from plc_simulator.ladder_logic import create_assembly_line

plc = create_assembly_line()
station = plc.stations[0]

# Set inputs
station.inputs.part_present = True
station.inputs.cycle_start = True

# Run scan cycles
for i in range(400):  # 4 seconds at 10ms per cycle
    plc.scan_cycle()
    if i % 100 == 0:
        print(f"Time: {i*0.01}s, State: {station.state.name}, Timer: {station.timer:.2f}s")

# Should see: IDLE → RUNNING → COMPLETED
```

### Step 2: Verify Orchestrator Flow

```python
# Test orchestrator
from shared.orchestrator import DigitalTwinOrchestrator

orch = DigitalTwinOrchestrator()
orch.initialize()
orch.start()

import time
for i in range(10):
    time.sleep(1)
    print(f"Vehicles in production: {orch.vehicles_in_production}")
    print(f"Vehicles produced: {orch.total_vehicles_produced}")

orch.stop()
```

### Step 3: Check State Transitions

Add debug logging to `shared/orchestrator.py`:

```python
def _update_stations(self):
    for station in self.plc.stations:
        if station.state == StationState.COMPLETED:
            vehicle_id = self.vehicles_in_production.get(station.station_id)
            print(f"DEBUG: Station {station.station_id} COMPLETED with vehicle {vehicle_id}")
            
            if vehicle_id:
                if station.station_id >= len(self.plc.stations):
                    print(f"DEBUG: Vehicle {vehicle_id} completed entire line")
                else:
                    next_station_id = station.station_id + 1
                    next_station = self.plc.stations[next_station_id - 1]
                    print(f"DEBUG: Next station {next_station_id} state: {next_station.state.name}")
                    
                    if (next_station.state == StationState.IDLE and 
                        next_station_id not in self.vehicles_in_production):
                        print(f"DEBUG: Moving vehicle {vehicle_id} to station {next_station_id}")
```

---

## Expected Behavior

### Normal Flow Timeline

```
T=0.0s:  [VEH1] [ ] [ ] [ ] [ ]  - Vehicle enters Station 1
         RUNN  IDLE IDLE IDLE IDLE

T=1.0s:  [VEH1] [ ] [ ] [ ] [ ]  - Station 1 processing (33%)
         RUNN  IDLE IDLE IDLE IDLE
         Timer: 1.0s

T=2.0s:  [VEH1] [ ] [ ] [ ] [ ]  - Station 1 processing (67%)
         RUNN  IDLE IDLE IDLE IDLE
         Timer: 2.0s

T=3.0s:  [VEH1] [ ] [ ] [ ] [ ]  - Station 1 COMPLETED
         COMP  IDLE IDLE IDLE IDLE
         Timer: 3.0s

T=3.1s:  [ ] [VEH1] [ ] [ ] [ ]  - Vehicle moved to Station 2
         IDLE RUNN  IDLE IDLE IDLE
         Timer: 0.0s

T=3.1s:  [VEH2] [VEH1] [ ] [ ] [ ]  - New vehicle enters Station 1
         RUNN  RUNN  IDLE IDLE IDLE

... continues through all stations ...

T=22.5s: [ ] [ ] [ ] [ ] [ ]  - VEH1 exits, produced++
         IDLE IDLE IDLE IDLE IDLE
```

### Key Metrics

- **Injection Rate**: ~30% per scan cycle = ~3 attempts/second
- **First Vehicle**: Should appear within 1-2 seconds
- **Station 1 Cycle**: 3.0 seconds
- **Station 2 Cycle**: 4.5 seconds
- **Station 3 Cycle**: 5.0 seconds
- **Station 4 Cycle**: 6.0 seconds (bottleneck)
- **Station 5 Cycle**: 4.0 seconds
- **Total Time**: ~22.5 seconds per vehicle
- **Steady State**: 3-5 vehicles in production simultaneously

---

## Verification Checklist

Run through this checklist:

- [ ] Run `python debug_demo.py`
- [ ] Vehicles appear at Station 1 within 2 seconds
- [ ] Station 1 timer reaches 3.0s
- [ ] Station 1 state changes to COMPLETED
- [ ] Vehicle moves to Station 2
- [ ] Station 1 resets to IDLE
- [ ] New vehicle can enter Station 1
- [ ] Vehicles progress through all 5 stations
- [ ] "Vehicles Produced" counter increases
- [ ] No duplicate vehicles at same station
- [ ] Vehicles don't disappear unexpectedly

---

## Manual Testing

### Test 1: Single Vehicle Flow

```bash
# Modify orchestrator.py temporarily:
if random.random() < 1.0:  # 100% injection rate

# Run debug demo
python debug_demo.py

# Expected: Vehicles flow continuously through all stations
```

### Test 2: Slow Motion

```bash
# In web dashboard, set speed to 0.1x
# Watch vehicles move in slow motion
# Verify each state transition
```

### Test 3: Fast Forward

```bash
# In web dashboard, set speed to 5.0x
# Should see rapid vehicle flow
# Check "Vehicles Produced" increases quickly
```

---

## Still Not Working?

### Last Resort Fixes

1. **Clear all state**:
```python
# In orchestrator.__init__:
self.vehicles_in_production.clear()
self.omniverse.vehicles_on_line.clear()
```

2. **Restart from scratch**:
```bash
# Stop server
Ctrl+C

# Clear Python cache
rm -rf __pycache__
rm -rf */__pycache__

# Restart
python web_dashboard/app.py
```

3. **Check for errors**:
```bash
# Look for Python exceptions in terminal
# Check browser console (F12) for JavaScript errors
```

4. **Verify file changes**:
```bash
# Make sure all files were saved
# Check git status if using version control
```

---

## Contact Information

If vehicles still aren't moving after all these fixes:

1. Run `python debug_demo.py` and save the output
2. Check browser console (F12) for errors
3. Verify all file changes were saved
4. Try restarting the Python process

The debug demo will show exactly where vehicles are getting stuck!
