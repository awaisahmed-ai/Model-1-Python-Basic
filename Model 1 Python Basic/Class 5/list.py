# LIST CONTINUE
# RECAP

cars = ['Indus Corolla', 'Swift', 'Alto', 'Grande', 'Mira']
cars.append("Coure")
cars[2] = 'Cultus'
cars.insert(2,'Suzuki')
cars.pop()  # LAST ELEMENT REMOVE
cars.pop(5) # INDEXX 1 ELEMENT WILL BE REMOVED

cars.remove('Swift')   # REMOVE WITH EXACT KEY MATCH

print(cars)

cars_2 =['Audi','BMW','KIA']
cars.extend(cars_2)
# EXTEND
print(cars)

# CLEAR LIST -> EMPTY THE WHOLE LIST
# cars.clear()
# print(cars)

cars.sort()                # A -> Z  (numbers: small -> big)
print(cars)
cars.sort(reverse=True)    # Z -> A  (numbers: big -> small)
print(cars)


# COPY A LIST
cars_copy = cars
print(cars_copy.pop())     # removes from BOTH (same list)
print(cars_copy)
print(cars)  


# # --- copy() makes a real, separate copy ---
cars_copy = cars.copy()
cars_copy.append('Range Rover')
print(cars)                # unchanged
print(cars_copy)

print(len(cars))
print(len(cars_copy))
print(type(len(cars))) 
