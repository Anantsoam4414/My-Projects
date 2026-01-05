# count = 1
# while count <= 5:
#     print("Hello World")
#     count += 1

# i = 1
# while i <= 5:
#  print("Anant Soam", i)
#  i+=1

# #print numbers from 1 to 100
# i = 1
# while i <= 100:
#     print(i)
#     i += 1  
# print("Done")

#print numbers from 100 to 1
# i = 100
# while i >= 1:
#     print(i)
#     i -= 1
# print("Done")

#print multiples table of a number n.

# n = int(input("Enter the number: "))
# i = 1
# while i <= 10:
#    print(n * i )
#    i += 1

#qs4

# nums = [1,4,9,16,25,36,49,64,81,100]
# #trverse
# i = 0
# while i < len (nums):
    
#         print(nums[i])
#         i += 1
# #use of break statement

# use of continue statement
# i = 1
# while i <= 10:
#     if (i%2 != 0):
#         i += 1
#         continue#skip the rest of the code in the loop for this iteration only
#     print(i)
#     i += 1

#for loops

# list = [5,7,48,6,9]
# for item in list:
#     print(item)
# else:
#     print("done")

# str = "AnantSoam"
# for char in str:
#     if char == 'S':
#         print("S found")
#         break
#     print(char) 
# else:
#     print("done")0


# num = [1,4,9,16,25,36,49,64,81,100]
# x = 49  
# for item in num:
#     if item == x:
#         print("found",x)
#         break
# else:
#     print("not found")

# #range function
# for el in range (5):
#     print(el)

# for wl in range (2,10):
#     print(wl)    

# for i in range (100,0,-1):
#     print(i)

# n multiples table of a number n.

# n = int(input("Enter the number: "))
# for i in range (1,11):
#     print(n * i )  
# 
# for i in range (5):
#     pass

# print("done")

#sum of first n natural numbers

n = 5
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1

print(fact)