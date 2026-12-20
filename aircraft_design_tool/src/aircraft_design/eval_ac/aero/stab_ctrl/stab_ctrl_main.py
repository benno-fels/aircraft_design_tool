
from copy import deepcopy as cp

import eval_ac.aero.stab_ctrl.long_stab_ctrl as long_stab_ctrl


def stab_ctrl_main(ac_geo, wings_aero):

    long_stab_ctrl_dict = long_stab_ctrl.long_stab_ctrl_main(ac_geo, wings_aero)

    out_dict = cp(long_stab_ctrl_dict)

    return out_dict

