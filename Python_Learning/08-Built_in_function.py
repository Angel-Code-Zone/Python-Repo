##### Built in function #####

# 1 - Print Function --> To print anything.
print("Hello world")
print('12345')
print("""Rakesh Singh""")

# 2 - Input Function --> To take input from user.
input("Enter your name : ")
int(input("Enter your age : "))

num = int(input("Enter your number : "))
print(num)

# 3 - Type Function --> To check type of input.
# Integer
a = 3
print(type(a))
print(type(a).__name__,'\n')

# float
a = 3.5
print(type(a))
print(type(a).__name__,'\n')

# boolean
a = True
print(type(a))
print(type(a).__name__,'\n')

# ------------Integer--------------
print(int(6)) # --> int
print(int(6.9)) # --> float
print(int(6.010000)) # --> float
print(int(-6.9)) # --> float
# print(float(Hello)) # --> string (error)
print(float(True),'\n') # --> Boolean

# ------------float--------------
print(float(6)) # --> int
print(float(6.9)) # --> float
print(float(6.010000)) # --> float
print(float(-6.9)) # --> float
# print(float(Hello)) # --> string (error)
print(float(True),'\n') # --> Boolean

# ------------string--------------
print(str(6)) # --> int
print(str(6.9)) # --> float
print(str(6.010000)) # --> float
print(str(-6.9)) # --> float
print(str('Hello')) # --> string
print(str(True),'\n') # --> Boolean

# ------------list--------------
print(list([6])) # --> int
print(list([6.9])) # --> float
print(list([6.010000])) # --> float
print(list([-6.9])) # --> float
print(list(['Hello'])) # --> string
print(list([True]),'\n') # --> Boolean
# like wise tuple dictionary & others

# 4 - abs (absulate) Function --> To chek the modulus.
print(abs(5))
print(abs(-5))
print(abs(0.5))
print(abs(5.010),'\n')

# 5 - pow (power) Function --> To chek the power of any number.
print(pow(2,3))
print(pow(2,-3),'\n')

# 6 - MIN & MAX Function --> To chek MIN & MAX
# MIN
print(min([2,3,4,5,6]))
print(min("india"))
print(min("INdia"))
print(min("INDIA"),'\n')

# MAX
print(max([2,3,4,5,6]))
print(max("india"))
print(max("INdia"))
print(max("INDIA"),'\n')

# 7 - Round Function --> To chek rounds to the nearest integer.
c = 22/7
print(c)
print(round(c),'\n')

# 8 - divmod Function (x//y & x%y)
print(divmod(5,2),'\n')

# 9 - bin / oct / hex Function
print(bin(3))
print(oct(3))
print(hex(3),'\n')

# 10 - id Function
a = 3
print(id(a),'\n')

# 11 - ord Function --> To check ASCII value
print(ord('A'))
print(ord('a'),'\n')

# 12 - len Function --> To check length value
print(len("Rakesh"))
print(len([1,2,3,4]))
print(len("ram ji"),'\n')

# 13 - Sum Function
print(sum([1,2,3,4,5]))
print(sum({1,2,3,4,5}),'\n')

# 14 - help Function
print(help(sum))
print(help(print),'\n')