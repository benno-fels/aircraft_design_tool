
# -*- coding: utf-8 -*-
"""
Created on Sat Jul 25 22:34:17 2026

@author: Benno Fels
"""

import numpy as np





def calc_friction_drag_main(aircraft_geo, wings_aero, mtow,
                            flow_data):
    #
    # read input
    #
    
    fus_geo = aircraft_geo["fus"]
    eng_geo = aircraft_geo["eng"]["geo"]
    n_eng  = len(aircraft_geo["eng"]["pos"])
    
    wing_geo = aircraft_geo["wing"]
    htp_geo  = aircraft_geo["htp"]
    vtp_geo  = aircraft_geo["vtp"]
    
    ref_area = wing_geo["areas"]["ref"]

    
    #
    # calc clean drag
    #
    
    fus_drag_dict = calc_fus_drag(fus_geo, flow_data, ref_area)
    
    wing_drag_dict = calc_wing_drag(
            wing_geo, flow_data, ref_area)
    
    htp_drag_dict = calc_wing_drag(
            htp_geo, flow_data, ref_area)
    
    vtp_drag_dict = calc_wing_drag(
            vtp_geo, flow_data, ref_area)
    
    engine_drag_dict = calc_eng_drag(eng_geo, n_eng, flow_data, ref_area)
    
    #
    # calc add drag
    #
    
    flap_drag_dict_wing = calc_flap_drag(wing_geo, ref_area)
    flap_drag_dict_htp  = calc_flap_drag(htp_geo, ref_area)
    
    gear_drag_dict = calc_gear_drag(mtow, ref_area)
    failed_eng_drag_dict = calc_failed_eng(eng_geo, ref_area)
    
    #
    # total drag
    #
    
    cd_fus  = fus_drag_dict["cd"]
    cd_wing = wing_drag_dict["cd"]
    cd_htp  = htp_drag_dict["cd"]
    cd_vtp  = vtp_drag_dict["cd"]
    cd_eng  = engine_drag_dict["cd"]
    
    cd_gear = gear_drag_dict["cd"]
    cd_flaps_wing = flap_drag_dict_wing["cd"]
    cd_failed_eng = failed_eng_drag_dict["cd"]
    
    cd_0  = cd_fus + cd_wing + cd_htp + cd_vtp + cd_eng
    cd_0 += cd_flaps_wing + cd_gear + cd_failed_eng
     
    out_dict = {
        "cd_0": cd_0,
        "drag_info": {
            "fus": fus_drag_dict,
            "wing": wing_drag_dict,
            "htp": htp_drag_dict,
            "vtp": vtp_drag_dict,
            "eng": engine_drag_dict,
            },
        
        "gear": cd_gear,
        "wing_flaps": cd_flaps_wing,
        "failed_eng": cd_failed_eng,
        }

    return out_dict




def calc_re_cf(flow_data, lenght, 
               roughness=.00635e-3, rel_laminar=0):
    
    #
    # re number
    #    
    speed = flow_data["v"]
    viscosity = flow_data["visc"]
    
    mach = flow_data["Ma"]
    reynolds_no = speed * lenght / viscosity
    
    #
    # calc c_f
    #
    if rel_laminar > 0.001:
        c_f_lam = 1.328 / np.sqrt(reynolds_no)
    
    
    if lenght is not None:
        if mach > 0.9:
            factor = 44.62 * mach ** 1.16
        else:
            factor = 38.21
        re_cut_off = factor * (lenght/roughness) ** 1.053
    
        reynolds_no = min(re_cut_off, reynolds_no)

    
    c_f_turb = 0.455 / ((np.log10(reynolds_no)) ** 2.58 \
               * (1 + 0.144 * mach ** 2) ** 0.65)
        
    if rel_laminar > 0.001:
        c_f = c_f_lam * rel_laminar + c_f_turb * (1-rel_laminar)
    else:
        c_f = c_f_turb
        
    return reynolds_no, c_f




