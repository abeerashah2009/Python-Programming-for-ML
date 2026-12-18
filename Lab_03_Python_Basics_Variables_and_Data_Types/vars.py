# Task 1: Variables and Data Types
age = 25
pi = 3.14159
name = "Alice"
is_student = True

print("=== TASK 1: DATA TYPES ===")
print(type(age))
print(type(pi))
print(type(name))
print(type(is_student))

# Task 2: Print Variable Values
print("\n=== TASK 2: VARIABLE VALUES ===")
print("Name:", name)
print("Age:", age)
print("PI value:", pi)
print("Is student:", is_student)

# Task 3.1: Implicit Type Conversion
print("\n=== TASK 3.1: IMPLICIT CONVERSION ===")
result = age + 5.5
print("Result:", result)
print(type(result))

# Task 3.2: Explicit Type Conversion
print("\n=== TASK 3.2: EXPLICIT CONVERSION ===")
whole_number = int(pi)
print("Whole number:", whole_number, type(whole_number))

age_str = str(age)
print("Age as a string:", age_str, type(age_str))

try:
    int("abc")
except ValueError as e:
    print("Conversion error:", e)
