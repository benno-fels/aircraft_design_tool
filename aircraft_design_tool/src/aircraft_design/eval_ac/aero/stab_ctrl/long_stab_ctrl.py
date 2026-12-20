# -*- coding: utf-8 -*-
"""
Created on Sun Jul 19 18:37:23 2026

@author: Benno Fels
"""

import numpy as np


def long_stab_ctrl_main(ac_geo, wings_aero):

    np = calc_neutral_point(ac_geo, wings_aero)
    cl_max_fr, cl_max_fe = calc_cl_max(ac_geo, wings_aero)
    fwd_limit = calc_fwd_ctrl_point(ac_geo, wings_aero)

    return {
        "np": np,
        "cl_max_clean": cl_max_fr,
        "cl_max_fe"   : cl_max_fe,
        "fwd_ctrl_limit": fwd_limit,
    }


def calc_neutral_point(ac_geo, wings_aero):
    
    main_wing_geo = ac_geo["wing"]
    aux_wing_geo  = ac_geo["htp"]
    
    S_main = main_wing_geo["S_ref"]
    S_aux  =  aux_wing_geo["S_ref"]
    
    x_main = main_wing_geo["coordinates"]["MAC"][0]
    x_aux  =  aux_wing_geo["coordinates"]["MAC"][0]
    
    main_wing_aero = wings_aero["wing"]
    aux_wing_aero  = wings_aero["htp"]

    downwash_grad = aux_wing_aero["downwash_grad"]
    cl_a_main = main_wing_aero["cl_alpha"]
    cl_a_aux  =  aux_wing_aero["cl_alpha"] * (1 - downwash_grad)
    
    l_h = x_aux - x_main
    
    cg = (l_h * S_aux * cl_a_aux) / (cl_a_main * S_main + cl_a_aux * S_aux)
    
    cg += x_main
    
    return cg


def calc_cl_max(ac_geo, wings_aero):

    S_ref_wing = ac_geo["wing"]["S_ref"]
    S_ref_htp  = ac_geo["htp"]["S_ref"]

    cl_max_wing_fr = wings_aero["wing"]["cl_max_clean"]
    cl_max_htp_fr  = wings_aero["htp"]["cl_max_clean"]

    cl_max_wing_fe = wings_aero["wing"]["cl_max_fe"]
    cl_max_htp_fe  = wings_aero["htp"]["cl_max_fe"]

    cl_max_fr = cl_max_wing_fr - S_ref_htp / S_ref_wing * cl_max_htp_fr / 2
    cl_max_fe = cl_max_wing_fe - S_ref_htp / S_ref_wing * cl_max_htp_fe / 2

    return cl_max_fr, cl_max_fe


def calc_fwd_ctrl_point(ac_geo, wings_aero):

    #
    # read input
    #

    S_wing = ac_geo["wing"]["S_ref"]
    S_htp  = ac_geo["htp"]["S_ref"]

    c_wing = ac_geo["wing"]["MAC"]
    c_htp  = ac_geo["htp"]["MAC"]

    x_wing = ac_geo["wing"]["coordinates"]["MAC"][0]
    x_htp  = ac_geo["htp"]["coordinates"]["MAC"][0]
    l_h = x_htp - x_wing

    cl_max_wing_fe = wings_aero["wing"]["cl_max_fe"]
    cl_max_htp_fe  = wings_aero["htp"]["cl_max_fe"]

    cm_wing_fe = wings_aero["wing"]["cm_fe"]
    cm_htp_fe  = wings_aero["htp"]["cm_fe"]

    cl_tail_eff = - cl_max_htp_fe / 2

    #
    # fe
    #

    sum_moments = S_wing * c_wing * cm_wing_fe + S_htp * c_htp * cm_htp_fe 
    x_cg = - sum_moments + S_htp * l_h * cl_tail_eff
    x_cg = x_cg / (cl_max_wing_fe * S_wing + cl_tail_eff * S_htp)
    x_cg += x_wing

    return x_cg




    
  
    


