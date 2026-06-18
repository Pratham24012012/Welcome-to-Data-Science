import numpy as np

L = [9, 6, 2, 8, 1, 0, 4, 7]
# creating array from list
ar = np.array(L)
print(ar)

ar = np.arange(6) # 0 to 5
print(ar)

ar = np.arange(6, 10) # 6 to 9
print(ar)

ar = np.arange(6, 60, 7) # 6 to 59 at the interval of 7 -> 6, 13, 20, 27, 34, 41, 48, 55
print(ar)

ar = np.linspace(3, 33, 7) # d = (33-3)/(7-1) = 30/6 = 5 -> 3., 8., 13., 18., 23., 28., 33.
print(ar)

# 1. Create an array from a Python list
ar = np.array([1, 2, 3, 4, 5])
print(ar)

# 2. Create an array of zeros
ar = np.zeros((2, 3)) # 2x3 array filled with 0.0
print(ar)

import numpy as np

# 3. Create an array of ones
ar = np.ones((3, 2))  # 3x2 array filled with 1.0
print(ar)

# 4. Create an array filled with a specific value
ar = np.full((2, 2), 7)  # 2x2 array filled with 7
print(ar)

# 5. Create an identity matrix
ar = np.eye(4)  # 4x4 identity matrix
print(ar)

# 6. Create an array with a range of values
ar = np.arange(0, 10, 2)  # Values from 0 to 8 with step 2
print(ar)

# 7. Create an array with evenly spaced values
ar = np.linspace(0, 1, 5)  # 5 values from 0 to 1
print(ar)

# 8. Create an empty array (uninitialized values)
ar = np.empty(2)  # May contain arbitrary values
print(ar)

L = [9, 16, 2, 8, 10, 0, 4, 7]
#creating array from list
ar = np.array(L)
#arrange the elements in ascending order
print(np.sort(ar))

# Extra:

# 1. display 5 elements between 7 to 15
print(np.linspace(7, 15, 5))

# 2. create (3,4) array filled with '*'
print(np.full((3, 4), '*'))


