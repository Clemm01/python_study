fruits = ['Banana', 'Apple', 'Citrus', 'Melon', 'Peach']

for fruit in fruits:
    print(fruit)

for i in fruits:
    print('Hello')

# Display your name 5 times
numbers = [1, 2, 3, 4, 5]

for x in numbers:
    print('Clement')

# using the range function (Used to create a sequence of numbers)
even = []

for i in range(1, 51):
    if i%2 == 0:
        even.append(i)

print(even)    

# numbers divisible by 5 between 100 & 200
div = []

for y in range(100, 201):
    if y%5 == 0:
        div.append(y)

print(div)

# numbers divisible by 5 and 7 between 1 & 200
divs = []

for x in range(1, 201):
    if x%(5*7) == 0:
        divs.append(x)

print(divs)
