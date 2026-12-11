fruits=('Apple','pineapples','guava','grapes','Banana')

print(fruits)
print(type(fruits))
print(fruits[3])
print(fruits[1:4])

# convert to list using list()
fruits=list(fruits)
print(type(fruits))
# modifying
fruits[4]='lemon'
print(fruits)

# convert to a tuple using the tuple()
fruits=tuple(fruits)
print(type(fruits))
print(fruits)

# watermelon at the end
fruits=fruits+('watermelon',)
print(fruits)

# alternative way to add watermelon at the end
fruits=list(fruits)
fruits.append('watermelon')
fruits=tuple(fruits)
print(fruits)

# days of the week
days = ("monday","tuesday","wednesday","thursday", "friday","saturday","sunday")

#1. Find wednesday using an index
print(days[2])

#2. Using a function, find the length of the tuple.
print(len(days))

#3. Replace Thursday with Thur
days=list(days)
days[3]='Thur'
days=tuple(days)
print(days)
