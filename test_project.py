#!/usr/bin/env python3
"""
Test script to verify all components of the helicopter simulator project
"""

print("Testing Helicopter Flight Simulator Components")
print("=" * 50)

# Test 1: Import main modules
print("1. Testing module imports...")
try:
    import numpy as np
    print("   ✓ NumPy imported successfully")
except ImportError:
    print("   ✗ NumPy import failed")

try:
    import Main_rotor as mr
    print("   ✓ Main_rotor module imported successfully")
except ImportError as e:
    print(f"   ✗ Main_rotor import failed: {e}")

try:
    import Tail_rotor as tr
    print("   ✓ Tail_rotor module imported successfully")
except ImportError as e:
    print(f"   ✗ Tail_rotor import failed: {e}")

try:
    import isa
    print("   ✓ ISA module imported successfully")
except ImportError as e:
    print(f"   ✗ ISA import failed: {e}")

try:
    import dynamics as dyn
    print("   ✓ Dynamics module imported successfully")
except ImportError as e:
    print(f"   ✗ Dynamics import failed: {e}")

# Test 2: Test atmospheric model
print("\n2. Testing atmospheric model...")
try:
    temp, press, rho, a_s = isa.atmosphere_conditions(2000)
    print(f"   ✓ ISA model working - At 2000m: T={temp:.1f}K, P={press:.0f}Pa, ρ={rho:.3f}kg/m³, a={a_s:.1f}m/s")
except Exception as e:
    print(f"   ✗ ISA model failed: {e}")

# Test 3: Test design requirements
print("\n3. Testing design requirements...")
try:
    from indivisual-design.design_requirment import DesignRequirements
    req = DesignRequirements()
    requirements = req.get_requirements()
    print(f"   ✓ Design requirements loaded - Max speed: {requirements['desired_top_speed_kmh']} km/h")
    print(f"   ✓ Payload: {requirements['total_payload_kg']} kg")
except Exception as e:
    print(f"   ✗ Design requirements test failed: {e}")

# Test 4: Test rotor designer
print("\n4. Testing rotor designer...")
try:
    from indivisual-design.rotor_designer import RotorDesigner
    designer = RotorDesigner()
    
    main_rotor = designer.design_main_rotor()
    print(f"   ✓ Main rotor designed - Radius: {main_rotor['radius_m']} m, Blades: {main_rotor['num_blades']}")
    
    tail_rotor = designer.design_tail_rotor()
    print(f"   ✓ Tail rotor designed - Radius: {tail_rotor['radius_m']} m, Blades: {tail_rotor['num_blades']}")
    
    pusher_prop = designer.design_pusher_propeller()
    print(f"   ✓ Pusher propeller designed - Radius: {pusher_prop['radius_m']} m, Blades: {pusher_prop['num_blades']}")
    
    wings = designer.design_wings()
    print(f"   ✓ Wings designed - Span: {wings['span_m']} m, Area: {wings['area_m2']:.1f} m²")
    
except Exception as e:
    print(f"   ✗ Rotor designer test failed: {e}")

print("\n" + "=" * 50)
print("Test completed. Check above for any errors.")