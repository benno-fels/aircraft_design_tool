
import numpy as np



def induced_drag_main(ac_def, ac_geo, cd_0_dict):

    oswald = calc_e_wing(ac_def, ac_geo)
    k_visc = calc_k_visc(cd_0_dict)

    AR = ac_geo["wing"]["AR"]

    k_ind = k_visc + 1 / (3.141 * oswald * AR)

    return {
        "e": oswald,
        "k_visc": k_visc,
        "k_ind": k_ind
    }


def calc_e_wing(ac_def, ac_geo):
        
    #
    # read input
    #
    wing_geo = ac_geo["wing"]
    fus_geo  = ac_geo["fus"]
    eng_geo  = ac_geo["eng"]["geo"]

    a_r = wing_geo["AR"]
    tapper = wing_geo["taper"]
    sweep = wing_geo["sweep"]
    span = wing_geo["b"]
    cov_span = wing_geo["w_fus"]
    
    w_fus = fus_geo["w"]
    h_fus = fus_geo["h"]
    
    h_rel_winglet = 0
        
    #
    # get engine data
    #
    d_eng = eng_geo["d_nacc_fan"]
    n_eng = 2 * len(ac_def["eng"]["wing_eng"])
    #   
    # calc oswald factor
    #
    
    d_fus_aero =  np.sqrt(min(h_fus, w_fus, cov_span)**2 + n_eng * d_eng**2)
        
    delta_l = tapper + .357 - .45*np.exp(-0.0375 * np.rad2deg(sweep))
    
    f_l = .0524 * delta_l**4 - .1500 * delta_l**3 \
         +.1659 * delta_l**2 - .0706 * delta_l**1 + .0119
        
    oswald = 1 / (1+ f_l * a_r) * (1 - 2 * (d_fus_aero/span)**2)
    oswald *= (1 + 2/2.5 * h_rel_winglet)**2
    
    return oswald 


def calc_k_visc(cd_0_dict):

    cd_0_wing = cd_0_dict["drag_info"]["wing"]["cd"]

    return cd_0_wing


