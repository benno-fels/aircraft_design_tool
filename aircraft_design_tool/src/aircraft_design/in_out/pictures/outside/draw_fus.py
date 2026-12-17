
import numpy as np

import in_out.pictures.outside.aux_draw as aux_draw

def draw_fus_main(fus_geo):

    contur_dict = draw_fus_contur(fus_geo)
    decks_list = draw_decks(fus_geo)
    cockpit_dict = draw_cockpit_windows(fus_geo)

    out_list = []
    out_list += decks_list
    out_list += [cockpit_dict]
    out_list += [contur_dict]

    return out_list



def draw_fus_contur(fus_geo):
    
    fus_contour = calc_fus_contour(fus_geo)

    #
    # top view
    #

    top_list = [
        {
            "x": fus_contour["x"],
            "y": fus_contour["y_l"],
        },
        {
            "x": fus_contour["x"],
            "y": fus_contour["y_r"],
        }
    ]

    #
    # side view
    #

    side_list = [
        {
            "x": fus_contour["x"],
            "y": fus_contour["z_l"],
        },
        {
            "x": fus_contour["x"],
            "y": fus_contour["z_u"],
        }
    ]

    #
    # front view
    #

    h_fus = fus_geo["h"]
    w_fus = fus_geo["w"]

    y_list_front, z_list_front = aux_draw.draw_ellipse(w_fus, h_fus/2, h_fus/2,
                                                      0, h_fus/2, 10)

    front_list = [
        {
            "x": y_list_front,
            "y": z_list_front,
        }   
    ]

    #
    # return output
    #

    out_dict = {
        "top": top_list,
        "side": side_list,
        "front": front_list,
        "color": "blue",
        "label": "fuselage",
    }

    return out_dict




def calc_fus_contour(fus_geo):

    l_nose = fus_geo["l_nose"]
    l_tail = fus_geo["l_tail"]
    l_fus = fus_geo["l"]
    h_fus = fus_geo["h"]
    w_fus = fus_geo["w"]

    z_nose = h_fus * 0.4
    z_mid  = h_fus * 0.5
    z_tail = h_fus * 0.75
    
    #
    # initialise lists
    #
    x_list = []
    z_l_list = []
    z_u_list = []
    z_mid_list = []
    w_list = []
    
    #
    # unit curves for nose and tail
    #
    
    i = np.linspace(0, 1, num=11)
    
    j_nose_l_list = -1 + abs(-1 + i)**2.5
    
    j_nose_u_list_a = (+1 - (+1 - i)**4.0) * .6
    j_nose_u_list_b =  +1 - (+1 - i)**2.5  * 2
    j_nose_u_list = []
    for ix in range(len(i)):
        j_nose_a = j_nose_u_list_a[ix]
        j_nose_b = j_nose_u_list_b[ix]
        j_nose_u_list.append(max(j_nose_a, j_nose_b))
    j_nose_u_list = np.array(j_nose_u_list)
    
    j_tail_l_list = i**1.5
    j_tail_u_list = +1 - i**1.5 
    
    k_nose_list = +1 - (-1 + i)**2
    k_tail_list = -1 + i**2
    
    j_nose_mid_list = +1 - (+1 - i)**2
    j_tail_mid_list = + i**1.5
    
    #
    # nose
    #    
    x_nose   = i * l_nose
    z_l_nose = (j_nose_l_list + 1) * z_nose
    z_u_nose = z_nose + j_nose_u_list * (h_fus - z_nose)
    z_m_nose = z_nose + j_nose_mid_list *(z_mid - z_nose)
    w_nose   = k_nose_list * w_fus
        
    #
    # mid
    #
    l_mid = l_fus - l_nose - l_tail
    
    x_mid   = [l_nose, l_nose + l_mid]
    z_l_mid = [0, 0]
    z_u_mid = [h_fus, h_fus]
    z_m_mid = [z_mid, z_mid]
    w_mid   = [w_fus, w_fus]
    
    #
    # tail
    #
    x_tail   = l_nose + l_mid + i * l_tail
    z_l_tail = j_tail_l_list * z_tail
    z_u_tail = j_tail_u_list * (h_fus - z_tail) + z_tail
    z_m_tail = j_tail_mid_list * (z_tail - z_mid)
    w_tail   = -k_tail_list * w_fus
    
    #
    # complete list
    #
    x_list += x_nose.tolist()
    x_list += x_mid
    x_list += x_tail.tolist()
    
    z_l_list += z_l_nose.tolist()
    z_l_list += z_l_mid
    z_l_list += z_l_tail.tolist()
    
    z_u_list += z_u_nose.tolist()
    z_u_list += z_u_mid
    z_u_list += z_u_tail.tolist()
    
    z_mid_list += z_m_nose.tolist()
    z_mid_list += z_m_mid
    z_mid_list += z_m_tail.tolist()
    
    w_list += w_nose.tolist()
    w_list += w_mid
    w_list += w_tail.tolist()

    y_l_list = [-w/2 for w in w_list]
    y_r_list = [+w/2 for w in w_list]
    
    out_dict = {
        "x":   x_list,
        "z_l": z_l_list,
        "z_u": z_u_list,
        "z_m": z_mid_list,
        "y_l": y_l_list,
        "y_r": y_r_list
        }
    return out_dict



