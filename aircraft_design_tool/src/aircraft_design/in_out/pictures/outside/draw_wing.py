
# -*- coding: utf-8 -*-
"""
Created on Wed Mar 19 20:44:20 2025

@author: Benno Fels
"""
from copy import deepcopy as cp


def draw_wing_main(wing_dict, htp_dict, vtp_dict):
    
    wing_dicts_list = [wing_dict, htp_dict, vtp_dict]
    wing_names_list = ["wing", "htp", "vtp"]
       
    out_list = []
    
    for i in range(3):
        
        wing_name = wing_names_list[i]
        wing_dict = wing_dicts_list[i]

        is_vtp = wing_dict["is_vtp"]
        
        points_top_x, points_top_y     = draw_top(wing_dict)
        points_side_x, points_side_z   = draw_side(wing_dict)
        points_front_y, points_front_z = draw_front(wing_dict)
        aero_surf_list = draw_flt_ctrls(wing_dict, wing_name)

        top_list = [
            {
                "x": points_top_x, "y":points_top_y
            },
        ]
        side_list = [
            {
                "x": points_side_x, "y":points_side_z
            },
        ]
        front_list = [
            {
                "x": points_front_y, "y":points_front_z
            },
        ]

        if not is_vtp:
            
            top_list += aero_surf_list
        else:
            side_list += aero_surf_list
        
        out_list.append(
            {
            "top": top_list,
            "side": side_list,
            "front": front_list,
            "color": "red",
            "label": "wing",
            }
        )
    
    return out_list


def rearange_output(input_dict):
    
    front_list = []
    side_list = []
    top_list = []
    
    for wing_name, wing_dict in input_dict.items():
        
        front_dict = {
            "y": wing_dict["front"]["y"],
            "z": wing_dict["front"]["z"],
            "label": wing_name + "_wing",
            "color": "blue"
            }
        
        side_dict = {
            "x": wing_dict["side"]["x"],
            "z": wing_dict["side"]["z"],
            "label": wing_name + "_wing",
            "color": "blue"
            }
        
        
        top_dict = {
            "x": wing_dict["top"]["x"],
            "y": wing_dict["top"]["y"],
            "label": wing_name + "_wing",
            "color": "blue"
            }
        
        front_list.append(front_dict)
        side_list.append(side_dict)
        top_list.append(top_dict)
        
        if wing_name == "vtp":
            rudder_dict = {
                "x": wing_dict["ctrl_surf"]["rudder"]["x"],
                "z": wing_dict["ctrl_surf"]["rudder"]["z"],
                "label": "rudder",
                "color": "green",
                }
            side_list.append(rudder_dict)
            
        else:
            slat_dict = {
                "x": wing_dict["ctrl_surf"]["slat"]["x"],
                "y": wing_dict["ctrl_surf"]["slat"]["y"],
                "label": "slat",
                "color": "green",
                }
            flap_dict = {
                "x": wing_dict["ctrl_surf"]["flap"]["x"],
                "y": wing_dict["ctrl_surf"]["flap"]["y"],
                "label": "flap",
                "color": "green",
                }
            elevator_dict = {
                "x": wing_dict["ctrl_surf"]["elevator"]["x"],
                "y": wing_dict["ctrl_surf"]["elevator"]["y"],
                "label": "elevator",
                "color": "green",
                }
            aileron_dict = {
                "x": wing_dict["ctrl_surf"]["aileron"]["x"],
                "y": wing_dict["ctrl_surf"]["aileron"]["y"],
                "label": "aileron",
                "color": "green",
                }
            top_list += [slat_dict, flap_dict, elevator_dict, aileron_dict]
            
            slat_dict_l = mirror_ctrl_surf(slat_dict)
            flap_dict_l = mirror_ctrl_surf(flap_dict)
            elevator_dict_l = mirror_ctrl_surf(elevator_dict)
            aileron_dict_l = mirror_ctrl_surf(aileron_dict)
            
            top_list += [slat_dict_l, flap_dict_l, elevator_dict_l, aileron_dict_l]
             
    out_dict = {
        "front": front_list,
        "top": top_list,
        "side": side_list,
        }
    
    return out_dict



def draw_front(wing_dict):
    
    is_vtp = wing_dict["is_vtp"]
    coordinates_dict = wing_dict["coordinates"]
    
    z_root = coordinates_dict["root"][2]
    y_root = coordinates_dict["root"][1]
    c_root = wing_dict["c_r"]
    z_tip = coordinates_dict["tip"][2]
    y_tip = coordinates_dict["tip"][1]
    c_tip = wing_dict["c_t"]
    
    t_c = wing_dict["t_c"]
    t_root = c_root * t_c
    t_tip  = c_tip  * t_c
    
    
    y_list = []
    z_list = []
    
    if not is_vtp:
        
        y_list.append(y_root)
        y_list.append(y_tip)
        y_list.append(y_tip)
        y_list.append(y_root)        
        
        y_list.append(-y_tip)
        y_list.append(-y_tip)
        y_list.append(y_root)   
        
        z_list.append(z_root - t_root/2)
        z_list.append(z_tip - t_tip/2)
        z_list.append(z_tip + t_tip/2)
        z_list.append(z_root + t_root/2)
                
        z_list.append(z_tip + t_tip/2)
        z_list.append(z_tip - t_tip/2)
        z_list.append(z_root - t_root/2)        
    
    else:
        
        y_list.append(y_root - t_root/2)
        y_list.append(y_tip - t_tip/2)
        y_list.append(y_tip + t_tip/2)
        y_list.append(y_root + t_root/2)
        
        z_list.append(z_root)
        z_list.append(z_tip)
        z_list.append(z_tip)
        z_list.append(z_root)
        
    return y_list, z_list
        
        

