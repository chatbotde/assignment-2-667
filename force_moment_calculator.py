#!/usr/bin/env python3
"""
Force and Moment Calculator for Helicopter Analysis
Calculates FX, FY, FZ, MX, MY, MZ for all pilot inputs
"""

import numpy as np
import Main_rotor as mr
import Tail_rotor as tr
import isa
import math

class ForceMomentCalculator:
    def __init__(self):
        # Component positions relative to CG (in meters)
        self.components = {
            'main_rotor': {'x': 0.0, 'y': 0.0, 'z': 2.5},
            'tail_rotor': {'x': -4.0, 'y': 0.0, 'z': 2.0},
            'pusher_prop': {'x': 5.0, 'y': 0.0, 'z': 1.0},
            'wing': {'x': 0.0, 'y': 0.0, 'z': -0.5},
            'h_stab': {'x': -3.0, 'y': 0.0, 'z': -1.0},
            'v_stab': {'x': -3.0, 'y': 0.0, 'z': 1.0}
        }
        
        # Aerodynamic coefficients for fixed surfaces
        self.aero_coeffs = {
            'wing': {'CL_alpha': 0.1, 'CD_0': 0.02, 'area': 21.6},
            'h_stab': {'CL_alpha': 0.05, 'CD_0': 0.01, 'area': 2.0},
            'v_stab': {'CL_alpha': 0.05, 'CD_0': 0.01, 'area': 1.5}
        }
        
        # Mass properties
        self.mass = 7000  # kg
        self.Ixx = 15000  # kg*m^2
        self.Iyy = 25000  # kg*m^2
        self.Izz = 20000  # kg*m^2
        
    def calculate_forces_moments(self, th_0, th_1s, th_1c, th_0t, 
                                altitude=2000, V=55.56, rho=None, a_s=None):
        """
        Calculate all forces and moments for given pilot inputs
        
        Parameters:
        th_0: Main rotor collective pitch (degrees)
        th_1s: Lateral cyclic pitch (degrees)
        th_1c: Longitudinal cyclic pitch (degrees)
        th_0t: Tail rotor collective pitch (degrees)
        altitude: Flight altitude (m)
        V: Forward velocity (m/s) - 55.56 m/s = 200 km/h
        """
        
        # Get atmospheric conditions if not provided
        if rho is None or a_s is None:
            T, P, rho, a_s = isa.atmosphere_conditions(altitude)
        
        # Weight
        W = self.mass * 9.81
        
        # Fuselage drag (simplified)
        f = 0.5  # Fuselage drag area
        
        try:
            # Calculate main rotor forces and moments
            Tx, Ty, Tz, Q_mr = mr.params(th_1c, th_1s, th_0, th_0t, rho, a_s, V, f, W)
            
            # Calculate tail rotor forces and moments
            T_tr, Q_tr = tr.params(th_0t, rho, a_s)
        except Exception as e:
            # If there's an error in calculation, use simplified values
            print(f"Warning: Error in rotor calculations: {e}")
            Tx, Ty, Tz, Q_mr = 0, 0, W, 0  # Simple hover condition
            T_tr, Q_tr = 0, 0
        
        # Calculate fixed surface forces (wing, stabilizers)
        wing_force, h_stab_force, v_stab_force = self._calculate_fixed_surface_forces(
            V, rho, altitude)
        
        # Calculate total forces in body-fixed coordinate system
        # X: Forward, Y: Right, Z: Down
        FX = Tx - 0.5 * rho * V**2 * f + wing_force[0] + h_stab_force[0] + v_stab_force[0]
        FY = Ty - T_tr + wing_force[1] + h_stab_force[1] + v_stab_force[1]
        FZ = Tz - W + wing_force[2] + h_stab_force[2] + v_stab_force[2]
        
        # Calculate moments about CG
        # Mx: Roll moment (+ve right wing down)
        # My: Pitch moment (+ve nose up)
        # Mz: Yaw moment (+ve nose right)
        
        # Main rotor moments
        Mx_mr = Ty * self.components['main_rotor']['z'] - Tz * self.components['main_rotor']['y']
        My_mr = Tz * self.components['main_rotor']['x'] - Tx * self.components['main_rotor']['z']
        Mz_mr = Tx * self.components['main_rotor']['y'] - Ty * self.components['main_rotor']['x']
        
        # Tail rotor moments
        Mx_tr = -T_tr * self.components['tail_rotor']['z']
        My_tr = T_tr * self.components['tail_rotor']['x']
        Mz_tr = -T_tr * self.components['tail_rotor']['y']  # Yawing moment
        
        # Fixed surface moments
        Mx_wing = wing_force[2] * self.components['wing']['y'] - wing_force[1] * self.components['wing']['z']
        My_wing = wing_force[0] * self.components['wing']['z'] - wing_force[2] * self.components['wing']['x']
        Mz_wing = wing_force[1] * self.components['wing']['x'] - wing_force[0] * self.components['wing']['y']
        
        Mx_hstab = h_stab_force[2] * self.components['h_stab']['y'] - h_stab_force[1] * self.components['h_stab']['z']
        My_hstab = h_stab_force[0] * self.components['h_stab']['z'] - h_stab_force[2] * self.components['h_stab']['x']
        Mz_hstab = h_stab_force[1] * self.components['h_stab']['x'] - h_stab_force[0] * self.components['h_stab']['y']
        
        Mx_vstab = v_stab_force[2] * self.components['v_stab']['y'] - v_stab_force[1] * self.components['v_stab']['z']
        My_vstab = v_stab_force[0] * self.components['v_stab']['z'] - v_stab_force[2] * self.components['v_stab']['x']
        Mz_vstab = v_stab_force[1] * self.components['v_stab']['x'] - v_stab_force[0] * self.components['v_stab']['y']
        
        # Total moments
        MX = Mx_mr + Mx_tr + Mx_wing + Mx_hstab + Mx_vstab
        MY = My_mr + My_tr + My_wing + My_hstab + My_vstab
        MZ = Mz_mr + Mz_tr + Mz_wing + Mz_hstab + Mz_vstab + Q_mr - Q_tr
        
        return {
            'FX': FX, 'FY': FY, 'FZ': FZ,
            'MX': MX, 'MY': MY, 'MZ': MZ,
            'components': {
                'main_rotor': {'FX': Tx, 'FY': Ty, 'FZ': Tz, 'Q': Q_mr},
                'tail_rotor': {'F': T_tr, 'Q': Q_tr},
                'wing': wing_force,
                'h_stab': h_stab_force,
                'v_stab': v_stab_force
            }
        }
    
    def _calculate_fixed_surface_forces(self, V, rho, altitude):
        """
        Calculate forces on fixed surfaces (wing, horizontal stabilizer, vertical stabilizer)
        """
        # Simplified angle of attack for wing (assume level flight)
        alpha_wing = 2.0 * np.pi / 180  # 2 degrees
        
        # Horizontal stabilizer angle of attack (depends on aircraft pitch)
        alpha_hstab = 0.0 * np.pi / 180  # Assume level
        
        # Vertical stabilizer angle of attack (depends on sideslip)
        alpha_vstab = 0.0 * np.pi / 180  # Assume no sideslip
        
        # Wing forces
        CL_wing = self.aero_coeffs['wing']['CL_alpha'] * alpha_wing
        CD_wing = self.aero_coeffs['wing']['CD_0'] + self.aero_coeffs['wing']['CL_alpha']**2 * alpha_wing**2 / (np.pi * 0.8)  # Simplified
        q = 0.5 * rho * V**2
        L_wing = q * self.aero_coeffs['wing']['area'] * CL_wing
        D_wing = q * self.aero_coeffs['wing']['area'] * CD_wing
        
        # Assume wing generates lift upward (negative Z) and some drag (negative X)
        wing_force = [-D_wing, 0.0, -L_wing]
        
        # Horizontal stabilizer forces
        CL_hstab = self.aero_coeffs['h_stab']['CL_alpha'] * alpha_hstab
        CD_hstab = self.aero_coeffs['h_stab']['CD_0'] + self.aero_coeffs['h_stab']['CL_alpha']**2 * alpha_hstab**2 / (np.pi * 0.8)
        L_hstab = q * self.aero_coeffs['h_stab']['area'] * CL_hstab
        D_hstab = q * self.aero_coeffs['h_stab']['area'] * CD_hstab
        
        # Assume horizontal stabilizer generates some downforce (positive Z) and drag (negative X)
        h_stab_force = [-D_hstab, 0.0, -L_hstab]
        
        # Vertical stabilizer forces
        CL_vstab = self.aero_coeffs['v_stab']['CL_alpha'] * alpha_vstab
        CD_vstab = self.aero_coeffs['v_stab']['CD_0'] + self.aero_coeffs['v_stab']['CL_alpha']**2 * alpha_vstab**2 / (np.pi * 0.8)
        L_vstab = q * self.aero_coeffs['v_stab']['area'] * CL_vstab
        D_vstab = q * self.aero_coeffs['v_stab']['area'] * CD_vstab
        
        # Assume vertical stabilizer generates side force (Y) and drag (negative X)
        v_stab_force = [-D_vstab, L_vstab, 0.0]
        
        return wing_force, h_stab_force, v_stab_force
    
    def calculate_pilot_input_sensitivity(self, input_type='collective', 
                                         range_min=-5, range_max=15, num_points=20):
        """
        Calculate how forces and moments vary with a specific pilot input
        
        Parameters:
        input_type: 'collective', 'lateral', 'longitudinal', or 'tail'
        range_min, range_max: Range of input variation (degrees)
        num_points: Number of points to calculate
        """
        
        # Base trim values for 200 km/h at 2000 m
        base_values = {
            'th_0': 5.2,    # Collective pitch
            'th_1s': 2.1,   # Lateral cyclic
            'th_1c': 1.8,   # Longitudinal cyclic
            'th_0t': 3.5    # Tail rotor collective
        }
        
        # Create range of input values
        input_values = np.linspace(range_min, range_max, num_points)
        
        # Store results
        results = {
            'input_values': input_values,
            'FX': [], 'FY': [], 'FZ': [],
            'MX': [], 'MY': [], 'MZ': []
        }
        
        # Calculate forces and moments for each input value
        for val in input_values:
            # Update the specific input
            params = base_values.copy()
            if input_type == 'collective':
                params['th_0'] = val
            elif input_type == 'lateral':
                params['th_1s'] = val
            elif input_type == 'longitudinal':
                params['th_1c'] = val
            elif input_type == 'tail':
                params['th_0t'] = val
            
            # Calculate forces and moments
            fm = self.calculate_forces_moments(
                params['th_0'], params['th_1s'], params['th_1c'], params['th_0t'])
            
            # Store results
            results['FX'].append(fm['FX'])
            results['FY'].append(fm['FY'])
            results['FZ'].append(fm['FZ'])
            results['MX'].append(fm['MX'])
            results['MY'].append(fm['MY'])
            results['MZ'].append(fm['MZ'])
        
        return results

