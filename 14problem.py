# QUESTION : CREATE A 2d ARRAY WITH 1 ON THE BORDER AND 0 INSIDE

import numpy as np

ones = np.ones((3,3))

print(ones)


ones[1,1] = 0

print(ones)