import datetime

# Task 1.2: Parse a date string
current_datetime = datetime.datetime.now()
date_string = (current_datetime - datetime.timedelta(days=7)).strftime("%Y-%m-%d")
parsed_date = datetime.datetime.strptime(date_string, "%Y-%m-%d")

print("Date string:", date_string)
print("Parsed Date:", parsed_date)

# Task 1.3: Current date and time
print("Current Date and Time:", current_datetime)

# Task 2.1: Extract date components
year = parsed_date.year
month = parsed_date.month
day = parsed_date.day

print("Year:", year)
print("Month:", month)
print("Day:", day)

# Task 2.2: Extract time components
hour = current_datetime.hour
minute = current_datetime.minute
second = current_datetime.second

print("Hour:", hour)
print("Minute:", minute)
print("Second:", second)

# Task 3.1: Calculate date difference
another_date = parsed_date + datetime.timedelta(days=7)
date_difference = another_date - parsed_date
print("Difference in Days:", date_difference.days)

# Task 3.2: Event countdown
holiday_date = current_datetime + datetime.timedelta(days=30)
days_until_holiday = (holiday_date.date() - current_datetime.date()).days

print("Holiday date:", holiday_date.strftime("%Y-%m-%d"))
print("Days until holiday:", days_until_holiday)

# Verification assertions
assert date_difference.days == 7
assert days_until_holiday == 30
assert isinstance(parsed_date, datetime.datetime)
assert 1 <= month <= 12
assert 1 <= day <= 31

print("ALL DATETIME TASKS PASSED")