def main():
    """Main function to demonstrate force and moment calculations"""
    calc = ForceMomentCalculator()
    
    # Calculate forces and moments for trim condition
    print("Force and Moment Analysis for Compound Helicopter")
    print("=" * 50)
    
    # Trim condition: 200 km/h (55.56 m/s) at 2000 m altitude
    fm = calc.calculate_forces_moments(th_0=5.2, th_1s=2.1, th_1c=1.8, th_0t=3.5,
                                      altitude=2000, V=55.56)
    
    print(f"Trim Condition Analysis (200 km/h at 2000 m AMSL)")
    print(f"Main Rotor Collective (θ₀): 5.2°")
    print(f"Lateral Cyclic (θ₁s): 2.1°")
    print(f"Longitudinal Cyclic (θ₁c): 1.8°")
    print(f"Tail Rotor Collective (θ₀t): 3.5°")
    print()
    
    print("Total Forces (N):")
    print(f"  FX (Forward): {fm['FX']:.1f}")
    print(f"  FY (Right): {fm['FY']:.1f}")
    print(f"  FZ (Down): {fm['FZ']:.1f}")
    print()
    
    print("Total Moments (N·m):")
    print(f"  MX (Roll): {fm['MX']:.1f}")
    print(f"  MY (Pitch): {fm['MY']:.1f}")
    print(f"  MZ (Yaw): {fm['MZ']:.1f}")
    print()
    
    # Calculate sensitivity to collective pitch
    print("Pilot Input Sensitivity Analysis")
    print("=" * 35)
    
    sensitivity = calc.calculate_pilot_input_sensitivity('collective', 0, 10, 11)
    print("Collective Pitch Sensitivity (0° to 10°):")
    print(f"Input (°)  FX(N)     FY(N)     FZ(N)     MX(N·m)   MY(N·m)   MZ(N·m)")
    for i in range(len(sensitivity['input_values'])):
        print(f"{sensitivity['input_values'][i]:6.1f}   "
              f"{sensitivity['FX'][i]:8.1f}  "
              f"{sensitivity['FY'][i]:8.1f}  "
              f"{sensitivity['FZ'][i]:8.1f}  "
              f"{sensitivity['MX'][i]:8.1f}  "
              f"{sensitivity['MY'][i]:8.1f}  "
              f"{sensitivity['MZ'][i]:8.1f}")

if __name__ == "__main__":
    main()