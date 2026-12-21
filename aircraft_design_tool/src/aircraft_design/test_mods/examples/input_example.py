
def return_input_file():

    #
    # fuselage
    #

    fus_dict = {
        "l": 80,
        "main": {
            "w": 6,
            "h": 2,
            "share_PAX": 0.5,
            "share_cargo": 0.5,
            "share_fuel": 0.5,
        },
        "lower": {
            "h": 1.4,
            "share_PAX": 0.5,
            "share_cargo": 0.5,
            "share_fuel": 0.5,
        },
        "upper": {
            "h": 2.1,
            "share_PAX": 0.5,
            "share_cargo": 0.5,
            "share_fuel": 0.5,
        },
    }

    #
    # wing and tail
    #

    wing_dict = {
        "S_ref": 800,
        "AR": 10,
        "t_c": .12,
        "taper": 0.3, 
        "sweep": .5,
        "config": "high",
        "te_flaps": "1_fowler",
        "le_flaps": "slat",
    }

    htp_dict = {
        "S_ref": 200,
        "AR": 4,
        "t_c": .12,
        "taper": 0.3,
        "sweep": .5,
        "config": "T_tail",
    }

    vtp_dict = {
        "S_ref": 100,    
        "AR": 2, 
        "t_c": .12,
        "taper": 0.3,
        "sweep": .5,
    }


    #
    # engine and gear
    #

    eng_dict = {
        "d_fan": 2.5,
        "BPR": 10,
        "OPR": 40,
        "wing_eng": [0.3, 0.6],
        "fus_eng": 5,   
    }

    gear_dict = {
        "d_mlg": 1.3,
        "l": 2,
        "track": 11,
        "n_axis_mlg": 3,
    }

    #
    # general info
    #

    general_dict = {
        "h_cr": 11e3,
        "Ma_cr": .8,
        "H_fuel": 42e6,
        "rho_fuel": 800,
    }

    weights_dict = {
        "MTOW": 550e3,
        "MZFW": 450e3 
    }

    #
    # return the aircraft dictionary
    #

    aircraft_dict = {
        "fus": fus_dict,
        "wing": wing_dict,
        "htp": htp_dict,
        "vtp": vtp_dict,

        "eng": eng_dict,
        "gear": gear_dict,

        "general": general_dict,
        "mass": weights_dict,
    }


    return aircraft_dict