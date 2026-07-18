#first method
def calc_sum(a, b):
    sum = a + b
    print(sum)
    return sum

add = int(input("Enter a number a and b: "))
# calc_sum(5, 109)

print("Sum =", calc_sum(sum))

# def calc_sum(a, b):
#     return a + b

# sum = calc_sum(24, 45)
# print("Sum of a and b :", sum)

def factorial(num):
    fact = 1
    for i in range(1, num + 1):
        fact *= i

    return fact 

number = int(input("Enter a number: "))

print("factorial =", factorial(number))