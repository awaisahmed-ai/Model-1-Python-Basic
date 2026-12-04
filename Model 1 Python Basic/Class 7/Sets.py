# SETS
# SETS ARE IMMUTABLE AND UNORDERED

this_set = {'Toyota','Honda','Suzuki'}
print(type(this_set))

dup_list = [1,2,3,4,1,2,6,7,8]
print(dup_list)

mylist = list(set(dup_list))
print(mylist)

print(len(this_set))

# ADD ELEMENT IN SETS
this_set.add('Audi')
print(this_set)

# REMOVE FIRST ELEMENT VALUE FROM SETS
print(this_set.pop())
print(this_set)

# DELET ELEMENT FROM SETS
this_set.remove('Audi')
print(this_set)