#list()
'''
list() is a built-in function used to create list from an iterable.
-> can create an empty list
-> can convert strings into lists
-> can convert sets into lists
-> can convert tuples into lists
and so on (iterable)
'''

# a list is a python data structure that stores multiple values in a single variable
# eg. marks=[87, 93, 91, 89], fruits=["apple", "banana", "pomegranate"], matrix=[[0, 1], [1, 1], [1, 0]]

marks=[87, 93, 91, 89]
print(marks)

fruits=["apple", "banana", "pomegranate"]
print(fruits)

matrix=[[0, 1], [1, 1], [1, 0]]
print(matrix)

print("_"*40)
# now, python has a built-in function called list() that allows us to create lists from other data types
# syntax: list(iterable), list -> a built-in function, iterable -> an object that python can iterate over

#creating empty list
my_list = list() # this is equal to mylist=[]
print(my_list)
print(type(my_list))

#now, we can add items inside empty list using append(x)
my_list.append(10)
print(my_list)
my_list.append(11)
print(my_list) # [10, 11]

print("_"*40, "\nconverting a string into a list")
name = "aakash" #this is iterables, so it will create a list with each of its character
print(type(name))
print(name)
result = list(name)
print(type(result))
print(result)

word="python"
letters=list(word)
print(letters)

print("_"*40, "\nconverting a tuple into a list")
numbers = (10, 20, 30, 40)
result = list(numbers)
print(result)

numbers = (10, 20, 30)
numbers = list(numbers)
print(numbers)
numbers.append(40)
print(numbers)

print("_"*40, "\nconverting a set into a list")
numbers = {10, 20, 30}
result = list(numbers)
print(result)

print("_"*40, "\nconverting a dictionary into a list")
student = {
    'name':'Aakash',
    'age': 23,
    'branch': 'CSE'
}
print(student)
result = list(student) # by default, it will create a list for the keys of the dictionary
print(result)

#if we want to specify, keys, values, items
result = list(student.keys())
print(result)
result = list(student.values())
print(result)
result = list(student.items())
print(result)


# create a new list
test_list = list({2, 3})
print(test_list)
test_list.append("aakash")
print(test_list)


#challenge
print("="*40)
print("Challenge: check if two strings are anagram")
print("="*40)

word1 = "silent"
word2 = "listen"
print(word1, "&", word2)
print(sorted(list(word1)) == sorted(list(word2))) #it will create a list of those two words and then it will sort it alphabetically, if each character matches, then it is an anagram
