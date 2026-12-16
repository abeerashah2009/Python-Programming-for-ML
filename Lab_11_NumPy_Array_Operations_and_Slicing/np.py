import numpy as np

# Task 1.1: Create 3x4 array
array_2d = np.array([[1, 2, 3, 4],
                     [5, 6, 7, 8],
                     [9, 10, 11, 12]])
print("Original Array:", array_2d, sep="\n")
assert array_2d.shape == (3, 4)

# Task 1.2: Basic slicing
sliced_array = array_2d[:, 1:3]
print("Sliced Array (columns 2 to 3):", sliced_array, sep="\n")
print("Sliced shape:", sliced_array.shape)
assert sliced_array.tolist() == [[2, 3], [6, 7], [10, 11]]

# Task 1.3: Advanced slicing
advanced_slicing = array_2d[::2, ::2]
print("Advanced Slicing:", advanced_slicing, sep="\n")
assert advanced_slicing.tolist() == [[1, 3], [9, 11]]

last_row_reversed = array_2d[-1, ::-1]
print("Last row reversed:", last_row_reversed)
assert last_row_reversed.tolist() == [12, 11, 10, 9]

# Task 2.1: Vectorized operations
added_array = array_2d + 10
print("Array after addition:", added_array, sep="\n")
assert added_array[0].tolist() == [11, 12, 13, 14]

multiplied_array = array_2d * 2
print("Array after multiplication:", multiplied_array, sep="\n")
assert multiplied_array[2].tolist() == [18, 20, 22, 24]

# Task 2.2: Broadcasting
added_with_broadcasting = array_2d + np.array([1, 0, 1, 0])
print("Array after broadcasting:", added_with_broadcasting, sep="\n")
assert added_with_broadcasting[0].tolist() == [2, 2, 4, 4]
print("Broadcast row 1:", added_with_broadcasting[0])

# Task 3.1: Reshape
reshaped_array = np.arange(12).reshape(3, 4)
print("Reshaped Array:", reshaped_array, sep="\n")
assert reshaped_array.shape == (3, 4)

# Task 3.2: Flatten and ravel
flattened_array = array_2d.flatten()
print("Flattened Array:", flattened_array, sep="\n")
assert flattened_array.shape == (12,)
assert array_2d.ravel().tolist() == flattened_array.tolist()

# Task 3.3: Transpose
transposed_array = array_2d.T
print("Transposed Array:", transposed_array, sep="\n")
assert transposed_array.shape == (4, 3)
assert transposed_array[0].tolist() == [1, 5, 9]

print("ALL CHECKS PASSED")
