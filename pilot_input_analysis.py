#!/usr/bin/env python3
"""
Pilot Input Sensitivity Analysis
Generates plots showing how forces and moments vary with pilot inputs
"""

import numpy as np
import matplotlib.pyplot as plt
import force_moment_calculator as fmc

def analyze_collective_pitch():
    """Analyze sensitivity to collective pitch"""
    calc = fmc.ForceMomentCalculator()
    
    # Range of collective pitch values
    collective_range = np.linspace(0, 10, 11)
    
    # Store results
    FX, FY, FZ = [], [], []
    MX, MY, MZ = [], [], []
    
    print("Analyzing collective pitch sensitivity...")
    for col in collective_range:
        try:
            fm = calc.calculate_forces_moments(th_0=col, th_1s=2.1, th_1c=1.8, th_0t=3.5)
            FX.append(fm['FX'])
            FY.append(fm['FY'])
            FZ.append(fm['FZ'])
            MX.append(fm['MX'])
            MY.append(fm['MY'])
            MZ.append(fm['MZ'])
            print(f"Collective {col:4.1f}°: FX={fm['FX']:8.1f}, FY={fm['FY']:8.1f}, FZ={fm['FZ']:8.1f}")
        except Exception as e:
            print(f"Error at collective {col}°: {e}")
            FX.append(np.nan)
            FY.append(np.nan)
            FZ.append(np.nan)
            MX.append(np.nan)
            MY.append(np.nan)
            MZ.append(np.nan)
    
    return collective_range, FX, FY, FZ, MX, MY, MZ

def analyze_lateral_cyclic():
    """Analyze sensitivity to lateral cyclic pitch"""
    calc = fmc.ForceMomentCalculator()
    
    # Range of lateral cyclic values
    lateral_range = np.linspace(-5, 5, 11)
    
    # Store results
    FX, FY, FZ = [], [], []
    MX, MY, MZ = [], [], []
    
    print("Analyzing lateral cyclic sensitivity...")
    for lat in lateral_range:
        try:
            fm = calc.calculate_forces_moments(th_0=5.2, th_1s=lat, th_1c=1.8, th_0t=3.5)
            FX.append(fm['FX'])
            FY.append(fm['FY'])
            FZ.append(fm['FZ'])
            MX.append(fm['MX'])
            MY.append(fm['MY'])
            MZ.append(fm['MZ'])
            print(f"Lateral {lat:4.1f}°: FX={fm['FX']:8.1f}, FY={fm['FY']:8.1f}, FZ={fm['FZ']:8.1f}")
        except Exception as e:
            print(f"Error at lateral {lat}°: {e}")
            FX.append(np.nan)
            FY.append(np.nan)
            FZ.append(np.nan)
            MX.append(np.nan)
            MY.append(np.nan)
            MZ.append(np.nan)
    
    return lateral_range, FX, FY, FZ, MX, MY, MZ

def analyze_longitudinal_cyclic():
    """Analyze sensitivity to longitudinal cyclic pitch"""
    calc = fmc.ForceMomentCalculator()
    
    # Range of longitudinal cyclic values
    long_range = np.linspace(-5, 5, 11)
    
    # Store results
    FX, FY, FZ = [], [], []
    MX, MY, MZ = [], [], []
    
    print("Analyzing longitudinal cyclic sensitivity...")
    for lon in long_range:
        try:
            fm = calc.calculate_forces_moments(th_0=5.2, th_1s=2.1, th_1c=lon, th_0t=3.5)
            FX.append(fm['FX'])
            FY.append(fm['FY'])
            FZ.append(fm['FZ'])
            MX.append(fm['MX'])
            MY.append(fm['MY'])
            MZ.append(fm['MZ'])
            print(f"Longitudinal {lon:4.1f}°: FX={fm['FX']:8.1f}, FY={fm['FY']:8.1f}, FZ={fm['FZ']:8.1f}")
        except Exception as e:
            print(f"Error at longitudinal {lon}°: {e}")
            FX.append(np.nan)
            FY.append(np.nan)
            FZ.append(np.nan)
            MX.append(np.nan)
            MY.append(np.nan)
            MZ.append(np.nan)
    
    return long_range, FX, FY, FZ, MX, MY, MZ

