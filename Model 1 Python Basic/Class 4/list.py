# LISTS
# List are use to store multiple items in a single variable

cars = 'Indus Corolla, Civic, Cultus, Swift, Alto, Grande, City, Toyota Cross, Mira'
print(type(cars))

# Replace Function

var = cars.replace(' ','').split(',')
print(var)
print(type(var))


# LIST INDEXES AND SLICING

print(var[3])
print(var[3:])
print(var[-3])
print(var[:-3])
# Lis indexes and slicing is same as string

# METHODS

# APPPEND (ADDING ELEMENTS IN A LIST IN THE END)

var.append('Vigo Dala')
print(var)

# INSERT (ADDING AT A PARTICULAR LOCATION)

var.insert(0,'Tesla')
print(var)

var.insert(5,'BMW')
print(var)


# CHANGING ELEMENTS

var[3] = 'Suzuki Cultus VXL'
print(var)


# REMOVE AN ELEMENT
# POP -> RETURN LAST ELEMENT AND REMOVE IT FROM LIST

print(var.pop())
print(var)

# By Default Last Element Other Wise index Element
print(var.pop(3))
print(var)


# REMOVE -> CASE SENSTIVE REMOVAL

#var.remove('Suzuki Cultus VXL')
print(var)