def draw_side(wing_dict):
    
    is_vtp = wing_dict["is_vtp"]
    coordinates_dict = wing_dict["coordinates"]

        
    x_root = coordinates_dict["root"][0]
    z_root = coordinates_dict["root"][2]
    c_root = wing_dict["c_r"]
    x_tip = coordinates_dict["tip"][0]
    z_tip = coordinates_dict["tip"][2]
    c_tip = wing_dict["c_t"]
    
    x_list = []
    z_list = []
    
    if not is_vtp:
        
        t_c = wing_dict["t_c"]
        
        x_list, z_list = aux_draw_side(x_root, z_root, c_root,
                                       x_tip, z_tip, c_tip,
                                       t_c)
        
    else:
        
        x_list, z_list = aux_draw_top(x_root, z_root, c_root, 
                                      x_tip, z_tip, c_tip, 
                                      is_vtp)
    
    return x_list, z_list



def draw_top(wing_dict):
    
    is_vtp = wing_dict["is_vtp"]
    coordinates_dict = wing_dict["coordinates"]
        
    x_root = coordinates_dict["root"][0]
    y_root = coordinates_dict["root"][1]
    c_root = wing_dict["c_r"]
    x_tip = coordinates_dict["tip"][0]
    y_tip = coordinates_dict["tip"][1]
    c_tip = wing_dict["c_t"]
        
    if not is_vtp:
        
        x_list, y_list = aux_draw_top(x_root, y_root, c_root, 
                                      x_tip, y_tip, c_tip,
                                      is_vtp)
    
    else:
        
        t_c = wing_dict["t_c"]
        
        x_list, y_list = aux_draw_side(x_root, y_root, c_root,
                                       x_tip, y_tip, c_tip,
                                       t_c)
        
    return x_list, y_list



def draw_flt_ctrls(wing_dict, wing_name):
    
    is_vtp = wing_dict["is_vtp"]
    coord_dict = wing_dict["coordinates"]
    
    c_t = wing_dict["c_t"]
    c_r = wing_dict["c_r"]
    w_fus = wing_dict["w_fus"]
    
    front_spar_pos = 0.2
    rear_spar_pos  = 0.7
    
    out_list = []
    
    if not is_vtp:
        
        x_root = coord_dict["root"][0]
        y_root = coord_dict["root"][1]
        
        x_tip = coord_dict["tip"][0]
        y_tip = coord_dict["tip"][1]
         
        if wing_name == "wing":

            share_slat = 0.97 - wing_dict["w_fus"] / wing_dict["b"]

            flap_start = wing_dict["w_fus"] / wing_dict["b"]
            flap_end = 0.79

            aileron_start = 0.81
            aileron_end = 0.98
        
            slat_coord = draw_slat_aux(front_spar_pos,
                                    x_root, y_root, x_tip, y_tip,
                                    c_r, c_t,
                                    share_slat)
            
            flap_coord = draw_te_flap_aux(rear_spar_pos,
                                        x_root, y_root,
                                        x_tip, y_tip,
                                        c_r, c_t,
                                        flap_start, flap_end)
            
            aileron_coord = draw_te_flap_aux(rear_spar_pos,
                                        x_root, y_root,
                                        x_tip, y_tip,
                                        c_r, c_t,
                                        aileron_start, aileron_end)

            out_list += [
                {
                    "x": slat_coord[0],
                    "y": slat_coord[1]
                },
                {
                    "x": flap_coord[0],
                    "y": flap_coord[1]
                },
                {
                    "x": aileron_coord[0],
                    "y": aileron_coord[1]
                },
            ]

        if wing_name == "htp":
            elevator_start = wing_dict["w_fus"] / wing_dict["b"]
            elevator_end = 1

            elevator_coord = draw_te_flap_aux(rear_spar_pos,
                                                x_root, y_root,
                                                x_tip, y_tip,
                                                c_r, c_t,
                                                elevator_start, elevator_end)
        
            out_list += [
                {
                    "x": elevator_coord[0],
                    "y": elevator_coord[1]
                },

            ]

        out_list += mirror_ctrl_surf(out_list)
    
    else:
        
        x_fus = coord_dict["root"][0]
        z_fus = coord_dict["root"][2]
        
        x_tip = coord_dict["tip"][0]
        z_tip = coord_dict["tip"][2]
        
        rel_span_start = 0
        rel_span_end = 1       
        
        rudder_coord = draw_te_flap_aux(rear_spar_pos,
                                        x_fus, z_fus,
                                        x_tip, z_tip,
                                        c_r, c_t,
                                        rel_span_start, rel_span_end)
        
        out_list += [
            {
                "x": rudder_coord[0],
                "y": rudder_coord[1]
            },
        ]
            
    return out_list



