import numpy as np

# Task 1: Create 1D and 2D arrays
one_dimensional_array = np.array([1, 2, 3, 4, 5])
two_dimensional_array = np.array([[1, 2, 3], [4, 5, 6]])

print("1D array:", one_dimensional_array)
print("2D array:")
print(two_dimensional_array)
print("Shapes:", one_dimensional_array.shape, two_dimensional_array.shape)
print("Sums:", one_dimensional_array.sum(), two_dimensional_array.sum())

# Task 2: Arithmetic operations
array_a = np.array([1, 2, 3])
array_b = np.array([4, 5, 6])
print("Array addition:", array_a + array_b)
print("Array multiplication:", array_a * array_b)

# Broadcasting
print("Array + 10:", array_a + 10)
row = np.array([10, 20, 30])
print("2D + row:")
print(two_dimensional_array + row)

# Task 3: Indexing and slicing
print("First element:", one_dimensional_array[0])
print("Last element:", one_dimensional_array[-1])
print("Slice 1D array:", one_dimensional_array[1:4])
print("Slice 2D array:\n", two_dimensional_array[0:2, 1:3])
