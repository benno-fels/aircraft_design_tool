# -*- coding: utf-8 -*-
"""
Created on Thu Sep  4 23:08:58 2025

@author: Benno Fels
"""

from in_out.pictures.outside.aux_draw import draw_ellipse


def draw_engines_main(eng_geo_dict, eng_pos_dict):
    
    top_list = []
    side_list = []
    front_list = []

    eng_pos_list = eng_pos_dict["xyz"] 
    
    for coord in eng_pos_list:
         
        one_eng_out = draw_one_eng(eng_geo_dict, coord)
        
        top_list += one_eng_out["top"]
        side_list += one_eng_out["side"]
        front_list += one_eng_out["front"]
    
    out_dict = {
        "top": top_list,
        "side": side_list,
        "front": front_list,
        "label": "engine",
        "color": "darkgreen",
        }    
    return [out_dict,]
    


def draw_one_eng(eng_geo, coord):
    
    eng_type = "turbofan"
    l_core = eng_geo["l_nacc_core"]
    d_core = eng_geo["d_nacc_core"]
    d_spinner = d_core * .3
    
    #
    # draw core
    #
    r_core = d_core/2
    
    x_core_l = [-.25*d_core, 0, 0, d_core,
                2*d_core, l_core, l_core]
    
    r_core_l = [0, d_spinner/2, 0.8*r_core, r_core,
                r_core, .75*r_core, 0]
    
    #
    # draw bypass
    #
    
    if eng_type == "turbofan":
        
        l_bypass = eng_geo["l_nacc_fan"]
        d_bypass = eng_geo["d_nacc_fan"]
        
        x_bypass_l = [-1/3*l_bypass, -1/3*l_bypass, 0, 2/3*l_bypass, 2/3*l_bypass]
        
        r_bypass_l = [0, 0.8*d_bypass/2, d_bypass/2, 0.8*d_bypass/2, 0]
        
    #
    # draw_props    
    #
    
    if eng_type in ("turboprop", "propfan"):
        
        d_fan = eng_geo["d_fan"]
        
        x_prop_1 = [0,0]
        r_prop_1 = [0, d_fan/2]
        
        if eng_type == "propfan":
            
            x_prop_2 = [l_core*.1, l_core*.1]
            r_prop_2 = [0, d_fan/2]
            
    #
    # return eng core
    #
     
    top_list = []
    side_list = []
    front_list = []
    
    top_list_core, side_list_core = \
                aux_draw_eng_side_top(x_core_l, r_core_l, coord)
    
    front_list_core = aux_draw_eng_front([d_spinner, d_core, d_core], coord)
     
    top_list += top_list_core
    side_list += side_list_core
    front_list += front_list_core
    
    #
    # bypass
    #
    
    if eng_type == "turbofan":
        
        d_fan = eng_geo["d_fan"]
    
        top_list_bypass, side_list_bypass = \
                aux_draw_eng_side_top(x_bypass_l, r_bypass_l, coord)
                
        front_list_bypass = aux_draw_eng_front([d_fan, d_bypass], coord)
        
        top_list += top_list_bypass
        side_list += side_list_bypass
        front_list += front_list_bypass
        
    #
    # props
    #
    if eng_type in ("turboprop", "propfan"):
        
        top_list_prop_1, side_list_prop_1 = \
                aux_draw_eng_side_top(x_prop_1, r_prop_1, coord)
                
        front_list_prop_1 = aux_draw_eng_front([d_fan], coord)
        
        top_list += top_list_prop_1
        side_list += side_list_prop_1
        front_list += front_list_prop_1
                        
        if eng_type == "propfan":
            
            top_list_prop_2, side_list_prop_2 = \
                    aux_draw_eng_side_top(x_prop_2, r_prop_2, coord)
                    
            front_list_prop_2 = aux_draw_eng_front([d_fan], coord)
            
            top_list += top_list_prop_2
            side_list += side_list_prop_2
            front_list += front_list_prop_2


    
    return {
        "top": top_list,
        "side": side_list,
        "front": front_list}






def aux_draw_eng_side_top(x_list_in, r_list, eng_coords):
    
    x_eng = eng_coords[0]
    y_eng = eng_coords[1]
    z_eng = eng_coords[2]
    
    z_upper = []
    z_lower = []
    y_left = []
    y_right = []
    x_list = []
    
    for i in range(len(x_list_in)):
        r_in = r_list[i]
        x_in = x_list_in[i]
        
        y_left.append(-r_in + y_eng)
        y_right.append(+r_in + y_eng)
        
        z_upper.append(+r_in + z_eng)
        z_lower.append(-r_in + z_eng)
        
        x_list.append(x_in + x_eng)
        
    side_list = []
    top_list = []
    
    side_list.append({
        "x": x_list,
        "y": z_upper,
        })
    side_list.append({
        "x": x_list,
        "y": z_lower,
        })
        
    top_list.append({
        "x": x_list,
        "y": y_left,
        })
    top_list.append({
        "x": x_list,
        "y": y_right,
        })
    
    return top_list, side_list



def aux_draw_eng_front(d_list, eng_coords):
    
    z_eng = eng_coords[2]
    y_eng = eng_coords[1]
    
    front_list = []
    
    for d_i in d_list:
        
        y_list, z_list = draw_ellipse(d_i, d_i/2, d_i/2,
                                      y_eng, z_eng, 10)
        
        front_list.append({
            "x": y_list,
            "y": z_list,           
            })
        
    return front_list