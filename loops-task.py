# 1.Write a program that displays the numbers 1 to 50 inside a list.
numbers = list(range(1, 51))
print(numbers)

# 2.From 1 above display the ones divisible by 7 or 5 inside a list.
divisible = []

for number in numbers:
    if number%7 == 0 or number%5 == 0:
        divisible.append(number)

print(divisible)

# 3.Find sum and average of values in the range between 10 to 40.
numbers_range = list(range(10, 41))
sum_loop = 0

for n in numbers_range:
    sum_loop += n
average_loop = sum_loop / len(numbers_range) if numbers_range else 0

print(f"Sum (loop): {sum_loop}")
print(f"Average (loop): {average_loop}")

# 4.Put in a list the first 10 odd numbers between 10 to 50. 
odd_numbers = []
for number in range(10, 51):
    if number % 2 != 0:
        odd_numbers.append(number)
        if len(odd_numbers) == 10:
            break

print(odd_numbers)

# 5.write a program that takes a number as input and prints its multiplication table up to 10 using a for loop.
num = int(input("Enter a number to display its multiplication table: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# 6.write a program that counts and prints the number of even numbers between 1 and 50 using a for loop
even_count = 0
for number in range(1, 51):
    if number % 2 == 0:
        even_count += 1

print(f"Number of even numbers between 1 and 50: {even_count}")

# 7.ls1 = [ (“Jay”, ‘20’), (“Mo”, ‘30’), (“Mya”, ‘32’) ]
# Display the total quantity of the 3 above.
ls1 = [("Jay", '20'), ("Mo", '30'), ("Mya", '32')]

total_quantity = 0
for _, quantity in ls1:
    total_quantity += int(quantity)

print(f"Total quantity: {total_quantity}")

# 8.Write a program that lets the user input a password. Give them only 4 attempts to check the passwords entered against “admin@123”. If the password is correct access is granted. After you show them a message , the account is blocked.
attempts = 4

for i in range(1, 5):
    password = input("Please enter your password: ")
    correct_password = "admin@123"
    if password == correct_password:
        print("Access granted")
        break
    else:
        remaining_att = attempts - i
        if remaining_att > 0:
            print(f"Wrong password, try again, you have {remaining_att} attempts remaining")
        else:
            print("Account blocked")