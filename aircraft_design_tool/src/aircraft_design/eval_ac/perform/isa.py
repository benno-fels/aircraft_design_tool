# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 21:13:16 2026

@author: Benno Fels
"""
import numpy as np



def calc_flow_data(mach, alt):
    
    flow_data = get_data_from_alt(alt)
    
    flow_data["v"] = flow_data["a"] * mach
    flow_data["q"] = flow_data["rho"]/2 * flow_data["v"]**2
    flow_data["Ma"] = mach
    
    return flow_data



def calc_flow_data_from_v(v, alt):
    
    flow_data = get_data_from_alt(alt)
    mach = v / flow_data["a"]
    
    return calc_flow_data(mach, alt)



def get_data_from_alt(alt):
    
    const = get_constants()
    ref_temp = const["T_0"]
    ref_p = const["p_0"]
    r_air = const["R"]
    g_0 = const["g_0"]
            
    if alt <= 11000:
        t_i = ref_temp - 6.5*alt/1000
        p_i = ref_p * (1 - .0065 / ref_temp * alt)**5.2561
    elif 11000 < alt <= 20000:
        t_11 = 216.65
        t_i = 216.65
        p_i = 22632 * np.exp(-g_0 /r_air /t_11 * (alt-11000))
    elif 20000 <= alt < 32000:
        t_i = 216.65 + .001 * (alt - 20000)
        p_i = 5474 * (1 + .001 / 216.65 * (alt - 20000))**5.2561
    else:
        t_32 = 273.15 - 44.5
        t_i = 273.15 - 44.5
        p_i = 868 * np.exp(-g_0 /r_air /t_32 * (alt-32000))
        
        
    rho_i = p_i / r_air / t_i
    visc_i = 2.791e-7 * t_i**.7355
    a_i = (1.4 * r_air * t_i)**.5    

    return {
        "T": t_i,
        "p": p_i,
        "rho": rho_i,
        "a": a_i,
        "visc": visc_i,
        }



def get_constants():
    
    return {
        "T_0": 288.15,
        "p_0": 101325,
        "g_0": 9.806,
        "R": 287.05
        }





