# name = input("Enter Name: ")
# age = input("Enter Your age: ")
# print("My name is:",name)
# print("My age is:", age)

# .......\

# name = "yogesh"
# age = 20
# price = 25.55
# age2 = age

# print("My name is: ",name)
# print("My age is: ",age)
# print(age2)

# relational operators
# a = 50
# b = 20

# print(a == b) #false
# print(a != b) #true
# print(a >= b)#true
# print(a <= b) #false

#input// -> input always return string value // but can i change value int()

# name = input("Enter Your Name: ")
# age = int(input("Enter age Name: "))
# print("Welcome ", name)
# print("Welcome ", age)
# print(type(name))
# print(type(age))

#practice question
#question -> wap to input 2 numbers & print their sum

# first = int(input("Enter first no.: "))
# second = int(input("Enter second no.: "))
# third = first + second 
# print("Sum of first and second no.:",third)

#Question 2 -> WAP to input side of a square and print its area

#Area = side * side

# side = float(input("Enter square side: "))

# print("Area of square: ",side * side) # side**2 bhi kr skte hai

# Question 3 -> WAP to input 2 floating point number and print their average 

# first = float(input("First floating no: "))
# second = float(input("Second floating no: "))

# print("Avg =", (first + second)/2)

# Question 4 -> WAP to input 2 int numbers, a and b print true if a greater than or equal to b, if not print False

# a >= b -> True
# a = int(input("Enter First no: "))
# b = int(input("Enter Second no: "))

# print(a >= b)

#   -------- Lecture 2-------

# strings 

# str1 = "Yogesh"
# str2 = "Verma"
# final_str = str1 + " " + str2  #space and special char bhi lenght me count hoga 
# print(final_str) # it is concatenation 2 string ko add krna
# print(len(final_str))

# ------Slicing ------ Accessing parts of a string
# str = "YogeshVerma"
# print(str[1:5]) # done
 
#   CONDITIONAL STATEMENTS ------

# if elif else (syntax)

# if (condition):
#     statement1
# elif(condition):
#     statement2
# else:
#     statementN

# age = 10

# age = int(input("Enter your age: "))

# if(age >= 18):
#     print("can vote")
#     print("can drive")
# else:
#     print("cannot vote")

# light = "red"

# light = input("Enter Colour: ")
# if(light == "red","RED"):  # jo hm if and elif ke 1 tab ya 4 spaces dete hai usko "indentation " kahte hai
#     print("Stop")
# elif(light == "green"): # elif tabhi chalega jb if statement false hoga  ,  if and elif kitni hi bar likh skte hai lekin else bs ek baar hi likhenge wo bhi last me 
#     print("go")
# elif(light == "yellow"):
#     print("look")
# else: 
#     print("colour doesnt exist")

# Lecture 3 

# List -> a built-in data type that stores set of values

# marks = [23,45,67,76]  jo [] is brashes me hoga wo list hai
# student = ["Karan", 85,"Delhi"]

# ex->
# student = ["Yogesh", 19, " BCA","Dgspgc"] 
# print(student)

# append->  Value ko list me add krna...
# list = [1,2,3]
# list.append(4)
# print(list)
# print(type(list))

# tuple = (1,2,3,4) -> jo isme () hota hai wo tuple kahlata hai
# tup = (2,5,4,7)
# print("Value of index: ",tup[3])
# tup[0] = 8 not allowed in tuples but allowed in list 
# tup = (1,)
# print(tup)
# print(type(tup))

# Question 1
# WAP to ask the user to enter names of their 3 favorite movies & store them in a list
# movies = []
# mov1 = input("Enter 1st movies: ")  mov = input("Enter 1st movies: ") 
# mov2 = input("Enter 2nd movies: ")  movies.append(mov)
# mov3 = input("Enter 3rd movies: ")  mov = input("Enter 1st movies: ") 
                                    # movies.append(mov)

# movies.append(mov1)                 mov = input("Enter 1st movies: ") 
# movies.append(mov2)                 movies.append(mov)
# movies.append(mov3)                   print(movies) ->    are same
# print(movies)
# print(type(movies))

# next method

# movies = []
# movies.append(input("Enter 1st movies: "))
# movies.append(input("Enter 2nd movies: "))
# movies.append(input("Enter 3rd movies: "))
# print(movies)
