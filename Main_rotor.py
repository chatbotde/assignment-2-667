import fli_sim_fwd as calc
import numpy as np

n = 2000    # Sections divided blade into
N = 3     # number of blades
mass = 0.8  #mass of a single blade
R = 1.8  # Enter Blades legnth from centre
Rcut = 0.125 # Enter Root chord cut from centre
rc = 0.1    # Enter root chord for rotor (m)
tc = 0.1    # Enter tip chord for rotor (m)
ra = 0         # Enter root angle for rotor (degrees)
ta = 0         # Enter tip angle for rotor (degrees)
k = 0
m = 5.75
a = 0.0113
b = 1.25

rpm = (0.6*330/R)*30/np.pi #rpm fixed at Mtip = 0.6 

def params(th_1c,th_1s,th_0,th_0_t,rho,a_s,V,f,W):
    T, Q, a_tpp, b_1s = calc.avg_f_q(rpm, rho, a_s, n, N, V, R, Rcut, rc, tc, ra, ta, k, m, a, b, f, th_0, th_1c, th_1s, th_0_t, W, mass)
    Tx = T*np.cos(b_1s)*np.sin(a_tpp)
    Tz = T*np.cos(b_1s)*np.cos(a_tpp)
    Ty = T*np.sin(b_1s) 
    return Tx, Ty, Tz, Q


