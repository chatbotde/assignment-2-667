import fli_sim as calc
import numpy as np

n = 200    # Sections divided blade into
N = 4     # number of blades
R = 0.5  # Enter Blades legnth from centre
Rcut = 0.005 # Enter Root chord cut from centre
rc = 0.06    # Enter root chord for rotor (m)
tc = 0.06    # Enter tip chord for rotor (m)
ra = 0         # Enter root angle for rotor (degrees)
ta = 0         # Enter tip angle for rotor (degrees)
k = 0
m = 5.75
a = 0.0113
b = 1.25

rpm = (0.6*330/R)*30/np.pi

def params(alpha, rho, a_s):
    T, Q = calc.force_and_moment(a_s, rho, n, N, 0, rpm, R, Rcut, rc, tc, ra + alpha, ta + alpha, k, m, a, b)
    return T, Q