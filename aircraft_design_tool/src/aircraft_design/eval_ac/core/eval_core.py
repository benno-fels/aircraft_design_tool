
import eval_ac.geo.arrange as arrange

def eval_aircraft(ac_def):
    
    ac_geo = arrange.arrange_aircraft(ac_def)

    ac_dict = {
        "def": ac_def,
        "geo": ac_geo,  
    }

    return ac_dict