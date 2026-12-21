
import numpy as np


def wave_drag_main(ac_geo, c_l, mach):

    wing_geo = ac_geo["wing"]

    trans_dict = calc_transsonic_drag(wing_geo, c_l, mach)

    return trans_dict



def calc_transsonic_drag(wing_geo, c_l, mach):
    
    area = wing_geo["S_ref"]
    swept = wing_geo["sweep"]
    t_c = wing_geo["t_c"]
    
    m_dd = \
        .95 / np.cos(swept) - \
        t_c / np.cos(swept)**2 - \
        abs(c_l) / 10 / np.cos(swept)**3
        
    m_cr = m_dd - (1/800)**(1/3)

    if 1 > mach > m_cr:
        cd_wave = max(0, 20*(mach - m_cr)**4)
    else:
        cd_wave =0

    return {
        "cd_wave": cd_wave,
        "Ma_crit": m_cr
    }