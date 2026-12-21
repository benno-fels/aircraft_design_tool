
import eval_ac.aero.drag.drag_friction as drag_friction
import eval_ac.aero.drag.drag_induced  as drag_induced
import eval_ac.aero.drag.drag_wave as drag_wave
import eval_ac.perform.isa as isa


def calc_drag_main(ac_def, ac_geo):

    #
    # read input
    #

    mtow = ac_def["mass"]["MTOW"]
    mzfw = ac_def["mass"]["MZFW"]
    Ma_cr = ac_def["general"]["Ma_cr"]
    h_cr = ac_def["general"]["h_cr"]

    #
    # compute drag
    #

    flow_data_cr = isa.calc_flow_data(Ma_cr, h_cr)

    friction_dict = drag_friction.calc_friction_drag_main(
        ac_geo, mtow, flow_data_cr)

    induced_dict = drag_induced.induced_drag_main(ac_def, ac_geo, friction_dict)

    cl_cr = (mtow + mzfw)/2 * 9.81 
    cl_cr = cl_cr / (ac_geo["wing"]["S_ref"] * flow_data_cr["q"])

    wave_dict = drag_wave.wave_drag_main(ac_geo, cl_cr, Ma_cr)

    #
    # return results
    #
    
    cd_0 = friction_dict["cd_0_clean"]
    cd_ind = induced_dict["k_ind"] * cl_cr**2
    cd_wave = wave_dict["cd_wave"]

    cd_cr = cd_0 + cd_ind + cd_wave
    L_D_cr = cl_cr / cd_cr

    return {
        "cl_cr": cl_cr,
        "cd_cr": cd_cr,
        "L_D_cr": L_D_cr,
        "friction": friction_dict,
        "induced": induced_dict,
        "wave": wave_dict,
    }


