# count = 1
# while count <=5:
#     print("hello",count)
#     count += 1 #updation


#print 1 to 5 number
# i = 1
# while i<=5:
#     print(i)
#     i+=1


#print number from 1 to 100.
# i=1
# while i<=100:
#     print("Numbers is =",i)
#     i+=1

# print numbers from 100 to 1.
# i = 100
# while i>=1:
#     print(i)
#     i-=1

# print the multiplication table of a number n

# n = int(input("Enter numbers = "))
# i = 1
# while i <= 10:
#     print("Table of ",n*i)
#     i += 1
# print(type(i))

# print the elements of the following list using a loop
#[1,4,9,16,25,36,49,64,81,100]

# list = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# idx = 0
# while idx < len(list):
#     print(list[idx])
#     idx += 1

# heros = ["ironman", "shaktiman", "thor", "batman", "superman"]
# idx = 0
# while idx < len(heros):     jb hum list, tuples, dictionary ke ek ek item ke uper jate hai to use traverse krna kahte hai 
#     print("index of = ",heros[idx])
#     idx += 1
# print(type(heros))

#Search for a number X in this tuple using loop
# (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)  () tuple

nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 36)
x = 36

i = 0 # initialization
while i < len(nums):
    if(nums[i] == x):
        print("FOUND at idx",i)
    else:
        print("Finding...")
    i += 1





