# if else STATEMENT
a = 20
b = 30

if a>b:
    print("a is greater than b")
else:
    print("a is less than b")

# Second test
password = "python12"
correct_password = "python1234"

if correct_password == password:
    print("Access granted")
else:
    print("Access denied")


# Check if a temperature variable is above 30 print too hot, otherwise print normal temperature
temperature = 27

if temperature >= 30:
    print('Too hot!')
else:
    print('Normal temperature')


# if elif else STATEMENT
age = 25

if age >= 60:
    print('Adult')
elif age >= 25:
    print('Adult')
elif age >= 14:
    print('Teenager')
else:
    print('Child')


# check if a variable temperature is above 40 print too hot, temperature above 25 print normal temperature temperature above 15 print warm temperature otherwise cold temperature
temperature = 21
    
if temperature >= 40:
    print("too hot")
elif temperature >= 25:
    print("normal temperature")
elif temperature >= 15:
    print("warm temperature")
else:
    print("cold temperature")