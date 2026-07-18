# QUESTION : CREATE A 5x5 MATRIX WITH VALUES 1,2,3,4 JUST BELOW THE DIAGONAL ELEMENTS

import numpy as np

arr = np.zeros((5,5))
print(arr)


numbers = np.arange(1,5)
arr[[1,2,3,4],[0,1,2,3]] = numbers


print(arr)

