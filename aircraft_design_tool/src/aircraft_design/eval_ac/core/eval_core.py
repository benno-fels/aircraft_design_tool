
import eval_ac.geo.arrange as arrange
import eval_ac.aero.aero_main as aero_main

def eval_aircraft(ac_def):
    
    ac_geo = arrange.arrange_aircraft(ac_def)
    ac_aero = aero_main.calc_aero_main(ac_def, ac_geo)

    ac_dict = {
        "def": ac_def,
        "geo": ac_geo,  
        "aero": ac_aero,
    }

    return ac_dict