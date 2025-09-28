import numpy as np

def force_and_moment(a_s, rho, n, N, V, w, R, Rcut, rc, tc, ra, ta, k, m, a, b):
    def rotor(n, N, w, R, Rcut, rc, tc, ra, ta):
        r = np.linspace(Rcut,R,n)
        r[n-1] = R - 0.0001  # ensuring analytical efficiency, and excluding NAN value
        dr=(R-Rcut)/n 
        c = ((tc-rc)/(R-Rcut))*(r-Rcut) + rc # chord array at each point
        ra = ra*np.pi/180
        ta = ta*np.pi/180
        theta = ((ta-ra)/(R-Rcut))*(r-Rcut) + ra
        w = (np.pi*w)/30
        sldty = (N*c)/(np.pi*R)
        return r, dr, c, theta, w, sldty
    def airfoil(k, m, a, b, theta):
        c_d = a + b*(theta**2)
        c_l = m*(theta) + k

        return c_d, c_l
    r, dr, c, theta, w, sldty = rotor(n, N, w, R, Rcut, rc, tc, ra, ta)
    
    # calculating induced velocity
    lmdac= V/(w*R)

    lmbda= np.linspace(0,0,n)

    for i in range (n):
        lmbda[i]=np.sqrt(((sldty[i]*m/16)-(lmdac/2))**2 + sldty[i]*r[i]*(m*theta[i]+k)/(8*R)) - sldty[i]*m/16 + lmdac/2

    # including prandtl tip losses by iterative solving ( note velcity at tips is increasing, which should happen )
    for i in range(n):
        e = 0.5
        f = 0
        F = 1
        while (e>0.001):
            f = 0.5*N*(1 - (r[i]/R))/lmbda[i]
            F = (2/np.pi)*np.arccos(np.exp(-f))
            lmbta2 = np.sqrt(((sldty[i]*m)/(16*F)-lmdac/2)**2+(sldty[i]*r[i]*(m*theta[i]+k))/(8*R*F)) -(sldty[i]*m)/(16*F) + lmdac/2
            e = np.abs(lmbda[i]-lmbta2)
            lmbda[i]=lmbta2  

    # induced velocity ( note its V + v , This includes tip losses ) 
    v_in = w*R*lmbda 

    ## calculating thrust and torque
    
    Up = v_in # perpendicular velocity
    Ut = w*r  # tangential velocity

    # adjusting c_l, c_d with the downwash angles
    phi=np.arctan(Up/Ut)  # downwash angle
    c_d, c_l = airfoil(k, m, a, b, theta-phi)

    # adjusting c_l, c_d for compressibility effects
    M = np.sqrt(Ut**2+Up**2) / a_s # defining mach number

    c_l = c_l/np.sqrt(1-M**2)  
    c_d = c_d/np.sqrt(1-M**2)

    # calculating sectional thrust
    dT_brute = 0.5 * rho * (Ut**2 + Up**2) * c * (c_l * np.cos(phi) - c_d * np.sin(phi)) * dr
    
    # calculating net thrust ( cyclic integration )
    T_brute=0

    for i in range(n):
        T_brute=T_brute+dT_brute[i]

    T_brute = N*T_brute 


    # calculating sectional torque
    dQ_brute=r*0.5*rho*(Ut**2+Up**2)*c*(c_d*np.cos(phi)+c_l*np.sin(phi))*dr

    # calculating net torque ( cyclic integration )
    Q_brute=0
    for i in range(n):
        Q_brute = Q_brute + dQ_brute[i]

    Q_brute = N*Q_brute

    return T_brute, Q_brute





    