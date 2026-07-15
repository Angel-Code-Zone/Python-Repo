##### Break & Continue & Pass condition #####

# Break Statement
# 1 ---- Example
for i in range(1,10):
    if i == 5:
        break
    print(i)

# 2 ---- Example
print("1st number must be bigge than 2nd number")
num1 = int(input("Enter 1st number : "))
num2 = int(input("Enter 2nd number : "))
for i in range(num1):
    if i == num2:
        break
print(i)

# Continue Statement
# 1 ---- Example
for i in range(1,11):
    if i == 5:
        continue
    print(i)
    print("Hello")

# Pass Statement
# 1 ---- Example
for i in range(1,11):
    pass