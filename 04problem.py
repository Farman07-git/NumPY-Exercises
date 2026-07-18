import numpy as np

# QUESTION : HOW TO FIND THE MEMORY SIZE OF AN ARRAY

# | Attribute      | Purpose                                      |
# | -------------- | -------------------------------------------- |
# | `arr.size`     | Total number of elements                     |
# | `arr.itemsize` | Memory used by one element (in bytes)        |
# | `arr.nbytes`   | Total memory used by all elements (in bytes) |

# TOTAL MEMORY(arr.nbytes) = NUMBER OF ELEMENTS(arr.size) X SIZE OF ONE ELEMENT(arr.itemsize)

arr = np.array([[1,2,3,4],[5,6,7,8]])

print(arr.size)
print(arr.itemsize)
print(arr.nbytes)   