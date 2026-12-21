# -*- coding: utf-8 -*-
"""
Created on Sun Jul  5 22:36:07 2026

@author: Benno Fels
"""

def calc_non_str_main(ac_def, ac_geo, thrust):
    
    #
    # eng
    #
    S_nacc = ac_geo["eng"]["geo"]["S_wett"]
    
    d_fan = ac_geo["eng"]["geo"]["d_fan"]  
    
    eng_mass_dict = calc_eng_mass(d_fan, thrust)
    m_nacc = calc_nacc_mass(S_nacc)
    
    n_eng = ac_def["eng"]["fus_eng"]
    n_eng += 2 * len(ac_def["eng"]["wing_eng"])
    
    #
    # gear
    #
    l_gear = ac_def["gear"]["l"]
    mtow = ac_def["mass"]["mtow"]
    mlw = ac_def["mass"]["mzfw"] * 1.06
    m_gear = calc_m_gear(mtow, mlw, l_gear)
    
    #
    # sys u. furn
    #
    n_pax = ac_geo["capacity"]["n_pax"]
    
    m_sys = calc_sys_mass(mtow)
    m_furn = calc_furn_mass(n_pax)
    
    #
    # create output
    #
    
    out_dict = {
        "gear": m_gear,
        "sys": m_sys,
        "furn": m_furn,
        "nacc": m_nacc * n_eng,
        "eng": eng_mass_dict["inst"] * n_eng
        }
    
    out_dict["eng_i"] = eng_mass_dict
    out_dict["eng_i"]["nacc"] = m_nacc
    eng_tot_i = m_nacc + eng_mass_dict["inst"] + eng_mass_dict["bare"]
    out_dict["eng_i"]["tot"] = eng_tot_i
    
    return out_dict



def calc_eng_mass(d_fan, thrust):
    
    
    w_eng_hoou = thrust / 5.5 / 9.8067
    w_eng_new  = 308 * (thrust / 9806.7)**0.968 * d_fan**.2 / 1.3
    w_eng = (w_eng_hoou + w_eng_new) / 2
    
    w_inst = w_eng * 1.3
    
    return {
        "bare": w_eng,
        "inst": w_inst
        }



def calc_nacc_mass(s_wett):

    cfrp_share = 0
    v_dive = 180
    
    nacelle = .405 * s_wett**1.3 * v_dive**.5
    nacelle *= (1 - .2 * cfrp_share)
    
    return nacelle



def calc_sys_mass(mtow):
    
    m_sys = 0.09 * mtow
    
    return m_sys
    
    

def calc_furn_mass(n_pax):
    
    m_furn = n_pax * 30
    
    return m_furn



def calc_m_gear(mtow, mlw, l_gear):
    
    m_gear = (mtow + mlw) * l_gear**.162 * 0.01869

    return m_gear