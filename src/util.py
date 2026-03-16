# import necessary libraries
import numpy as np
import cv2

def get_limits(color):
    """
    Get the lower and upper HSV limits for a given BGR color.
    
    :param color: A list representing the BGR color.
    :return: A tuple containing the lower and upper HSV limits as numpy arrays.
    """
    # convert the BGR color to a numpy array
    c= np.uint8([[color]])
    # convert the BGR color to HSV
    hsv_c = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
    
    # define the lower and upper HSV limits
    # here insert the bgr values which you want to convert to hsv
    lower_limit = hsv_c[0][0][0] - 10, 100, 100
    upper_limit = hsv_c[0][0][0] + 10, 255, 255

    # convert the limits to numpy arrays
    lower_limit = np.array(lower_limit, dtype=np.uint8)
    upper_limit = np.array(upper_limit, dtype=np.uint8)
    
    # return the lower and upper limits
    return lower_limit, upper_limit