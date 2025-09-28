import Main_rotor as mr
import Tail_rotor as tr
import isa 

Xmr = 0.5
Xtr = 3.2
Zmr = 1
Ztr = 0.5

f = 0.5
W = 2000
alt = 1000
V = 10

def vd(th_1s, th_1c, th_0r, th_0t):
    temp, press, rho, a_s = isa.atmosphere_conditions(alt)
    T_tr, Q_tr = tr.params(th_0t, rho, a_s)
    Tx, Ty, Tz, Q_mr = mr.params(th_1c,th_1s,th_0r,th_0t,rho,a_s,V,f,W)
    Fx = Tx-(0.5*(V**2)*rho*f)
    Fy = -T_tr + Ty
    Fz = -Tz + W
    Qx = Ztr*T_tr - Ty*Zmr
    Qy = -Q_tr - Xmr*Tz - Zmr*Tx
    Qz = -Q_mr + Xtr*T_tr - Xmr*Ty
    return Fx,Fy,Fz,Qx,Qy,Qz

