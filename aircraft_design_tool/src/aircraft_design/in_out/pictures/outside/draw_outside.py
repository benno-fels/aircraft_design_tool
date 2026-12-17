import matplotlib.pyplot as plt

import in_out.pictures.outside.draw_wing as draw_wing
import in_out.pictures.outside.draw_fus as draw_fus




def draw_outside_main(ac_geo):

    #
    # collect components
    #

    components_list = []
    components_list += draw_fus.draw_fus_main(ac_geo["fus"])
    components_list += draw_wing.draw_wing_main(ac_geo["wing"], ac_geo["htp"], ac_geo["vtp"])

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

