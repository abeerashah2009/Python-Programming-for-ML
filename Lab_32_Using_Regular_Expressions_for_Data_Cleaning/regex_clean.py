import re

# Task 1: simple pattern matching
text = "My phone number is 123-456-7890."
pattern = r"\d{3}-\d{3}-\d{4}"
match = re.search(pattern, text)

if match:
    print(f"Matched text: {match.group()}")
assert match and match.group() == "123-456-7890"

# Task 2: findall email addresses
text = "Contact us at info@example.com or support@example.org."
pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

emails = re.findall(pattern, text)
print(f"Found emails: {emails}")
assert emails == ["info@example.com", "support@example.org"]

# Task 3a: remove punctuation
text = "Hello! This, is a sample text. It's meant for cleaning."
pattern = r"[^\w\s]"

cleaned_text = re.sub(pattern, "", text)
print(f"Cleaned text: {cleaned_text}")
assert cleaned_text == "Hello This is a sample text Its meant for cleaning"

# Task 3b: normalize phone numbers
numbers = ["1234567890", "123-456-7890", "(123) 456-7890"]
pattern = r"\(?(\d{3})\)?[ -]?(\d{3})[ -]?(\d{4})"

standardized_format = [re.sub(pattern, r"\1-\2-\3", n) for n in numbers]

print("Standardized phone numbers:")
for num in standardized_format:
    print(num)

assert standardized_format == ["123-456-7890"] * 3

print("ALL REGEX LAB TASKS PASSED")
