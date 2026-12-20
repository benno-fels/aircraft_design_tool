
import eval_ac.geo.fuselage as fuselage
import eval_ac.geo.wing as wing_py
import eval_ac.geo.eng_geo as eng_geo_py
import eval_ac.geo.gear as gear_py
import eval_ac.geo.capacity as capacity_py


def arrange_aircraft(ac_def):

    ac_geo = arrange_fus_wings(ac_def)
    ac_geo = arrange_eng(ac_def, ac_geo)
    ac_geo = arrange_gear(ac_def, ac_geo)

    capacity_dict = capacity_py.capacity_main(ac_def, ac_geo)
    ac_geo["capacity"] = capacity_dict

    return ac_geo



def arrange_fus_wings(ac_def):

    #
    # fuselage
    #

    x_wing = calc_x_wing(ac_def)

    fus_dict = fuselage.calc_fus_main(ac_def["fus"])

    #
    # wing
    #

    if ac_def["wing"]["config"] == "low":
        z_wing = fus_dict["decks"]["lower"]["z"] + fus_dict["decks"]["lower"]["h"] /2
    else:
        z_wing = fus_dict["h"]

    wing_dict = wing_py.calc_wing_geo(ac_def["wing"], False, fus_dict["w"], x_wing, z_wing)

    #
    # tail
    #

    x_vtp = fus_dict["l"] - fus_dict["h"] * 1.5
    z_vtp = fus_dict["h"] * 3/4

    vtp_dict = wing_py.calc_wing_geo(ac_def["vtp"], True, 0, x_vtp, z_vtp)

    if ac_def["htp"]["config"] == "T_tail":
        x_htp = vtp_dict["coordinates"]["tip"][0]
        z_htp = vtp_dict["coordinates"]["tip"][2]
        w_f_htp = 0
    else:
        x_htp = x_vtp
        z_htp = z_vtp
        w_f_htp = fus_dict["w"]/2

    htp_dict = wing_py.calc_wing_geo(ac_def["htp"], False, w_f_htp,
                                      x_htp, z_htp)

    ac_geo = {
        "fus": fus_dict,
        "wing": wing_dict,
        "htp": htp_dict,
        "vtp": vtp_dict,
    }

    return ac_geo


def arrange_eng(ac_def, ac_geo):

    eng_geo_dict = eng_geo_py.calc_eng_geo(ac_def["eng"])

    #
    # wing engines
    #
    wing_geo_dict = ac_geo["wing"]
    eng_pos_wing  = ac_def["eng"]["wing_eng"]
    
    l_core = eng_geo_dict["l_nacc_core"]
    d_fan  = eng_geo_dict["d_fan"]
    d_core = eng_geo_dict["d_nacc_core"]
        
    wing_coord = wing_geo_dict["coordinates"]
    x_base = wing_coord["root"][0]
    y_base = wing_coord["root"][1]
    z_base = wing_coord["root"][2]
    x_tip = wing_coord["tip"][0]
    y_tip = wing_coord["tip"][1]
    z_tip = wing_coord["tip"][2]
    
    delta_x = -l_core/2
    eng_pos_list = []
    eng_type = "turbofan"
    
    for rel_span in eng_pos_wing:
        
        x_eng = x_base + (x_tip - x_base) * rel_span + delta_x
        y_eng = y_base + (y_tip - y_base) * rel_span
        z_eng = z_base + (z_tip - z_base) * rel_span
        
        if eng_type in ("turboprop", "propfan"): 
            z_eng += -d_core/2
        else:
            z_eng += -d_fan/2                
        
        eng_pos_list.append([x_eng, +y_eng, z_eng])
        eng_pos_list.append([x_eng, -y_eng, z_eng])
    #
    # fuselage engines
    #
    n_eng_fus = ac_def["eng"]["fus_eng"]
    
    w_fus = ac_geo["fus"]["w"]
    h_fus = ac_geo["fus"]["h"]
    l_fus = ac_geo["fus"]["l"]

    z_eng = h_fus * .6
    
    x_eng_side = l_fus - 2.5 * h_fus
    x_eng_tip  = l_fus - .75 * l_core
    
    eng_pos_def_fus = [] 
    
    if n_eng_fus % 2 == 1:
        eng_pos_def_fus.append({
            "x": x_eng_tip,
            "n": 1
            })
        
        n_side = n_eng_fus - 1
        eng_pos_def_fus.append({
            "x": x_eng_side,
            "n": n_side
            })
        
    else:
        n_side = n_eng_fus - 1
        eng_pos_def_fus.append({
            "x": x_eng_side,
            "n": n_side
            })
    
    for elem in eng_pos_def_fus:
        
        x_eng = elem["x"]
        n_eng = elem["n"]
        
        if n_eng == 1:           
            eng_pos_list.append([x_eng, 0, h_fus*.75])                
            
        else:                            
            for i in range(int(n_eng/2)):                
                y_eng = w_fus /2 + i*d_fan * 1.25 + d_fan/2                
                eng_pos_list.append([x_eng, +y_eng, z_eng])              
                eng_pos_list.append([x_eng, -y_eng, z_eng])
                
    #
    # return output
    #
    ac_geo["eng"] = {
        "geo": eng_geo_dict,
        "pos": {
            "xyz": eng_pos_list,
            "wing": eng_pos_wing,
            "fus": n_eng_fus
        }
    }

    return ac_geo


def arrange_gear(ac_def, ac_geo):

    gear_dict = gear_py.calc_eng_geo(ac_def, ac_geo)

    ac_geo["gear"] = gear_dict

    return ac_geo





def calc_x_wing(ac_def):

    n_eng_tail = ac_def["eng"]["fus_eng"]
    n_eng_tot = 2 * len(ac_def["eng"]["wing_eng"]) + n_eng_tail

    l_fus = ac_def["fus"]["l"]
    x_wing_mac = l_fus * (0.45 + 0.2 * n_eng_tail / n_eng_tot)
    x_wing_root = x_wing_mac - wing_py.calc_x_root(ac_def["wing"])

    return x_wing_root