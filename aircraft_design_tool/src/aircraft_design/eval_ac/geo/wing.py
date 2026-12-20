
import numpy as np



def calc_wing_geo(wing_def, is_vtp, w_fus, x_r, z_r):

    AR = wing_def["AR"]
    S_ref = wing_def["S_ref"]
    taper = wing_def["taper"]
    t_c = wing_def["t_c"]
    sweep = wing_def["sweep"]

    b = (AR*S_ref)**.5

    if "config" in wing_def:
        if wing_def["config"] == "high":
            dihedral = -0.055
        else:
            dihedral = +0.055
    else: dihedral = 0

    #
    # calc chords
    #

    c_r = (2 * S_ref) / (b * (1 + taper))
    c_t = taper * c_r
    c_mean = S_ref / b
    MAC = (2/3) * c_r * (1 + taper + taper**2) / (1 + taper)

    #
    # areas volumes
    #

    S_exp = S_ref * (1-w_fus/b)
    S_wett = 2 * S_exp
    V_fuel_wing   = c_mean ** 2 * t_c * (b-w_fus) * .4
    V_fuel_center =    c_r ** 2 * t_c * w_fus     * .4

    #
    # coordinates
    #

    radius = b/2
    if is_vtp: radius *= 2

    r_mac = radius * .4

    tan_phi = np.tan(sweep)
    tan_dih = np.tan(dihedral)

    xyr_root = [x_r, 0, z_r]
    xyz_mid  = [x_r + tan_phi * r_mac,
                r_mac,
                z_r + tan_dih * r_mac]
    xyz_tip =  [x_r + tan_phi * radius,
                radius,
                z_r + tan_dih * radius]

    if is_vtp:
        xyz_mid  = [x_r + tan_phi * r_mac,
                    0,
                    z_r + tan_phi * r_mac]
        xyz_tip =  [x_r + tan_phi * radius,
                    0,
                    z_r + tan_phi * radius]

    #
    # return output
    #

    out_dict = {
        "b": b,
        "S_ref": S_ref,
        "AR": AR,
        "t_c": t_c,
        "sweep": sweep,
        "taper": taper,
        "is_vtp": is_vtp,

        "c_r": c_r,
        "c_t": c_t,
        "MAC": MAC,
        "w_fus": w_fus,

        "S_exp": S_exp,
        "S_wett": S_wett,
        "fuel_center": V_fuel_center,
        "fuel_wing": V_fuel_wing,

        "coordinates":{
            "root": xyr_root,
            "MAC":  xyz_mid,
            "tip": xyz_tip,
        }
    }

    if "te_flap" in wing_def:
        out_dict["te_flap"] = wing_def["te_flap"]
        out_dict["le_flap"] = wing_def["le_flap"]

    return out_dict


def calc_x_root(wing_def):

    AR = wing_def["AR"]
    S_ref = wing_def["S_ref"]
    sweep = wing_def["sweep"]

    b = (AR*S_ref)**.5
    r_mac = b/2 * .4
    dx = r_mac * np.tan(sweep)

    return dx

    






                         

    


