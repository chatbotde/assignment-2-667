# Helicopter Flight Simulator - Compound Helicopter Design

## Project Overview

This project involves the development of a futuristic compound helicopter and mission planner. The project is divided into team and individual components, with the team focusing on advancing the performance estimator tool and mission planner, while individual members refine rotor designs for forward flight performance.

### Team Goals
1. Advance the performance estimator tool to handle other modes of flight, accounting for main rotor and tail rotor effects
2. Develop the mission planner to estimate helicopter's performance in forward flight with head/tail wind

### Individual Goals
1. Refine the design of the rotors using the updated tools for other flight modes
2. Optimize rotor designs for better forward flight performance

## Project Structure

```
Ass2/
├── Main.ipynb                 # Main notebook for running mission planner
├── GUI.py                     # Graphical user interface for simulator
├── Main_rotor.py              # Main rotor calculations
├── Tail_rotor.py              # Tail rotor calculations
├── TurboTech.py               # Engine specifications
├── dynamics.py                # Vehicle dynamics calculations
├── fli_sim.py                 # Flight simulation for hover/climb
├── fli_sim_fwd.py             # Flight simulation for forward flight
├── isa.py                     # International Standard Atmosphere model
├── mission_planner.py         # Mission planning and fuel calculations
├── indivisual-design/         # Individual design components
│   ├── design_requirment.py   # Design requirements module
│   ├── rotor_designer.py      # Rotor design module
│   ├── main_rotor_analysis.py # Main rotor analysis
│   ├── performance_analysis.py # Performance analysis
│   └── compound_helicopter_design.json # Compound helicopter design specs
```

## Requirements

### Compound Helicopter Specifications
- Max takeoff altitude: 3500 m (with all passengers and full fuel tank)
- Desired top speed: 400 km/h
- Service ceiling: 5000 m
- Range: 500 km
- Payload: 2 pilots + 8 passengers (70 kg/person)

### Performance Requirements
1. Model a helicopter with main rotor, tail rotor, fuselage, skid, horizontal stabilizer, and vertical stabilizer
2. Accommodate changes in helicopter design parameters
3. Account for pilot inputs, flight conditions, and atmospheric conditions
4. Serve as backend for mission planner tool and helicopter design

## Team Components

### Performance Estimator Tool
The performance estimator computes instantaneous forces and moments (FX, FY, FZ, MX, MY, MZ) about all axes for given pilot inputs and flight conditions.

#### Features:
- Main rotor and tail rotor modeling
- Flexible design parameter accommodation
- Pilot input handling (collective pitch, cyclic pitch, tail rotor collective)
- Flight condition modeling (hover, climb, forward flight)
- Atmospheric condition modeling (temperature, pressure, density variations)

### Mission Planner Tool
Calculates fuel requirements for mission profiles and provides warnings for impossible missions.

#### Features:
- Fuel calculation for takeoff, climb, cruise, loiter, cruise, and landing
- Reserve fuel accounting
- Mission feasibility warnings (insufficient fuel, engine power, blade stall)
- Head/tail wind accounting for cruise segments
- Payload loading/unloading during missions

## Individual Components

### Rotor Design
The individual design focuses on optimizing rotor performance for forward flight:

#### Main Rotor
- Radius: 8.5 m
- 4 blades
- NACA 0012 modified airfoil
- Chord variation: 0.45 m (root) to 0.25 m (tip)
- 8° linear twist
- Root cutout: 1.0 m

#### Tail Rotor
- Radius: 1.8 m
- 4 blades
- NACA 0012 airfoil
- Chord variation: 0.15 m (root) to 0.10 m (tip)
- No twist
- Root cutout: 0.2 m

#### Pusher Propeller
- Radius: 1.5 m
- 3 blades
- Propeller airfoil
- High twist (25°) for forward thrust
- Root cutout: 0.15 m

#### Wings
- Span: 12.0 m
- Area: 21.6 m²
- NACA 23012 airfoil
- Aspect ratio: 6.67
- 2° incidence angle

### Performance Analysis
The individual performance analysis includes:
- Main rotor performance at hover (sea level and 3500m altitude)
- Forward flight performance at 180 km/h
- Disk loading and tip speed calculations
- Hover mission analysis at various altitudes
- Endurance and range calculations

## Usage Instructions

### Running the Mission Planner
1. Open `Main.ipynb` in Jupyter Notebook
2. Modify parameters as needed for your mission
3. Run all cells to execute the mission planner

### Using the GUI Simulator
1. Execute `GUI.py` to launch the graphical interface
2. Adjust collective and cyclic pitch values using sliders
3. Observe real-time changes in forces and moments

### Key Files and Functions

#### fli_sim_fwd.py
Handles stable forward flight conditions with iterative trim angle calculations.

#### mission_planner.py
Calculates mission parameters including range and endurance for given flight conditions.

#### Performance Analysis (individual-design/)
Contains modules for analyzing rotor performance and optimizing designs for forward flight.

## Flight Physics Modeling

### Forward Flight Inflow Model
The non-uniform main rotor inflow for forward flight is modeled using:
```
λiGlauert = λG(1 + [(4/3)μ/(1.2λG + μ)](r/R)cosψ)
```
Where:
- λG is the total inflow ratio (induced + free stream) using Glauert's method
- λiGlauert is the induced inflow part using Glauert's method

### Reverse Flow Considerations
The model appropriately accounts for reverse flow effects in the rotor disk during forward flight.

## Limitations

1. Flight model limited to speeds between 10-100 m/s (36-360 km/h)
2. Stall angle set at 16° - inputs beyond this may cause simulation failure
3. Fuselage drag effects not fully incorporated in current model

## Future Enhancements

1. Integration of stabilizer effects in dynamics calculations
2. Expansion of flight envelope beyond current limitations
3. Enhanced GUI with 3D visualization
4. Real-time flight data recording and analysis

## References

1. Glauert's momentum theory for rotor analysis
2. International Standard Atmosphere model
3. NACA airfoil data
4. Helicopter performance and design principles

## Acknowledgements

This project was developed as part of HAL's helicopter division internship program, with contributions from team members in designing the compound helicopter and mission planner tools.