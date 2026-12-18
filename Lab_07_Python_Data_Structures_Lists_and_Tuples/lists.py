# Task 1: Create and manipulate lists
fruits = ['apple', 'banana', 'cherry']
print('created:', fruits)

fruits.append('orange')
fruits.insert(1, 'grape')
print('after add:', fruits)

fruits.remove('banana')
popped = fruits.pop(2)
print('removed banana, popped:', popped, fruits)

some_fruits = fruits[1:3]
print('slice:', some_fruits)
assert some_fruits == ['grape', 'orange']

# Task 2: Create tuples and access elements
vegetables = ('carrot', 'broccoli', 'spinach')
print('tuple:', vegetables)

first_vegetable = vegetables[0]
print('first:', first_vegetable)
assert first_vegetable == 'carrot'

# Task 3: Mutability and immutability
fruits[0] = 'kiwi'
print('modified list:', fruits)
assert fruits == ['kiwi', 'grape', 'orange']

try:
    vegetables[0] = 'beetroot'
except TypeError as e:
    print('TypeError:', e)

print('tuple unchanged:', vegetables)
assert vegetables == ('carrot', 'broccoli', 'spinach')
