# -*- coding: utf-8 -*-
"""
Created on Wed Sep 10 21:35:26 2025

@author: Benno Fels
"""


from in_out.pictures.outside.aux_draw import draw_ellipse


def draw_gear_main(gear_dict_in):
    
    nlg_out = draw_nose_gear(gear_dict_in)
    mlg_out = draw_main_gear(gear_dict_in)
    
    top_list_out = []
    side_list_out = []
    front_list_out = []
    
    top_list_out += nlg_out["top"]
    side_list_out += nlg_out["side"]
    front_list_out += nlg_out["front"]
    
    top_list_out += mlg_out["top"]
    side_list_out += mlg_out["side"]
    front_list_out += mlg_out["front"]
    
    return [{
        "top": top_list_out,
        "side": side_list_out,
        "front": front_list_out,
        "label": "landing_gear",
        "color": "grey",
        },]



def draw_nose_gear(gear_dict):    

    d_wheel = gear_dict["d_nlg"]
    w_wheel = gear_dict["w_nlg"]
    l_gear = gear_dict["l"]
    x_wheel = gear_dict["x_nlg"]
 
    out_dict = draw_one_wheel_pair(d_wheel, w_wheel, l_gear, 
                                   x_wheel, 0)
    
    return out_dict



def draw_main_gear(gear_dict):
    
    d_wheel = gear_dict["d_mlg"]
    w_wheel = gear_dict["w_mlg"]
    l_gear = gear_dict["l"]
    x_wheel = gear_dict["x_mlg"]
    n_axis = gear_dict["n_axis_mlg"]
    track = gear_dict["track"]
    
    l_boogy = d_wheel *1.5 * (n_axis-1)
    x_mlg_start = x_wheel - l_boogy/2
    
    
    top_list_out = []
    side_list_out = []
    front_list_out = []
    
    for i in range(n_axis):
        
        y_wheel = - track / 2
        x_wheel_i = x_mlg_start + i* d_wheel *1.5
        
        left_dict = draw_one_wheel_pair(
                d_wheel, w_wheel, l_gear, 
                x_wheel_i, y_wheel)
    
        y_wheel = + track / 2
    
        right_dict = draw_one_wheel_pair(
                d_wheel, w_wheel, l_gear, 
                x_wheel_i, y_wheel)
        
        top_list_out += left_dict["top"]
        top_list_out += right_dict["top"]
        
        side_list_out += left_dict["side"]
        
        front_list_out += left_dict["front"]
        front_list_out += right_dict["front"]
    
    
    return {
        "top": top_list_out,
        "side": side_list_out,
        "front": front_list_out,
        }
    
    


def draw_one_wheel_pair(d_wheel, w_wheel, l_gear, 
                        x_wheel, y_wheel):
    
    list_top_x = [x_wheel - d_wheel/2, x_wheel - d_wheel/2,
                 x_wheel + d_wheel/2, x_wheel + d_wheel/2,
                 x_wheel - d_wheel/2]

    list_top_y1 = [w_wheel/2 + y_wheel, 3/2*w_wheel + y_wheel, 
                   3/2*w_wheel + y_wheel, w_wheel/2 + y_wheel,
                   w_wheel/2 + y_wheel]

    list_top_y2 = [-w_wheel/2 + y_wheel, -3/2*w_wheel + y_wheel, 
                   -3/2*w_wheel + y_wheel, -w_wheel/2 + y_wheel,
                   -w_wheel/2 + y_wheel]

    list_front_z = [-l_gear, -l_gear, d_wheel-l_gear, d_wheel-l_gear, -l_gear]

    list_side_x, list_side_z = draw_ellipse(d_wheel, d_wheel/2, d_wheel/2,
                                          x_wheel, -l_gear+d_wheel/2,
                                          10)
    out_top_list = [
        {
            "x": list_top_x,
            "y": list_top_y1,
            },
        {
            "x": list_top_x,
            "y": list_top_y2,
            },        
        ]
    
    out_side_list = [
        {
            "x": list_side_x,
            "y": list_side_z,
            },
        ]
    
    out_front_list = [
        {
            "x": list_top_y1,
            "y": list_front_z,
            },
        {
            "x": list_top_y2,
            "y": list_front_z,
            },         
        ]
    
    return {
        "top": out_top_list,
        "side": out_side_list,
        "front": out_front_list,
        }
        
        