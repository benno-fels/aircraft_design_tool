

def calc_eng_geo(eng_def):

    d_fan = eng_def["d_fan"]
    BPR = eng_def["BPR"]

    d_core = d_fan - BPR / 10

    d_nacc_fan  = 1.2 * d_fan
    d_nacc_core = 1.2 * d_core
    l_nacc_fan  = 1.2 * d_nacc_fan
    l_nacc_core = 3.5 * d_core

    S_wett = 3.141 * (d_nacc_fan * l_nacc_fan + d_nacc_core * l_nacc_core)

    out_dict = {
        "d_fan": d_fan,
        "d_nacc_core": d_nacc_core,
        "l_nacc_core": l_nacc_core,
        "d_nacc_fan": d_nacc_fan,
        "l_nacc_fan": l_nacc_fan,
        "S_wett": S_wett,
    }
    return out_dict