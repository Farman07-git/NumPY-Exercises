# QUESTION : FIND INDICES OF NON-ZERO ELEMENT FROM THE MATRIX

import numpy as np

arr = np.array([1,2,0,0,4,0])
 
indices = np.where(arr != 0)  # FUNCTION : np.where
print(indices)

                            #   OR

ARR = np.nonzero([1,2,0,0,4,0]) #ANOTHER FUNCTION : np.nonzero
print(ARR)

