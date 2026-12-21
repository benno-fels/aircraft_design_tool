
from eval_ac.aero.wings_aero import calc_wings_aero_main
from eval_ac.aero.stab_ctrl.stab_ctrl_main import stab_ctrl_main
from eval_ac.aero.drag.drag_main import calc_drag_main



def calc_aero_main(ac_def, ac_geo):

    wings_aero = calc_wings_aero_main(ac_geo)
    stab_ctrl_dict = stab_ctrl_main(ac_geo, wings_aero)
    drag_dict = calc_drag_main(ac_def, ac_geo)




    return {
        "wings_aero": wings_aero,
        "stab_ctrl": stab_ctrl_dict,
        "drag": drag_dict
    }
