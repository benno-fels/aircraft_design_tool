
def calc_fus_main(fus_def):

    fus_dict = calc_cross_section(fus_def)
    fus_dict = calc_long_section(fus_def, fus_dict)

    return fus_dict


def calc_cross_section(fus_def):

    #
    # calc deck height and width
    #

    w_main = fus_def["main"]["w"]
    h_main = fus_def["main"]["h"]
    w_outer = w_main * 1.07

    if "lower" in fus_def:
        h_lower = fus_def["lower"]["h"]
        w_lower = w_main * .66
    else:
        h_lower = 0

    if "upper" in fus_def:
        h_upper = fus_def["upper"]["h"]
        w_upper = w_main * .66
    else:
        h_upper = 0

    h_total = h_lower + h_main + h_upper
    h_outer = h_total / .85
    h_outer = max(h_outer, w_outer)

    #
    # calc deck positions
    #

    z_lower = (h_outer - h_total) / 2
    z_main = z_lower + h_lower
    z_upper = z_main + h_main

    decks_dict = {
        "main": {"w": w_main, "h": h_main, "z": z_main},
        }

    if "lower" in fus_def:
        decks_dict["lower"] = {"w": w_lower, "h": h_lower, "z": z_lower}

    if "upper" in fus_def:
        decks_dict["upper"] = {"w": w_upper, "h": h_upper, "z": z_upper}

    return {
        "h": h_outer,
        "w": w_outer,
        "decks": decks_dict,
    }


def calc_long_section(fus_def, fus_dict):

    #
    # general fuselage dimensions
    #

    h = fus_dict["h"]
    w = fus_dict["w"]

    l = fus_def["l"]   

    l_nose = h * 1.5
    l_tail = h * 3.5
    l_cockpit = 4

    fus_dict["l_nose"] = l_nose
    fus_dict["l_tail"] = l_tail
    fus_dict["l"] = l
    fus_dict["S_wett"] = (l - (l_nose + l_tail) * .7) * (w**2 + h**2)**.5 * 3.141

    #
    # deck dimensions
    #

    decks_dict = fus_dict["decks"]

    z_main = fus_dict["decks"]["main"]["z"]
    l_cab_tail = z_main * 3

    x_start_main = l_cockpit
    x_end_main = l - l_tail + l_cab_tail

    decks_dict["main"]["x_start"] = x_start_main
    decks_dict["main"]["x_end"] = x_end_main

    if "lower" in fus_dict["decks"]:
        x_start_lower = l_nose
        x_end_lower = l - l_tail
        decks_dict["lower"]["x_start"] = x_start_lower
        decks_dict["lower"]["x_end"] = x_end_lower

    if "upper" in fus_dict["decks"]:
        x_start_upper = l_nose
        x_end_upper = l - l_tail + l_cab_tail
        decks_dict["upper"]["x_start"] = x_start_upper
        decks_dict["upper"]["x_end"] = x_end_upper

    return fus_dict




    

