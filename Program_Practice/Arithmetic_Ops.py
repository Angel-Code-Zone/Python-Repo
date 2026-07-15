##### Arithmetic operations addition & division #####
'''
# 1-Example --> Generate a random number
import random
print(f"Random number: {random.randint(1, 100)}",'\n')

# 2-Example --> Addition of 3 numbers
num1 = int(input("Enter 1st number : "))
num2 = float(input("Enter 2nd number : "))
num3 = float(input("Enter 3rd number : "))
result = num1 + num2 + num3
print(f"sum: {num1} + {num2} + {num3}  = {result}")
print('Sum : ', num1,"+", num2,"+",num3,"=", result,'\n')

# 3-Example --> Division of 2 numbers
num1 = float(input("Enter dividend for division : "))
num2 = float(input("Enter divisor for division : "))
if num2 == 0:
    print("Error: Division by zero is not allowed")
else:
    result = num1 / num2
    print(f"sum: {num1} + {num2} = {result}")
    print("Division : ", num1,"/", num2,"=", result,'\n')

# 4-Example --> Convert kilometers to miles
kilometers = float(input("Enter distance in kilometers: "))

#---Conversion factor: 1 kilometer = 0.621371 miles
conversion_factor = 0.621371
miles = kilometers * conversion_factor
print(f"{kilometers} kilometers is equal to {miles} miles",'\n')

# 5-Example --> Convert Celsius to Fahrenheit.
celsius = float(input("Enter temperature in Celsius: "))

#---Conversion formula: Fahrenheit = (Celsius * 9/5) + 32
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius} degrees Celsius is equal to {fahrenheit} degrees Fahrenheit",'\n')

# 6-Example --> display calendar.
import calendar

year = int(input("Enter the year : "))
month = int(input("Enter the month : "))
cal = calendar.month(year, month)
print(cal)

# 7-Example --> Number is Positive, Negative or Zero
num = float(input("Enter a number : "))
if num > 0:
    print("Positive number")
elif num == 0:
    print("Zero number")
else:
    print("Negative number")

# 8-Example --> Check if Odd or Even Number
num = int(input("Enter a number : "))
if num % 2 == 0:
    print(num," is a even number",'\n')
else:
    print(num," is a odd number",'\n')

# 9-Example --> Check leap year
year = int(input("Enter a year : "))
# Divided by 100 means century year (ending with 00) Century year devided by 400 is leap year.
if (year % 400 == 0) and (year % 100 == 0):
    print("{0} is a leap year".format(year),'\n')
# Not divied by 100 means not a century year year divied by 4 is a lean year
elif (year % 4 == 0) and (year % 100 != 0):
    print("{0} is a leap year".format(year),'\n')
# if not divied by both 400 (century year) and 4 (not century year) then year isn't leap year
else:
    print("{0} is not a leap year".format(year),'\n')
# -------------------------------------------------------------------------
year = int(input("Enter a year: "))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")
'''
# 9-Example --> Check prime number
'''
Prime Numbers:- A prime number is a whole number that cannot be evenly divided by any other number
except for 1 and itself. For example, 2, 3, 5, 7, 11, and 13 are prime numbers because they
cannot be divided by any other positive integer except for 1 and their own value.
'''
num = int(input("Enter a number : "))
# define a flag variable
if num < 2:
    print(f"{num} is not a prime number")
else:
    flag = False
    # Check for factors
    for i in range(2, num):
        if num % i == 0:
            flag = True # if factor is found, set flag to true
            # break out of loop
            break
            # check if flag is true
    if flag:
        print(f"{num} is not a prime number")
    else:
        print(f"{num} is a prime number")

