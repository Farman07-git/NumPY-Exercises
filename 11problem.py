# QUESTION : CREATE A 3x3x3 ARRAY WITH RANDOM VALUES

import numpy as np

random_integers = np.random.randint(10,101, size = (3,3,3)) #WITH INTEGERS

print(random_integers)



random_values = np.random.random((3,3,3)) #WITH VALUES BETWEEN 0 AND 1

print(random_values)