def analyze_tail_rotor():
    """Analyze sensitivity to tail rotor collective"""
    calc = fmc.ForceMomentCalculator()
    
    # Range of tail rotor collective values
    tail_range = np.linspace(0, 10, 11)
    
    # Store results
    FX, FY, FZ = [], [], []
    MX, MY, MZ = [], [], []
    
    print("Analyzing tail rotor collective sensitivity...")
    for tail in tail_range:
        try:
            fm = calc.calculate_forces_moments(th_0=5.2, th_1s=2.1, th_1c=1.8, th_0t=tail)
            FX.append(fm['FX'])
            FY.append(fm['FY'])
            FZ.append(fm['FZ'])
            MX.append(fm['MX'])
            MY.append(fm['MY'])
            MZ.append(fm['MZ'])
            print(f"Tail {tail:4.1f}°: FX={fm['FX']:8.1f}, FY={fm['FY']:8.1f}, FZ={fm['FZ']:8.1f}")
        except Exception as e:
            print(f"Error at tail {tail}°: {e}")
            FX.append(np.nan)
            FY.append(np.nan)
            FZ.append(np.nan)
            MX.append(np.nan)
            MY.append(np.nan)
            MZ.append(np.nan)
    
    return tail_range, FX, FY, FZ, MX, MY, MZ

def create_plots():
    """Create plots for all pilot input sensitivities"""
    
    # Set up the plot style
    plt.style.use('seaborn-v0_8')
    plt.rcParams['figure.figsize'] = (15, 10)
    
    # Create figure with subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('Pilot Input Sensitivity Analysis', fontsize=16, fontweight='bold')
    
    # 1. Collective Pitch Analysis
    col_range, col_FX, col_FY, col_FZ, col_MX, col_MY, col_MZ = analyze_collective_pitch()
    
    axes[0, 0].plot(col_range, col_FZ, 'b-', marker='o', label='FZ (Vertical Force)', linewidth=2)
    axes[0, 0].plot(col_range, col_FX, 'r-', marker='s', label='FX (Longitudinal Force)', linewidth=2)
    axes[0, 0].plot(col_range, col_FY, 'g-', marker='^', label='FY (Lateral Force)', linewidth=2)
    axes[0, 0].set_xlabel('Collective Pitch (degrees)')
    axes[0, 0].set_ylabel('Force (N)')
    axes[0, 0].set_title('Forces vs Collective Pitch')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # 2. Lateral Cyclic Analysis
    lat_range, lat_FX, lat_FY, lat_FZ, lat_MX, lat_MY, lat_MZ = analyze_lateral_cyclic()
    
    axes[0, 1].plot(lat_range, lat_FY, 'g-', marker='^', label='FY (Lateral Force)', linewidth=2)
    axes[0, 1].plot(lat_range, lat_MX, 'm-', marker='d', label='MX (Roll Moment)', linewidth=2)
    axes[0, 1].set_xlabel('Lateral Cyclic (degrees)')
    axes[0, 1].set_ylabel('Force (N) / Moment (N·m)')
    axes[0, 1].set_title('Lateral Forces and Roll Moment vs Lateral Cyclic')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # 3. Longitudinal Cyclic Analysis
    long_range, long_FX, long_FY, long_FZ, long_MX, long_MY, long_MZ = analyze_longitudinal_cyclic()
    
    axes[1, 0].plot(long_range, long_FX, 'r-', marker='s', label='FX (Longitudinal Force)', linewidth=2)
    axes[1, 0].plot(long_range, long_MY, 'c-', marker='*', label='MY (Pitch Moment)', linewidth=2)
    axes[1, 0].set_xlabel('Longitudinal Cyclic (degrees)')
    axes[1, 0].set_ylabel('Force (N) / Moment (N·m)')
    axes[1, 0].set_title('Longitudinal Forces and Pitch Moment vs Longitudinal Cyclic')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # 4. Tail Rotor Analysis
    tail_range, tail_FX, tail_FY, tail_FZ, tail_MX, tail_MY, tail_MZ = analyze_tail_rotor()
    
    axes[1, 1].plot(tail_range, tail_FY, 'g-', marker='^', label='FY (Lateral Force)', linewidth=2)
    axes[1, 1].plot(tail_range, tail_MZ, 'k-', marker='o', label='MZ (Yaw Moment)', linewidth=2)
    axes[1, 1].set_xlabel('Tail Rotor Collective (degrees)')
    axes[1, 1].set_ylabel('Force (N) / Moment (N·m)')
    axes[1, 1].set_title('Yaw Control vs Tail Rotor Collective')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('pilot_input_sensitivity.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("Plots saved as 'pilot_input_sensitivity.png'")

def main():
    """Main function"""
    print("Pilot Input Sensitivity Analysis for Compound Helicopter")
    print("=" * 55)
    
    create_plots()
    
    print("\nAnalysis complete! Check the generated plot.")

if __name__ == "__main__":
    main()