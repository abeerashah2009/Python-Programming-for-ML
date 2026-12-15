file_path = "sample.txt"

# Task 1: Read entire file
with open(file_path, 'r') as file:
    content = file.read()
    print(content)

# Task 1: Read line by line
count = 0
with open(file_path, 'r') as file:
    for line in file:
        print(line.strip())
        count += 1
print(f"Lines read: {count}")

# Task 2: Write and append
output_file = "output.txt"
with open(output_file, 'w') as file:
    file.write("This is a new file.\n")
    file.write("We are writing data to it.\n")

with open(output_file, 'a') as file:
    file.write("Appending a new line of text.\n")

# Task 3.1: File not found
try:
    with open("no_such_file_9f3a.txt", 'r') as file:
        content = file.read()
except FileNotFoundError:
    print("The file you are trying to read does not exist.")

# Task 3.2: Handle I/O exceptions
for path in [file_path, "no_such_file_9f3a.txt", "locked.txt"]:
    try:
        with open(path, 'r') as file:
            content = file.read()
        print(f"{path}: read OK")
    except FileNotFoundError:
        print(f"{path}: The file does not exist.")
    except PermissionError:
        print(f"{path}: Permission denied.")
    except OSError as e:
        print(f"{path}: An OS error occurred: {e}")
