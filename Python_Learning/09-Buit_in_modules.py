##### Built in modules #####

# 1 - Math module
import math
print(math.pi)
print(math.e)
print(math.factorial(5))
print(math.ceil(6.3))
print(math.floor(6.9))
print(math.sqrt(100),'\n')

# 2 - random module
# 1 - Example
import random
print(random.randint(1,100),'\n') # every time new number

# 2 - Example
a = [1,2,3,4,5,6]
random.shuffle(a)
print(a,'\n')

# 3 - Example
a = [1,2,3,4,5,6]
b = random.sample(a, len(a))
print("Original:", a)
print("Shuffled:", b,'\n')

# 3 - time module
import time
print(time.time(),'\n')
print(time.ctime(),'\n')
#--------------------
print("Hello")
time.sleep(2)   # it will print world after 2 second.
print("world",'\n')

# 4 - time module
import os
print(os.getcwd(),'\n')
print(os.listdir(),'\n')