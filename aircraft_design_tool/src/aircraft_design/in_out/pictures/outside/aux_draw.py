import numpy as np


def draw_ellipse(width, h_lower, h_upper,
                 x_mid, y_mid,
                 n_points):
    
    d_phi = 2*np.pi / (n_points*2)
    
    x_list = []
    y_list = []
    
    phi=0
    
    for i in range(n_points*2 + 1):
        
        if i < n_points:
            h = h_upper
        else:
            h = h_lower
        
        x_i = np.cos(phi) * width/2 + x_mid
        y_i = np.sin(phi) * h + y_mid
        
        x_list.append(x_i)
        y_list.append(y_i)
        
        phi += d_phi   
        
    return x_list, y_list