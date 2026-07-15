##### Python print function #####
# Python is case sensitive programming language
print("Indian", 'Rakesh', "'Nepal'",'\n')
print (5,'\n')
print (6.5,'\n')
print(False,'\n')
print ("Indian", 5, True,'\n')
print("Indian", 'Rakesh', "'Nepal'", sep='/',end='\n')

print ("Ram")
print(12345,'\n')
#---------------------
print ("Ram", end=' ')
print(12345,'\n')


##### Python Data Types #####
# Basic types - (integer, float, complex, boolean, string)
# Container types - (List, Tuples, Sets, Dictionary)
# User-deined types - Class

# Basic types - (integer, float, complex, boolean, string)
print(5) # integer
print(100000000000000000000000000000000000)
print (1e309,'\n')

print (4.5) # float
print(100000000000000.00000000000000000000)
print(1.7e308,'\n')

print(True) # boolean
print (False, '\n')

print(4+5j, '\n') # complex

print ('Indian') # string
print("Nepal")
print("""India""", '\n')

# Container types - (List, Tuples, Sets, Dictionary)
print([1,2,3,4], '\n') # list

print((1,2,3,4), '\n') # tuple

print({1,2,3,4}, '\n') # sets

print({"Name":"Rakesh", "Age":30, "gender":"Male"}, '\n') # dictionary

##### Python Variable #####
Name = 'india'
print(Name,'\n')

Name = 'Hello world'
print(Name,'\n')

print(Name,'\n') # here it will take most recent valuse

# Special syntax
a=5; b = 6; c = 7
print(a)
print (b)
print (c)
print("a","b","""c""", '\n')

a,b,c = 5,6,7
print(a)
print (b)
print (c)
print("a","b","""c""", '\n')

a = b = c = 5
print(a)
print (b)
print (c)
print("a","b","""c""", '\n')

##### Keywords & Identifiers (pre-defines 33 keywords) #####
# Keywords
import keyword
print(keyword.kwlist,'\n')
# output - ['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']

# Identifiers
# 1. - can only start with an alphabet or _ (underscore)
# 2. - Followed by 0 or more letter, _ and digits
# 3. - keywords cannot be used as an identifiers

##### Input function #####
num1 = (input("1st Num :"))
num2 = (input("2st Num :"))
result = num1 + num2
print(result,'\n')

num1 = int (input("1st Num :"))
num2 = int (input("2st Num :"))
result = num1 + num2
print(result,'\n')

##### Literals #####
# 1. - Numeric literals
# 2. - String literals
# 3. - Boolean literals
# 4. - Special literals
# 5. - Complex Literal

# 1. - Numeric literals
a = 0b1010 # Binary Literals
b = 100 # Decimal Literal
c = 0o310 # Octal Literal
d = 0x12c # Hexadecimal Literal
print(a, b, c, d,'\n')

#-String literals
float_1 = 10.5
float_2 = 1.5e2
float_3 = 1.5e-3
print(float_1, float_2, float_3,'\n')

#-Complex Literal
x = 3.14j
print(x, x.imag, x.real,'\n')

# 2. - String literals
string = 'This is Python'
print(string,'\n')

strings = "This is Python"
print(strings,'\n')

char = "C"
print(char,'\n')

multiline_str = """This is a multiline string with more than one line code."""
print(multiline_str,'\n')

unicode = u"\U0001f600\U0001F606\U0001F923"
print(unicode,'\n')

raw_str = r"raw \n string"
print(raw_str,'\n')

# 3. - Boolean literals
a = True + 4
b = False + 10
print("a:", a,'\n')
print ("b:", b,'\n')

# 4. - Special literals
a = None
print(a,'\n')

##### Operators #####
# 1- Arithmatic Operators
# 2- Comparison Operators
# 3- Logical Operators
# 4- Bitwise Operators
# 5- Assignment Operators
# 6- Identity Operators
# 7- Membership Operators

# 1- Arithmatic Operators
x = 5
y = 2
print (x + y,'\n') # Addition
print (x - y,'\n') # Subtraction
print (x * y,'\n') # Multiplication
print (x / y,'\n') # Division
print (x % y,'\n') # Modulus
print (x ** y,'\n') # Power off
print (x // y,'\n') # Integer division

# 2- Comparison Operators
x = 5
y = 2
print (x > y,'\n')
print (x < y,'\n')
print (x >= y,'\n')
print (x <= y,'\n')
print (x == y,'\n')
print (x != y,'\n')

# 3- Logical Operators
x = True
y = False
print (x or y,'\n')
print (x and y,'\n')
print (not y,'\n')
print (not x,'\n')

# 4- Bitwise Operators (Binary Operation)
x = 2
y = 3
print (x & y,'\n')
print (x | y,'\n')
print (x >> y,'\n')
print (x << y,'\n')
print (~x,'\n')
print (~y,'\n')

# 5- Assignment Operators
# a++ / ++a will not work in python.
a = 3
print(a,'\n')

a += 3 # a = a + 3
print(a,'\n')

# 6- Identity Operators
a = 3
b = 3
print("both are same", a is b,'\n')

a = "Hello"
b = "Hello"
print("both are same", a is b,'\n')

a = [1,2,3]
b = [1,2,3]
print("both are not same", a is b,'\n')

a = "Hello-world"
b = "Hello-world"
print("both are not same", a is b,'\n')

# 7- Membership Operators
x = "Delhi"
print("D" not in x,'\n')
print("D" in x,'\n')

x = (1,2,3,4)
print(5 in x,'\n')
print(5 not in x,'\n')