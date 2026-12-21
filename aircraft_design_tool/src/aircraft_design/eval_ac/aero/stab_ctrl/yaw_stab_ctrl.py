

def yaw_stab_ctrl_main(ac_geo, wings_aero, x_np):

    fus_geo = ac_geo["fus"]
    main_wing_geo = ac_geo["wing"]
    vtp_geo = ac_geo["vtp"]
    
    vtp_aero = wings_aero["vtp"]
    
    cn_beta = calc_yaw_stab(main_wing_geo, fus_geo, 
                            vtp_geo, vtp_aero,
                            x_np)
    
    ctrl_vol = calc_vtp_moment(vtp_geo, vtp_aero, x_np)
    
    return {
        "cn_beta": cn_beta,
        "vtp_ctrl_vol": ctrl_vol,
        }




def calc_cn_fus(fus_geo, cg):
    
    h_fus  = fus_geo["h"]
    w_fus  = fus_geo["w"]
    l_f    = fus_geo["l"]
    S_side = (l_f - (fus_geo["l_nose"] + fus_geo["l_tail"])/2) * h_fus
    
    h_1 = h_fus
    h_2 = h_fus
    h_fus_max = h_fus
    
    b_1 = w_fus
    b_2 = w_fus    
    
    k_b = .3 * cg / l_f + \
        .75 * h_fus_max / l_f  - .105        
        
    c_n = -k_b * S_side * l_f * \
        (h_1/h_2)**.5 * (b_2/b_1)**(1/3)
    
    return c_n



def calc_cn_vtp(vtp_geo, vtp_aero, cg):
    
    l_v = vtp_geo["coord"]["MAC"][0] - cg
    cl_alpha = vtp_aero["cl_alpha"]    
    S_ref = vtp_geo["S_ref"]
    
    return l_v * cl_alpha * S_ref



def calc_yaw_stab(main_wing_geo, fus_geo, 
                  vtp_geo, vtp_aero,
                  cg):
            
    S_ref  = main_wing_geo["S_ref"]
    b_wing = main_wing_geo["b"]
    
    cn_fus = calc_cn_fus(fus_geo, cg)
    cn_vtp = calc_cn_vtp(vtp_geo, vtp_aero, cg)
    
    cn_beta = (cn_fus + cn_vtp) / S_ref / b_wing
    
    return cn_beta
    
    

def calc_vtp_moment(vtp_geo, vtp_aero, cg):
    
    l_v = vtp_geo["coord"]["MAC"][0] - cg
    S_vtp = vtp_geo["S_ref"]
    cl_vtp = vtp_aero["cl_max_fe"] - vtp_aero["cl_max_clean"]
    
    control_vol = cl_vtp * S_vtp * l_v
    
    return control_vol

