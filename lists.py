fruits=['mango', 'orange', 'banana', 'guava', 'apple']
print(fruits)
print(type(fruits))

# Slicing
fruits_min=fruits[1:3]
print(fruits_min)

# Updating items in a list
fruits[3]='peach'
print(fruits)

# Counting the number of items in a list
print(len(fruits))

# Checking the membership of a list (in operator)
print('guava' in fruits) 

# nesting lists
my_list=["Alex","mike",[10,20,['Apple','Mango',['Jane','Mary']],30],True,False]
print(my_list[2][2][2][1]) # display Mary