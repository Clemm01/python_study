# 1.Take three inputs from a user, separately. Print the largest of the numbers.
#     Hint: Determine what type of data is taken in as input.
a = int(input('Pick num1: '))
b = int(input('Pick num2: '))
c = int(input('Pick num3: '))
# print(a + b + c)
if a>b and a>c:
    print(a)
elif b>a and b>c:
    print(b)
else:
    print(c)

# 2.Take as input from a user the temperature if the temperature is above 30°C display “The temperature is too high”,if the temperature is above 15 display “Normal temperature” otherwise display “Cold temperature”
temperature = int(input('What is the temperature? '))

if temperature >= 30:
    print("The temperature is too high")
elif temperature >= 15:
    print("Normal temperature")
else:
    print("Cold temperature")

# 3.	Write a Python program that checks if a variable x is between 10 and 20 (inclusive)
# and if another variable y is greater than 100. If both conditions are true, print "Conditions met", otherwise print "Conditions not met"
x = 18
y = 105

if 10 < x <= 20 and y > 100:
    print("Conditions met")
else:
    print("Conditions not met")

# 4. Write a Python program that checks if a variable password is equal to the string "secret123". If it is, print "Access   granted", otherwise print "Access denied"
password = "secret123"

if password == "secret123":
    print("Access granted")
else:
    print("Access denied")

# 5. Write a Python program that checks if a variable student_score is greater than 90. If true, check if the attendance is greater than 80. If both conditions are true, print "Excellent student", otherwise print "Good score, but attendance needs improvement"
student_score = int(input("Enter student score: "))
attendance = int(input("Enter student attendance: "))

if student_score > 90:
    if attendance > 80:
        print("Excellent student")
else:
    print("Good score, but attendance needs improvement")

# 6.Assume start_date = '2024-01-01' and end_date = '2024-12-31'. Write a conditional statement that checks:
# If start_date comes before end_date, print "Valid period",
# If start_date is after end_date, print "Invalid period".
# If both dates are the same, print "One-day period".
start_date = "2024-01-01"
end_date = "2024-12-31"

if start_date < end_date:
    print("valid period")
elif start_date > end_date:
    print("Invalid period")
else:
    print("One-day period")

# 7.Given two strings str1 and str2, write a conditional statement that checks:
# If str1 is longer than str2, print "str1 is longer".
# If str2 is longer than str1, print "str2 is longer".
# If both have equal length, print "Both are of equal length".
str1 = str(input("Type your sentence: "))
str2 = str(input("Type your sentence: "))

if len(str1) > len(str2):
    print("str1 is longer")
elif len(str2) > len(str1):
    print("str2 is longer")
else:
    print("Both are of equal length")

# 8.Given a list valid_ids = [101, 102, 103] and a variable user_id = 105, write a conditional statement that:
# Prints "Access Granted" if user_id is in valid_ids.
# Prints "Access Denied" if user_id is not in valid_ids.
valid_ids = [101, 102, 103]
user_id = 105

if user_id in valid_ids:
    print("Access Granted")
else:
    print("Access Denied")

# 9.Given a variable value that could be of any type, write a conditional statement that:
# Prints "String Detected" if value is a string.
# Prints "Integer Detected" if value is an integer.
# Prints "Unknown Type" for any other type.
identification = "True"

if type(identification) == str:
    print("String Detected")
elif type(identification) == int:
    print("Integer Detected")
else:
    print("Unknown Type")
