# a = 10
# b = 12
# temp = a
# a = b       
# b = temp
# print("After swapping: a =", a) 
# print("After swapping: b =", b)
#with out third variable
a = 10
b = 12  
a, b = b, a
print("After swapping: a =", a)     
print("After swapping: b =", b)