# Task 3.1: Create a set
fruits = {"apple", "banana", "cherry"}
print("Fruits:", sorted(fruits))

# Task 3.2: Add and remove elements
fruits.add("orange")
fruits.remove("banana")
fruits.discard("banana")
print("After changes:", sorted(fruits))

# Create another set
tropical_fruits = {"pineapple", "mango", "papaya", "apple"}

# Union
all_fruits = fruits.union(tropical_fruits)
print("All fruits:", sorted(all_fruits))

# Intersection
common_fruits = fruits.intersection(tropical_fruits)
print("Common fruits:", sorted(common_fruits))

assert common_fruits == {"apple"}
assert "banana" not in fruits
assert "orange" in fruits
assert all_fruits == {
    "apple", "cherry", "orange", "pineapple", "mango", "papaya"
}
print("All set assertions passed")
