# CREATE A 10x10 ARRAY WITH RANDOM VALUES AND FIND THE MAXIMUM AND MINIMUM VALUES

import numpy as np

array = np.random.random((10,10))
print(array)


min_val = np.min(array) #MINIMUM VALUE
print(f"MINIMUM VALUE OF ARRAY: {min_val}")


max_val = np.max(array) #MAXIMUM VALUE
print(f"MAXIMUM VALUE OF ARRAY : {max_val}")