person = {
    'name': 'John',
    'age': 30,
    'id': 123456,
    'city': 'New York'
}

print(person)
print(type(person))

# we use keys to access values
print(person['name'])
print(person['age'])

# to add a new key-value pair to the dictionary
person['country'] = 'USA'
print(person)

# to update a value in the dictionary
person['age'] = 31
print(person)

# add occupation and update name
person['occupation'] = 'Engineer'
person['name'] = 'John Doe'
print(person)

# membership/ existance
print('name' in person)
print(person.items())