name = 'Awais'
age = '29'
course = 'Agentic AI'

# F STRINGS (STRINGS FORMATTING)
print('my name is Awais and my age is 29 and ' \
'my course is Agentic AI')

print('my name is '+ name+' and my age is '+age+' '
'and my course is '+course)

print('my name is',name,'and my age is',age,
      'and my course is',course)

# F Strings
print(f'my name is {name} and my age is {age} and my course is {course}')

# ESCAPE SEQUENCES

print("my name is 'Awais' and my age is '29' and my course is 'Agentic AI'")

print('my name is "Awais" and my age is "29" and my course is "Agentic AI"')

# \' \"

print('my name is \'Awais\' and my age is \'29\' and my course is \'Agentic AI\'')  # Best For Practice

print('my name is /Awais\ and my age is 29 and my course is Agentic AI')

# \\
print('my name is Awais\\ and my age is 29 and my course is Agentic AI')

# NEW LINE \n

print('my name is Awais \nmy age is 29\nmy course is Agentic AI')

# TAP SPACING \n
print('my name is Awais\tmy age is 29\tmy course is Agentic AI')

# BACKSPACE \b
print('my name is Awais \bmy age is 29 \bmy course is Agentic AI')

import os
os.system('cls')

# STRING METHODS

# Find -> Return the starting position

txt = 'My name is Awais and my age is 29 and my course is Agentic AI'
print(txt.find('and'))
print(txt[17:])
# find is case senstive my and My are different
print(txt.find('my'))
print(txt.find('My'))

# find searches from start
print(txt.find('and'))

# rfind searches from last
print(txt.rfind('is'))

# Split
print(txt.split(' '))

# Strip
print(txt.split('and')[2].strip())