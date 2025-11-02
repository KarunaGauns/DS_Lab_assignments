import numpy as np

lst = [[3, 1, 5], [4, 0, 2]]
arr = np.array(lst)

# Flatten and sort using NumPy
newlist = np.sort(arr.flatten())

print(lst)
print(newlist)

import numpy as np
m = [[3, 1, 5], [4, 0, 2]]
arr = np.array(m)
# Transpose the matrix
new_matrix = arr.T
print(new_matrix)

import numpy as np
m = [3, 1, 5, 4, 0, 2]
arr = np.array(m)
# Use NumPy's sum function
total = np.sum(arr)
print(total)