def draw_airfoil(chord, t_c_ratio,
                 x_c4, y_c4):
    
    thickness = chord * t_c_ratio
    
    non_dim_c = [0, .05, .20, .50, .80, 1,
                    .80, .50, .20, .05, 0]
    
    non_dim_t = [0,  .25,  .5,  .5,  .25, 0,
                    -.25, -.5, -.5, -.25, 0]
    
    x_list = []
    y_list = []
    
    for i in range(11):
        
        x_list.append(
            (non_dim_c[i] - .25) * chord + x_c4
            )
        y_list.append(
            (non_dim_t[i] - .25) * thickness + y_c4
            )       
    
    return x_list, y_list



def aux_draw_top(x_root, y_root, c_root,
                 x_tip,  y_tip,  c_tip,
                 is_vtp):
    
    x_list = []
    y_list = []
    
    x_list.append(x_root - c_root/4)
    x_list.append(x_tip - c_tip/4)
    x_list.append(x_tip + c_tip * 3/4)
    x_list.append(x_root + c_root * 3/4)
    
    if not is_vtp:
    
        x_list.append(x_tip + c_tip * 3/4)
        x_list.append(x_tip - c_tip/4)
        
    x_list.append(x_root - c_root/4)
    
    y_list.append(y_root)
    y_list.append(y_tip)
    y_list.append(y_tip)
    y_list.append(y_root)
    
    if not is_vtp:
    
        y_list.append(-y_tip)
        y_list.append(-y_tip)
        
    y_list.append(y_root) 
    
    return x_list, y_list



def aux_draw_side(x_root, y_root, c_root,
                  x_tip,  y_tip,  c_tip,
                  t_c):
    
    x_list = []
    y_list = []
    
    x_list_root, y_list_root = draw_airfoil(c_root, t_c, x_root, y_root)
    x_list_tip, y_list_tip   = draw_airfoil(c_tip , t_c, x_tip,  y_tip )
    
    x_list += x_list_root
    y_list += y_list_root
    
    x_list += x_list_tip
    y_list += y_list_tip
    
    x_list.append(x_list_tip[5])
    y_list.append(y_list_tip[5])
    x_list.append(x_list_root[5])
    y_list.append(y_list_root[5])
    
    return x_list, y_list
    
        
    
def draw_slat_aux(front_spar_pos,
                  x_fus, y_fus, x_tip, y_tip,
                  c_fus, c_tip,
                  slat_share):
    
    x_start = x_tip - (x_tip - x_fus) * slat_share
    y_start = y_tip - (y_tip - y_fus) * slat_share
    
    c_start = c_tip - (c_tip - c_fus) * slat_share
    
    x_list = []
    y_list = []
    
    x_list.append(x_tip - c_tip/4)
    x_list.append(x_tip + c_tip * (-1/4 + front_spar_pos))
    x_list.append(x_start + c_start * (-1/4 + front_spar_pos))
    x_list.append(x_start - c_start/4)
    x_list.append(x_tip - c_tip/4)
    
    y_list.append(y_tip)
    y_list.append(y_tip)
    y_list.append(y_start)
    y_list.append(y_start)
    y_list.append(y_tip)
    
    return x_list, y_list



def draw_te_flap_aux(rear_spar_pos,                     
                     x_fus, y_fus, x_tip, y_tip,
                     c_fus, c_tip,
                     rel_span_start, rel_span_end):
    
    x_start = x_fus + (x_tip - x_fus) * rel_span_start
    y_start = y_fus + (y_tip - y_fus) * rel_span_start
    c_start = c_fus + (c_tip - c_fus) * rel_span_start

    x_end = x_fus + (x_tip - x_fus) * rel_span_end
    y_end = y_fus + (y_tip - y_fus) * rel_span_end
    c_end = c_fus + (c_tip - c_fus) * rel_span_end
    
    x_list = []
    y_list = []
    
    x_list.append(x_end + c_end *3/4)
    x_list.append(x_end + c_end * (-1/4 + rear_spar_pos))
    x_list.append(x_start + c_start * (-1/4 + rear_spar_pos))
    x_list.append(x_start + c_start *3/4)
    x_list.append(x_end + c_end *3/4)
    
    y_list.append(y_end)
    y_list.append(y_end)
    y_list.append(y_start)
    y_list.append(y_start)
    y_list.append(y_end)
    
    return x_list, y_list   
    
    

def mirror_ctrl_surf(list_in):

    list_out = []

    for ctrl_surf_dict_in in list_in:
    
        out_dict = cp(ctrl_surf_dict_in)
        old_y_list = ctrl_surf_dict_in["y"]
        new_y_list = []
        
        for old_y in old_y_list:
            new_y_list.append(-old_y)
            
        out_dict["y"] = new_y_list

        list_out.append(out_dict)
        
    return list_out
    
    
    
    
    

