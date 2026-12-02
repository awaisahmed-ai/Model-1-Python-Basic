# SINGLE LINE STRINGS
# () IS MANDATORY

import os

name = 'Awais Ahmed'
print(name)
course = 'Agentic AI'
print(course)

# MULTILINE STRINGS

description = '''
Python ek beginner-friendly programming language hai.
Iska syntax simple aur samajhna asaan hota hai.
Python se websites, games aur automation banayi ja sakti hai.
Data science aur artificial intelligence mein bhi iska bohat use hota hai.
Strings text ko store karne ke liye use hoti hain.
Har string quotes ke andar likhi jati hai.
Python mein variables data ko save karne ke kaam aate hain.
print() function screen par output dikhata hai.
Practice karne se programming skills behtar hoti hain.
Roz thora sa code likhna learning ko fast karta hai.

'''
print(description)


# STRING OPERTAIONS
# UPPER
print(name.upper())

# LOWER
print(course.lower())

# TITLE CASE
# print(description.title) # THIS RETURN MEMORY/FUNCTION ADDRESS

print(description.title())

# ISLOWER
print(name.islower())
print('awais ahmed'.islower()) #=> TRUE
print('AWAIS AHMED'.islower()) #=> FALSE


# ISUPPER
print(name.isupper())
print('Awais Ahmed'.isupper()) #=> FALSE
print('AWAIS AHMED'.isupper()) #=> TRUE


# ISNUMARIC
print(course.isnumeric())
print('Awais'.isnumeric())  # => TRUE
print('01'.isnumeric())     # => FALSE


# ISALPHA
print(course.isalpha())
print('Awais'.isalpha())        # => TRUE
print('Awais Ahmed'.isalpha())  # => FALSE

os.system('cls')


# SLICING
# ONLY USE SQUARE BRACKET []
print(course)
# Course is Agentic AI
#           0123456789
#                 -2-1
print(course[0])
print(course[5])
print(course[-4])

# RANGE SLICING\
# [Start:End:Interval]
print(course[2:7])
print(course[5:8])
print(course[0:10])
print(course[-6:-4]) # Wrong Range Input Hence Empty Output 
print(course[-9:-4])


# START TO AN INDEX
print(course[:9])
print(course[:-5])

# INDEX TO AN END
print(course[7:])
print(course[-5:])

# GETTING ALL 
print(course[:])
print(course[::])

# INTERVAL
print(course[::2])
print(course[::-1])
print(course[2:-3:2])


print(course[:6],course[4:]) # , IS EQUAL TO SPACE
print(course[:6]+course[4:]) # + REMOVE SPACE

print(course[:6]+course[4:], end ='\n')
print('class end')