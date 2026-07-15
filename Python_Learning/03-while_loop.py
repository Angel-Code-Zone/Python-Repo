#### While loop condition #####

# 1 ---- Example...while loop condition
# if u dont know how manny time will loop run then use while loop

num1 = int(input("Enter num : "))
i = 1
while i<11:
    print(num1, "*",i, "=", num1 * i)
    i+=1
print(num1, "Table Printed successfully")