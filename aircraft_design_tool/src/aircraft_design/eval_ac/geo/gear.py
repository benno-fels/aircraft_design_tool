

def calc_eng_geo(ac_def, ac_geo):

    #
    # wheel dimensions
    #
    d_mlg = ac_def["gear"]["d_mlg"]
    d_nlg = d_mlg * .8

    w_mlg = d_mlg * .4
    w_nlg = d_nlg * .4

    #
    # gear position
    #

    l_gear = ac_def["gear"]["l"]
    n_axis = ac_def["gear"]["n_axis_mlg"]
    track = ac_def["gear"]["track"]

    x_nlg = ac_geo["fus"]["l_nose"]
    x_mlg = ac_geo["wing"]["coordinates"]["MAC"][0]
    x_mlg += ac_geo["wing"]["MAC"] * .5


    return {
        "d_mlg": d_mlg,
        "w_mlg": w_mlg,

        "d_nlg": d_nlg,
        "w_nlg": w_nlg,

        "n_axis_mlg": n_axis,
        "l": l_gear,
        "track": track,

        "x_nlg": x_nlg,
        "x_mlg": x_mlg,        
    }