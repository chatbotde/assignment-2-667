import sys
import numpy as np
import matplotlib.pyplot as plt
import Main_rotor as mr
import Tail_rotor as tr
import isa
import TurboTech as trb
import dynamics as dyn

#vehicle dynamic constants
Xmr = dyn.Xmr
Xtr = dyn.Xtr
Zmr = dyn.Zmr
Ztr = dyn.Ztr

ipl = 10 #%installed power loss

f = dyn.f

## 

def p_trim_fwd(V,W,rho,a_s):
    # initializing values of pilot inputs, th_1s, th_1c are bein fixed, as multiple trim settings are possible #

    th_1s = 2
    th_1c = 2
    th_0 = 5
    th_0t = 1

    # calculating main rotor and tail rotor forces and moments
    Tx, Ty, Tz, Q = mr.params(th_1c,th_1s,th_0,th_0t,rho,a_s,V,f,W)
    T_tr, Q_tr = tr.params(th_0t, rho, a_s)

    # iteratively solving for tail rotor torque by changing th_o_t, th_o, coming to a trim value
    T_req = Q/Xtr
    err = W - Tz
    er = T_req - T_tr
    while (np.abs(Ty-T_tr)>10 or np.abs(err)>1 or np.abs(er)>0.1):
        kp = 0.002
        Tx, Ty, Tz, Q = mr.params(th_1c,th_1s,th_0,th_0t,rho,a_s,V,f,W)
        err = W - Tz
        while (np.abs(err)>1):
            th_0 = th_0 + err*kp
            Tx, Ty, Tz, Q = mr.params(th_1c,th_1s,th_0,th_0t,rho,a_s,V,f,W)
            err = W - Tz
        T_req = Q/Xtr
        kp = 0.02
        T_tr, Q_tr = tr.params(th_0t, rho, a_s)
        er = T_req - T_tr 
        while (np.abs(er)>0.1):
            th_0t = th_0t + kp*er
            T_tr, Q_tr = tr.params(th_0t, rho, a_s)
            er = T_req - T_tr
        #print(Tx,Ty,Tz,T_tr,err,er)

    # general power equation    
    p = (1+ipl/100)*((Q*mr.rpm + Q_tr*tr.rpm)*np.pi/30)
    if(th_0>16) :
        print('!!!Blade Stall!!!')
    return p


# calculating range and endurance for the flight conditions
def fwd_flight(m_dry, m_fuel, V, alt):
    temp, press, rho, a_s = isa.atmosphere_conditions(alt)
    m_cal = m_dry + m_fuel/2
    p_req = p_trim_fwd(V,9.81*m_cal,rho,a_s)/1000
    max_pow, sfc = trb.params(alt)
    if(p_req>max_pow):
        print('---Not Enough Power---')
        print(p_req-max_pow,' kW')
        sys.exit()
    fc = p_req*sfc/3600
    end = m_fuel/fc
    rng = end*V
    return end, rng

for i in range(10,50):
    end,rng = fwd_flight(150, 50, i, 2000)
    print(end, rng, i)