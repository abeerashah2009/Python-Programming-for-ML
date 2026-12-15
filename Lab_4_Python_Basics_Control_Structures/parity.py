import sys

if len(sys.argv) > 1:
    user_input = int(sys.argv[1])
else:
    user_input = int(sys.stdin.readline())

if user_input % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")
