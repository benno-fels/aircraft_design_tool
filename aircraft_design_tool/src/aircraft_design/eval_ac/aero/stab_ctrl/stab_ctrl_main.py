

import eval_ac.aero.stab_ctrl.long_stab_ctrl as long_stab_ctrl
import eval_ac.aero.stab_ctrl.yaw_stab_ctrl  as yaw_stab_ctrl


def stab_ctrl_main(ac_geo, wings_aero):

    long_stab_ctrl_dict = long_stab_ctrl.long_stab_ctrl_main(ac_geo, wings_aero)
    x_np = long_stab_ctrl_dict["np"]
    yaw_stab_ctrl_dict  = yaw_stab_ctrl.yaw_stab_ctrl_main(ac_geo, wings_aero, x_np)

    out_dict = {**long_stab_ctrl_dict, **yaw_stab_ctrl_dict}

    return out_dict

