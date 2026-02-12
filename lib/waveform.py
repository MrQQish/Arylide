import numpy as np
import numba as nb

# these are going to remain functions so that they can be 
# easily jitted and also so they can be converted to C 


# these functions take a phase in [0, 1) and return a value in [-1, 1]

def saw(phase):
    return 2 * phase - 1

def triangle(phase):
    if phase < 0.5:
        return 4 * phase - 1
    else:
        return 3 - 4 * phase

def sine(phase):
    return np.sin(2 * np.pi * phase)

def square(phase):
    return 1.0 if phase < 0.5 else -1.0



#? TODO
# these can be abstracted to return a range of values as well as
# be cached for different 