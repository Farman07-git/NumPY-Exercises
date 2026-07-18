# QUESTION : CREATE A RANDOM VECTOR OF SIZE 30 AND FIND THE MEAN VALUE

import numpy as np

arr_30 = np.random.random((30))
print(arr_30)

mean = arr_30.mean()
print(f"The mean value of the vector is : {mean}")
