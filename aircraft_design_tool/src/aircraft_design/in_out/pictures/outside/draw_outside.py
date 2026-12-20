import matplotlib.pyplot as plt

import in_out.pictures.outside.draw_wing as draw_wing
import in_out.pictures.outside.draw_fus as draw_fus
import in_out.pictures.outside.draw_eng as draw_eng
import in_out.pictures.outside.draw_gear as draw_gear



def draw_outside_main(ac_geo):

    #
    # collect components
    #

    components_list = []
    components_list += draw_fus.draw_fus_main(ac_geo["fus"])
    components_list += draw_wing.draw_wing_main(ac_geo["wing"], 
                                                ac_geo["htp"], 
                                                ac_geo["vtp"])
    components_list += draw_eng.draw_engines_main(ac_geo["eng"]["geo"],
                                                  ac_geo["eng"]["pos"])
    components_list += draw_gear.draw_gear_main(ac_geo["gear"])

    #
    # create plots
    #


    draw_components(components_list, "top")
    draw_components(components_list, "side")
    draw_components(components_list, "front")



def draw_components(components_list, direction):

    for comp in components_list:    
        color = comp["color"] 

        if "linestyle" in comp.keys():
            linestyle = comp["linestyle"]
            
        else:
            linestyle = "-"            

        draw_data = comp[direction]

        for contour in draw_data:

            plt.plot(contour["x"], contour["y"], color=color, linestyle=linestyle)

    plt.axis("equal")

    plt.show()

