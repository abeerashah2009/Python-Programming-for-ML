# Task 1: for loop over a list
numbers = [1, 2, 3, 4, 5]

for number in numbers:
    print(number)

# Task 2: while loop
count = 0
while count < 5:
    print('Count is:', count)
    count += 1

# Task 3: enhanced for loop
for i, number in enumerate(numbers):
    print(f'Iteration {i + 1} - Number is: {number}')

# Enhanced while loop
count = 0
while count < 5:
    print(f'Start of iteration {count + 1}')
    print('Count is:', count)
    print(f'End of iteration {count + 1}\n')
    count += 1
