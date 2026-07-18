# QUESTION: HOW TO ADD A BORDER FILLED WITH ZEROS(0'S) AROUND AN EXISTING ARRAY

import numpy as np

arr = np.array([1,2,3])

print(arr)


zeros = np.zeros((3,len(arr)+2))

print(zeros)


zeros[1,1:-1] = arr

print(zeros)
