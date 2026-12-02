# TUPLES ARE ORDERED BUT IMMUTABLE.

# CREATE TUPLE

mytuple = (16, 1, 1997, 'myage')
print(type(mytuple))    # <class 'tuple'>
print(mytuple)


print(mytuple[0])       # 16
print(mytuple[0:3])     # (16, 1, 1997)
print(mytuple[-1])      # age

# mytuple[0] = 1        # TypeError: 'tuple' object does not support item assignment

# DUPLICATES AND len()

# TUPLE ARE ALLOW DUPLICATE
tuple2 = (16, 1, 1997, 'myage')
print(tuple2)
print(len(tuple2))

# ADDING ITEMS TO A TUPLE

mytuple = list(mytuple)
mytuple.append('name')
mytuple = tuple(mytuple)
print(mytuple) 

# TUPLE UNPACKING

print(tuple2)
(days, months, years, myage) = tuple2
print(days, months, years, myage)       # 16 1 1997 age
print(type(days))   

cars = ('cultus', 'indus corolla', 'yaris', 'picanto', 'se saloon',)
(x, *y, z) = cars
print(cars)
print(x)                # cultus                -> first item
print(y)                # ['indus corolla', 'yaris', 'picanto',]  -> everything in the middle
print(z)                # se saloon               -> last item