def draw_decks(fus_geo):

    decks_dict = fus_geo["decks"]

    deck_list = []

    for deck_name, deck_data in decks_dict.items():

        w_deck = deck_data["w"]
        h_deck = deck_data["h"]
        z_deck = deck_data["z"]
        x_start = deck_data["x_start"]
        x_end = deck_data["x_end"]

        #
        # top view
        #

        x_list_top = [x_start, x_end, x_end, x_start, x_start]
        y_list_top = [-w_deck/2, -w_deck/2, w_deck/2, w_deck/2, -w_deck/2]

        #
        # side view
        #

        x_list_side = [x_start, x_end, x_end, x_start, x_start]
        y_list_side = [z_deck, z_deck, z_deck + h_deck, z_deck + h_deck, z_deck]

        #
        # front view
        #

        x_list_front = [-w_deck/2, w_deck/2, w_deck/2, -w_deck/2, -w_deck/2]
        y_list_front = [z_deck, z_deck, z_deck + h_deck, z_deck + h_deck, z_deck]

        #
        # create deck dict
        #

        deck_dict = {
            "top": [
                {
                    "x": x_list_top,
                    "y": y_list_top,
                }
            ],
            "side": [
                {
                    "x": x_list_side,
                    "y": y_list_side,
                }
            ],
            "front": [
                {
                    "x": x_list_front,
                    "y": y_list_front,
                }
            ],
            "color": "blue",
            "linestyle": ":",
            "label": deck_name + "_deck",
        }
        deck_list.append(deck_dict)

    return deck_list




def draw_cockpit_windows(fus_geo):
    
    l_nose = fus_geo["l_nose"]
    w_fus = fus_geo["w"]
    h_nose = fus_geo["h"]
    z_nosetip = h_nose * 0.4

    #
    # calculate window coordinates
    #
    
    h_window = .5
    l_window = 1.5
    w_window = min(w_fus *.8, 2.5)
    
    x_window_start = l_nose *.45
    z_window_lower = z_nosetip + (h_nose - z_nosetip) *.5

    x_top = [x_window_start + l_window, x_window_start, x_window_start + l_window]
    y_top = [-w_window/2, 0, +w_window/2]
    
    x_side = [x_window_start, x_window_start + l_window,
              x_window_start + l_window, x_window_start + h_window,
              x_window_start]
    z_side = [z_window_lower, z_window_lower,
              z_window_lower + h_window, z_window_lower + h_window,
              z_window_lower]
    
    y_front = [-w_window/2, 0, w_window/2, 
               w_window/2 - h_window/3, -w_window/2 + h_window/3, 
               -w_window/2]
    
    z_front = [z_window_lower, z_window_lower + h_window * .2, z_window_lower,
               z_window_lower + h_window, z_window_lower + h_window, 
               z_window_lower]

    #
    # create output dict
    #
    
    out_dict = {
        "top": [
            {
                "x": x_top,
                "y": y_top
            },
        ],
        "side": [
            {
                "x": x_side,
                "y": z_side
            }
        ],
        "front":[
            {
                "x": y_front,
                "y": z_front
            }
        ],
        "color": "blue",
        "label": "cockpit"        
    }

    return out_dict
            


