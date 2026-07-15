##### String Manipulation #####
'''
String -> string are sequence of characters.
        In python specifically, string are a sequence of Unicode Characters.
    Pls check once Unicode -> https://docs.python.org/3.3/howto/unicode.html
'''
# 1- Crating string
# 2- Accessing string
# 3- Adding Chars to string
# 4- Editing string
# 5- Deleting string
# 6- Operations on string
# 7- String functions

# 1- Crating string
c = 'Hello'
print(c,'\n')

c = """Hello""" # muilti line strings
print(c,'\n')

c = str('Hello')
print(c,'\n')

# 2- Accessing string --> Access substring from a string
c = 'Hello'
print(c,'\n')
print(c[0],'\n')
print(c[5],'\n') # it will through an error bcz of out of index char.

# Types of indexing
# Positive indexing
c = 'Hello'
print(c[0],'\n')
print(c[5],'\n') # it will through an error bcz of out of index char.

# Negative indexing
c = 'Hello'
print(c[-1],'\n')
print(c[-6],'\n') # it will through an error bcz of out of index char.

# Slicing --> more convenient to indexing
c = " Hello World"
print(c,'\n')
print(c[0:9],'\n')
print(c[3:],'\n')
print(c[:4],'\n')
print(c[:],'\n')
print(c[0:6:2],'\n')
print(c[0:8:3],'\n')
print(c[0:6:-1],'\n') # Empty o/p bcz (-) step wont work with (+) index.
print(c[-5:-1:2],'\n')
print(c[::-1],'\n') # It will reverse the string
print(c[-1:-5:-1],'\n') # it will give us reverse o/p

# 4- Editing string
# we wont be able to edit string.

# 5- Deleting string
c = "Hello"
print(c)                    # Hello
del c
print(c,'\n')               # Error: name 'c' is not defined
# ---------------------------
c = "Hello"
del c
print('c' in locals(),'\n') # False
# ---------------------------
a = [10, 20, 30]
del a[1]
print(a,'\n')               # [10, 30]

# 6- Operations on string
# 1 - Arithmetic Operation
# 2 - Relational Operation
# 3 - Logicaal Operation
# 4 - loops on String
# 5 - Membership Operation

# 1 - Arithmetic Operation
print("Hello"+"World",'\n')
print("Hello"+"-"+"World",'\n')
print("@$"*20,'\n')
print("Hello"*4,'\n')

# 2 - Relational Operation
print("Hello" == "World",'\n')
print("Hello" != "World",'\n')
print("Mumbai" > "Pune",'\n')
print("Goa" < "Kolkata",'\n')
print("kol" == "KOL",'\n')

# 3 - Logicaal Operation (" " --> False) & ("Something" --> true)
print("Hello" and "World",'\n')
print(" " and "World",'\n')
print("Hello" or "World",'\n')
print(" " or "World",'\n')
print(not "World",'\n')
print(not " ",'\n')

# 4 - loops on String
c = "Hello World"
for i in c:
    print(i,'\n')
#----------------
for i in c[2:5]:
    print(i,'\n')
#----------------
for i in c[2:9:2]:
    print(i,'\n')
#----------------
for i in c[::-1]:
    print(i,'\n')

# 5 - Membership Operation
c = "Hello World"
print("H" in c,'\n')
print("h" in c,'\n')
print("World" not in c,'\n')

# 7- String functions
# Common functions -> len, max, min, sorted

c = "India"
print(len(c),'\n')         # length function
print(max(c),'\n')         # max function
print(min(c),'\n')         # min function
print(sorted(c),'\n')  # sort function (Assending order)
print(sorted(c,reverse=True),'\n')  # sort reverse function (Decending order)

# Capitalize / Title / Upper / Lower / Swapcase
# This function can only applicable on strings

c = "it is raining today"
print(c.capitalize(),'\n')  #   Capitalize function
print(c.title(),'\n')       #   Title function
print(c.upper(),'\n')       #   Upper function
print(c.lower(),'\n')       #   Lower function
# --------------------------------------------
a = "InDia"
print(a.swapcase(),'\n')    #   Swapcase

# Count function
c = "it is raining today"
print(c.count("a"),'\n')    # Count function
print(c.count("ing"),'\n')  # Count function
print(c.count("x"),'\n')    # Count function