def calc_fus_drag(fus_geo, flow_data, ref_area):
    
    l_fus = fus_geo["geo"]["l"]
    h_fus = fus_geo["geo"]["h"]
    w_fus = fus_geo["geo"]["w"]
    front_area = fus_geo["vol_area"]["S_front"]
    wett_area  = fus_geo["vol_area"]["S_wett"]
    
    re_number, c_f = calc_re_cf(flow_data, l_fus)
        
    l_d_ratio = l_fus / (np.sqrt(4/np.pi * front_area))
    l_d_ratio_simple = l_fus / min([h_fus, w_fus])
    
    l_d_ratio = min(l_d_ratio_simple * 1.5, l_d_ratio)
    
    form_factor = 1 + 60 / l_d_ratio ** 3 + l_d_ratio / 400
    
    drag_area = wett_area * c_f * form_factor
    
    return {
        "re": re_number,
        "c_f": c_f,
        "ff": form_factor,
        "cd": drag_area / ref_area,
        }




def calc_wing_drag(wing_geo, flow_data, ref_area,
                   method="raymer1993"):
    
    mac = wing_geo["lenghts"]["MAC"]    
    t_c_ratio = wing_geo["base_geo"]["t_c"]
    sweep = wing_geo["sweep"]["25"]
    wett_area = wing_geo["areas"]["wett"]
    
    mach = flow_data["Ma"]
    
    x_t_ratio = .4
    
    re_number, c_f = calc_re_cf(flow_data, mac)
    
    #
    # form and interference factor
    #

    form_factor = (1 + 0.6/x_t_ratio *t_c_ratio + 100 * t_c_ratio ** 4) * \
        (1.34 * mach ** 0.18 * np.cos(sweep) ** 0.28)
    
    wing_config = ""
    if wing_config == "tail_tip":
        inter_factor = 1.05
    elif wing_config == "T-tail":
        inter_factor = 1.03
    else:
        inter_factor = 1
        
    drag_area = wett_area * c_f * form_factor
    
    return {
        "re": re_number,
        "c_f": c_f,
        "ff": form_factor,
        "if": inter_factor,  
        "cd": drag_area / ref_area,     
        }




def calc_eng_drag(eng_geo, n_eng, flow_data, ref_area,):
    
    S_wett = eng_geo["areas"]["S_wett"]
    l_eng = eng_geo["l_core"] + eng_geo["l_bypass"] / 2
    d_eng = eng_geo["d_fan_outer"]
    
    re, c_f = calc_re_cf(flow_data, l_eng)
    
    form_f = 1 + 0.35 / (l_eng / d_eng)
    inter_f = 1.3
        
    drag_area = S_wett * form_f * inter_f * c_f * n_eng
    
    return {
        "re": re,
        "c_f": c_f,
        "ff": form_f,
        "if": inter_f,     
        "cd": drag_area / ref_area,  
        }



def calc_failed_eng(eng_geo, ref_area):
    
    d_fan = eng_geo["d_fan"]
    
    drag_area = 0.3 * 3.141/4 * d_fan**2
        
    return {
        "cd": drag_area / ref_area,
        }


def calc_flap_drag(wing_geo, ref_area):

    rel_deflection = 1
     
    exp_area = wing_geo["S_exp"]
    flap_type = wing_geo["te_flap"]
    slat_type = wing_geo["le_flap"]
    
    if flap_type != "none":
        cd_flap = .040 * rel_deflection
    else:
        cd_flap = 0
        
    if slat_type != "none": 
        cd_slat = .004 * rel_deflection
    else:
        cd_slat = 0
    
    drag_area = (cd_flap + cd_slat) * exp_area
    
    return {
        "cd_rare": cd_flap + cd_slat,
        "cd": drag_area / ref_area,
        }




def calc_gear_drag(mtow, ref_area):
    
    drag_area = .00157 * (.85 * mtow) **.73
    
    return {
        "cd": drag_area / ref_area,
        }












