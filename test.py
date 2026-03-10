fruit = 'orange, \'sweet one\''
print(fruit)

count = 9
print(count)

fruitLen = len(fruit) # returns number of characters in a string
print(fruitLen)

print(len(fruit))

# methods run against an object for e.g. fruit.upper()
# everything is an object in python

print(fruit.upper())

happiness = 'Happy' * 3
print(happiness)

print(2**3) # exponentiate

print(4%3) # remainder

def sayHi(param):
    print(param)
    print('something else as well')

sayHi('Hello')

# defining a function in Python3
def getName():  
    name = input('What is your name?')
    print('Hi ' + name)

getName() # calling a function

animals = ['Tiger', 'Cat', 'Raccon', 'Wolly Mamoth']
print(animals[2])

animals[0] = 'Dog' # inser element at an index in an array

print(animals)

print(animals[-1]) # use negative index to traverse from the end of an array -1 is last element

animals.append('Fox') # append an array
print(animals)

more_animals = ['Pig', 'Chicken']
animals.extend(more_animals) # extend two lists
print(animals)

animals.insert(2, 'Duck') # insert at an index in an array
print(animals)

some_animals = animals[0:3] # slice an array
print(some_animals)

some_animals = animals[:2] # slice an array
print(some_animals)
print('First two animals: {}'.format(some_animals))

var = 'Raccon'
print('here -> ',var[5:5]) # slice a string

print(animals.index('Duck')) # find index in an array

# Exception handling

try:
    print(animals.index('Dodo'))
except:
    print('No animal found')

# Loops
for animal in animals:
    print(animal.upper())

i = 0
while len(animals) > i:
    print(i, animals[i])
    i += 1

# Sorting
print(sorted(animals))

new_list = [4,5,6,7,1]
print(animals + new_list) # lists contcatination

for number in range(3):
    print(number)

for index in range(0, len(animals)):
    print('range: ', index, animals[index])

# Dictionaries
dict = {'Rock': '617-020-3333', 'Wolly': '454-232-2323'}
print(dict['Rock'])
print(dict)

del dict['Rock']
print(dict)

if 'Wolly' in dict:
    print('True')
else:
    print('False')

dict['Romeo'] = '819-222-2232'
dict['Caleto'] = ['938-222-3445', '232-322-2323']
print(dict)
print(dict.values())
print('819-222-2232' in dict.values())
print('819-222-2232' in dict)
