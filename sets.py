fruits={'mango', 'orange', 'banana', 'guava', 'apple', 'apple', 'strawberry'}
print(type(fruits))
print(fruits)

# membership 'in' operator
print('orange' in fruits)

# methods
fruits.add('lemon') #single item
print(fruits)

fruits.update(['cherry', 'grapes']) #multiple items
print(fruits)

fruits.remove('apple') #remove an item
print(fruits)

fruits.clear() #clears the set
print(fruits)


# Class task
days = {"monday","tuesday","wednesday","thursday", "friday","saturday","sunday","sunday","sunday","sunday"}
print(days)

# Remove friday and sunday from the set using methods.
days.remove('friday')
days.remove('sunday')
print(days)

# Add them back to the set
days.update(['friday', 'sunday'])
print(days)