# Find / Index function
c = "it is raining outside"
print(c.find("i"),'\n')     # find function
print(c.find("a"),'\n')     # find function
print(c.find("x"),'\n')     # (-1) means not available
# -------------------------
print(c.index("i"),'\n')    # index function
print(c.index("a"),'\n')    # index function
print(c.index("x"),'\n')    # it will show an error

# endswith / startswith function
c = "it is raining outside"
print(c.endswith("side"),'\n') # endswith function
print(c.endswith("is"),'\n')   # endswith function
print(c.endswith("abc"),'\n')  # endswith function
# -----------------------------------------------
print(c.startswith("it"),'\n')  # endswith function
print(c.startswith("out"),'\n') # endswith function
print(c.startswith("abc"),'\n') # endswith function

# format function
a = "hello my name is {} and I am {}"
b = "hello my name is {1} and I am {0}"
c = "hello my name is {age} and I am {name}"
d = "hello my name is {weight} and I am {weight}"
print(a.format("Ram", 30),'\n')
print(b.format("Ram", 30),'\n')
print(c.format(name ="Ram", age = 30),'\n')
print(d.format(name ="Ram", age = 30, weight = 50),'\n')

# isalnum / isalpha / isdecimal / isdigit / isidentifier
print("FLAT20".isalnum(),'\n')      # isalnum
print("FLAT20&".isalnum(),'\n')     # isalnum
print("Python3".isalnum())          # True
print("Python 3".isalnum())         # False (space)
print("Python_3".isalnum())         # False (_)
print("12345".isalnum())            # True
print("".isalnum(),'\n')            # False (empty string)
# -----------------------------
print("FLAT".isalpha(),'\n')        # isalpha
print("FLAT20".isalpha(),'\n')      # isalpha
print("Python".isalpha())           # True
print("Python3".isalpha())          # False
print("Python!".isalpha())          # False
print("Python Code".isalpha())      # False (space)
print("".isalpha(),'\n')            # False
# -----------------------------
print("5.66".isdecimal(),'\n')      # isdecimal
print("5.6".isdecimal(),'\n')       # isdecimal
print("56".isdecimal())             # False
print("56a".isdecimal())            # True
print("5.6".isdecimal())            # False
print("-56".isdecimal(),'\n')       # False
# -----------------------------
print(str(5.66).isdigit(),'\n')     # isdigit
print("5".isdigit(),'\n')           # isdigit
print("5.6".isdigit(),'\n')         # isdigit
print(str(5.66).isdigit())          # False
print(str(5).isdigit())             # True
print("5.6".isdigit())              # False
print("56".isdigit(),'\n')          # True
# -----------------------------
print("Hi hey".isidentifier())  # isidentifier
print("Hi_hey".isidentifier())  # isidentifier
print("Hello".isidentifier())   # isidentifier
print("abc123".isidentifier())       # True
print("_abc".isidentifier())         # True
print("123abc".isidentifier())       # False (starts with digit)
print("abc-def".isidentifier())      # False (- not allowed)
print("abc def".isidentifier(),'\n') # False (space not allowed)
# -----------------------------
import keyword
print("if".isidentifier())           # True
print(keyword.iskeyword("if"),'\n')  # True

# split function
# it is very important
C = "who is the pm of india"
print(C.split(),'\n')
print("who is the pm of india".split("pm"),'\n')
print("who is the pm of india".split("i"),'\n')
print("who is the pm of india".split("x"),'\n')
print("a,b,c".split(","))      # ['a', 'b', 'c']
print("abc".split("x"))        # ['abc']
print("one two".split())       # ['one', 'two']

# Join Function
s = " "
e = "-"
c = "who is the pm of india"
print(s.join([c]),'\n')
print(s.join(c),'\n')
print(e.join([c]),'\n')

# Replace Function
a = "Hi my name is Rakesh"
b = a.replace("Rakesh", "Ramji")
print(a)  # Original string
print(b)  # Modified string
print(a.replace("Rakesh", "Raja"),'\n') # Modified string
# -------------------------------
w = "Rakesh Rakesh Rakesh Rakesh Rakesh"
q = w.replace("Rakesh", "Ramji", 4)
print(w)
print(q,'\n')   # Modified string

# Strip Function
name = "         Ram          "
print(name)                 # Original string
print(repr(name))           # Original string
print(name.lstrip())        # Remove spaces from left
print(name.rstrip())        # Remove spaces from right
print(name.strip(),'\n')    # Remove spaces from both sides