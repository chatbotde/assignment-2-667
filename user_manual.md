# Helicopter Flight Simulator - User Manual

## Overview

This manual provides instructions for using the Helicopter Flight Simulator, a Python-based tool for analyzing compound helicopter performance and mission planning. The simulator includes both team-developed components and individual design refinements.

## System Requirements

- Python 3.7 or higher
- Required Python packages:
  - numpy
  - matplotlib
  - tkinter
  - jupyter (for notebook interface)

## Project Structure

```
Ass2/
├── Main.ipynb                 # Main notebook for mission planning
├── GUI.py                     # Graphical user interface
├── Main_rotor.py              # Main rotor calculations
├── Tail_rotor.py              # Tail rotor calculations
├── TurboTech.py               # Engine specifications
├── dynamics.py                # Vehicle dynamics
├── fli_sim.py                 # Hover/climb flight simulation
├── fli_sim_fwd.py             # Forward flight simulation
├── isa.py                     # Atmospheric model
├── mission_planner.py         # Mission planning algorithms
├── indivisual-design/         # Individual design components
│   ├── design_requirment.py
│   ├── rotor_designer.py
│   ├── main_rotor_analysis.py
│   ├── performance_analysis.py
│   └── compound_helicopter_design.json
├── README.md                  # Project overview
├── report.md                  # Detailed project report
└── user_manual.md             # This document
```

## Installation

1. Ensure Python 3.7+ is installed on your system
2. Install required packages:
   ```
   pip install numpy matplotlib
   ```

## Running the Simulator

### Option 1: Graphical User Interface (Recommended)

To launch the GUI simulator:

```bash
python GUI.py
```

The GUI provides real-time visualization of forces and moments as you adjust control inputs:

1. **Control Inputs**:
   - θ1s (Lateral Cyclic): Controls lateral movement
   - θ1c (Longitudinal Cyclic): Controls forward/backward movement
   - θ0r (Main Rotor Collective): Controls vertical lift
   - θ0t (Tail Rotor Collective): Controls yaw (rotation around vertical axis)

2. **Features**:
   - Real-time plotting of forces (Fx, Fy, Fz) and moments (Mx, My, Mz)
   - Interactive sliders for adjusting control inputs
   - Reset button to clear plots and return to default values
   - Validation to prevent physically impossible control combinations

### Option 2: Jupyter Notebook Interface

To use the notebook interface:

1. Start Jupyter Notebook:
   ```bash
   jupyter notebook
   ```

2. Open and run `Main.ipynb`

3. Modify rotor parameters as needed:
   - Main rotor blade geometry (chord, twist, radius)
   - Tail rotor parameters
   - Vehicle dynamics constants
   - Flight conditions (altitude, velocity, weight)

### Option 3: Command Line Execution

To run specific modules directly:

```bash
python mission_planner.py
```

This will execute the mission planner with default parameters and display range/endurance calculations.

## Using the Mission Planner

The mission planner calculates fuel requirements and feasibility for various mission profiles:

1. **Mission Segments**:
   - Takeoff
   - Climb
   - Cruise
   - Loiter
   - Landing

2. **Key Parameters**:
   - Altitude (meters)
   - Velocity (m/s)
   - Fuel capacity (kg)
   - Vehicle weight (kg)

3. **Outputs**:
   - Maximum range and endurance
   - Fuel consumption rates
   - Mission feasibility warnings

## Individual Design Analysis

The individual design components are located in the `indivisual-design/` directory:

### Running Individual Analysis

1. Execute the performance analysis:
   ```bash
   python indivisual-design/performance_analysis.py
   ```

2. Review the compound helicopter design:
   ```bash
   python indivisual-design/rotor_designer.py
   ```

### Key Individual Components

1. **Rotor Designer** (`rotor_designer.py`):
   - Main rotor optimization for hover and low-speed flight
   - Tail rotor design for anti-torque control
   - Pusher propeller for high-speed cruise
   - Wing design for rotor unloading

2. **Performance Analyzer** (`performance_analysis.py`):
   - Main rotor performance at various conditions
   - Hover mission analysis
   - Endurance and range calculations

3. **Design Requirements** (`design_requirment.py`):
   - Validation of design against requirements
   - Warning generation for extreme parameters

## Understanding the Physics Models

### Flight Modes

1. **Hover Flight** (`fli_sim.py`):
   - Momentum theory with Glauert model
   - Prandtl-Glauert tip loss corrections
   - Compressibility effects

2. **Forward Flight** (`fli_sim_fwd.py`):
   - Non-uniform inflow modeling
   - Azimuthal variations in inflow
   - Reverse flow considerations

### Atmospheric Model

The International Standard Atmosphere (ISA) model (`isa.py`) provides:
- Temperature variations with altitude
- Pressure and density calculations
- Speed of sound at different altitudes

### Control Systems

The simulator uses the following control conventions:
- Main rotor moving anti-clockwise when viewed from above
- Right-handed coordinate system with Z-axis pointing downward
- Collective pitch controls overall lift
- Cyclic pitch controls tilt of the rotor disk

## Troubleshooting

### Common Issues

1. **"Module not found" errors**:
   - Ensure all Python files are in the same directory
   - Check that Python can find the modules

2. **GUI not responding**:
   - Check that tkinter is properly installed
   - Restart the application

3. **Physically impossible results**:
   - Verify control input combinations
   - Check that θ1c + θ1s < θ0r

### Error Messages

- **"Blade Stall"**: Collective pitch too high for current conditions
- **"Not Enough Power"**: Engine cannot produce required power
- **"Invalid Input"**: Control inputs outside acceptable ranges

## Customization

### Modifying Rotor Parameters

To change rotor characteristics, modify the parameters in:
- `Main_rotor.py` for main rotor
- `Tail_rotor.py` for tail rotor

Key parameters include:
- Blade geometry (chord, twist)
- Number of blades
- Radius
- Airfoil coefficients

### Adjusting Flight Conditions

Flight conditions can be modified in:
- `dynamics.py` for vehicle characteristics
- `Main.ipynb` for interactive adjustments

Parameters include:
- Vehicle weight
- Flight altitude
- Forward velocity
- Atmospheric conditions

## Data Files

### JSON Design Files

`compound_helicopter_design.json` contains:
- Complete rotor specifications
- Wing parameters
- Mass breakdown
- Performance data

### CSV Data

`Turbotech.csv` contains:
- Engine performance data
- Specific fuel consumption
- Power availability at altitude

## Validation and Verification

The simulator has been validated against:
- Momentum theory predictions
- Published helicopter performance data
- Experimental results from literature

## Limitations

1. Flight envelope limited to 10-100 m/s forward speeds
2. Stall angle limited to 16° for all airfoils
3. Fuselage aerodynamics simplified as flat plate drag
4. Ground effect not modeled
5. Dynamic stall effects not included

## Extending the Simulator

To add new features:

1. **New Flight Modes**:
   - Extend `fli_sim.py` or `fli_sim_fwd.py`
   - Add new modules for specialized flight conditions

2. **Additional Components**:
   - Create new modules following existing patterns
   - Integrate with dynamics calculations

3. **Enhanced Visualization**:
   - Extend GUI with new plots
   - Add 3D visualization capabilities

## Support

For issues with the simulator, check:
1. This user manual
2. The project README.md file
3. The detailed report.md document

## Version Information

Current version: Assignment 2
Developed as part of HAL helicopter division internship program