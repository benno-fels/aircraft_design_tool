
import numpy as np


def calc_wings_aero_main(ac_geo):

    wings_aero_dict = {}

    wing_names = ["wing", "htp", "vtp"]

    for wing_name in wing_names:
        wing_geo = ac_geo[wing_name]

        if wing_name == "wing":
            flap_def = {
                "te_flap": wing_geo["te_flap"],
                "le_flap": wing_geo["le_flap"],
                "share_flap": .8,
                "cl_max_base": 1.5,
            }
        else:
            flap_def = {
                "te_flap": "plain",
                "le_flap": "none",
                "share_flap": 1.,    
                "cl_max_base": 1.,            
            }
        if wing_name == "vtp":
            flap_def["cl_max_base"] = .8
            
        wing_aero = calc_wing_aero(wing_geo, flap_def)
        wings_aero_dict[wing_name] = wing_aero

    main_wing_geo = ac_geo["wing"]
    htp_geo = ac_geo["htp"]
    cl_a_main = wings_aero_dict["wing"]["cl_alpha"]

    downwash_grad  = calc_downwash_grad(main_wing_geo, htp_geo, cl_a_main) 
    wings_aero_dict["htp"]["downwash_grad"] = downwash_grad

    return wings_aero_dict






def calc_wing_aero(wing_geo, flap_def):

    cl_alpha = calc_cl_alpha(wing_geo)

    cl_max_base = calc_cl_max_base(wing_geo, flap_def["cl_max_base"])
    delta_cl_slat, delta_cl_flap = calc_delta_cl_flaps(wing_geo, flap_def)
    cm_clean, delta_cm_flaps = calc_cm_wing(wing_geo, delta_cl_flap)

    return {
        "cl_alpha": cl_alpha,

        "cl_max_clean": cl_max_base,
        "cl_max_fe"   : delta_cl_flap + delta_cl_slat + cl_max_base,

        "cm_clean" : cm_clean,
        "cm_fe"    : cm_clean + delta_cm_flaps,
    }




def calc_cl_alpha(wing_geo):
    """
    Computes lift slope gradient of aerodynamic surface according to:
    Daniel P. Raymer: Aircraft Design: A Conceptual Approach

    """
    cl_alpha_2d=2*np.pi
    
    aspect_ratio = wing_geo["AR"]
    swept = wing_geo["sweep"]
    rel_w_fus = wing_geo["w_fus"] /\
                wing_geo["b"] 
    mach = 0.3   
    
    if mach >= 1.2:
        beta = np.sqrt(mach**2 - 1)
        cl_alpha = 4 / beta
        
    elif mach <= 0.85:
        beta_2 = 1 - mach**2
        eta = cl_alpha_2d / (2*np.pi / np.sqrt(beta_2))
        
        cl_alpha = 2 * np.pi * aspect_ratio / \
                  (2 + np.sqrt( \
                   4 + aspect_ratio**2 * beta_2 / eta**2 * \
                  (1 + np.tan(swept)**2 / beta_2)))
        cl_alpha = cl_alpha * (1 - rel_w_fus) * 1.07 * (1 + rel_w_fus)**2
    else:
        cl_alpha_085 = calc_cl_alpha(
            aspect_ratio, swept, mach=0.85, cl_alpha_2d=cl_alpha_2d)
        cl_alpha_120 = calc_cl_alpha(
            aspect_ratio, swept, mach=1.2,cl_alpha_2d=cl_alpha_2d)
        cl_alpha = cl_alpha_085 + \
            (cl_alpha_120 - cl_alpha_085) * (mach - 0.85) / (1.2 - 0.85)
        
    return cl_alpha



def calc_delta_cl_flaps(wing_geo, flap_def):
    
    le_sweep = wing_geo["sweep"]
    te_sweep = wing_geo["sweep"]
    
    exp_area_ratio  = wing_geo["S_exp"] / wing_geo["S_ref"]
    share_flap = flap_def["share_flap"]
    
    flap_type_dict = {"plain": .8, "split": .9, 
                      "1_slot": 1.3, "2_solt": 1.6,
                      "1_fowler": 1.6, "2_fowler": 1.9, "3_fowler": 2.2,
                      "slat": .4, "none": 0,}
    
    delta_cl_slat = flap_type_dict[flap_def["le_flap"]] * .9
    delta_cl_slat *= exp_area_ratio * np.cos(le_sweep)
        
    
    delta_cl_flap = flap_type_dict[flap_def["te_flap"]] * .9
    delta_cl_flap *= exp_area_ratio * np.cos(te_sweep) * share_flap
                    
    return delta_cl_slat, delta_cl_flap


def calc_cl_max_base(wing_geo, cl_max_base):

    return np.cos(wing_geo["sweep"]) * cl_max_base * .9



def calc_cm_wing(wing_geo, delta_cl):

    cm_airfoil = -.1
    
    a_r = wing_geo["AR"]
    swept = wing_geo["sweep"]
    
    cm_fact =  a_r * np.cos(swept)**2 / (a_r + 2* np.cos(swept))
    
    cm_clean = cm_airfoil * cm_fact
    delta_cm_flaps = delta_cl * cm_fact * (.25 - .44)
    
    return cm_clean, delta_cm_flaps



def calc_downwash_grad(wing_geo, htp_geo, cl_alpha_wing):
    
    c_wing = wing_geo["MAC"]
    AR = wing_geo["AR"]
    tapper = wing_geo["taper"]
    b_wing = wing_geo["b"]

    x_wing = wing_geo["coordinates"]["MAC"][0]
    z_wing = wing_geo["coordinates"]["MAC"][2]

    x_htp = htp_geo["coordinates"]["MAC"][0]
    z_htp = htp_geo["coordinates"]["MAC"][2]

    z_h = abs(z_htp-z_wing)
    l_h = x_htp - x_wing
    
    if l_h > 0:
        
        downwash_grad = \
            np.deg2rad(21) * cl_alpha_wing / AR**.725 * \
            (c_wing / l_h) ** .25 * \
            (10 - 3 * tapper) / 7 * \
            (1 - z_h / b_wing)              
            
    else:
            
        downwash_grad = -\
            (0.3 * AR**0.3 - .33) * \
            (-l_h / c_wing) ** -(1.04 + 6 * AR**-1.7)
        
    return downwash_grad