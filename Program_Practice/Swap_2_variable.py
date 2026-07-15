##### Swap two variables #####

# Example 1- 1Swap the variable using temp variable
# Input two variable
var1 = input("Enter the 1st variable : ")
var2 = input("Enter the 2nd variable : ")
# Dispaly the original value
print(f"Original variable : var1 = {var1}, var2 = {var2}")
print("Original variable : var1 = {}, var2 = {}".format(var1, var2),'\n')
# Swap the variable using temp variable
temp = var1
var1 = var2
var2 = temp
# Display the swapped variables.
print(f"Swapped variable : var1 = {var1}, var2 = {var2}")
print("Swapped variable : var1 = {}, var2 = {}".format(var1, var2),'\n')

# Example 2- 1Swap the variable without temp variable
# Input two variable
var1 = input("Enter the 1st variable : ")
var2 = input("Enter the 2nd variable : ")
# Dispaly the original value
print(f"Original variable : var1 = {var1}, var2 = {var2}")
print("Original variable : var1 = {}, var2 = {}".format(var1, var2),'\n')
# Swap the variable without temp variable
var1, var2 = var2, var1

# Display the swapped variables.
print(f"Swapped variable : var1 = {var1}, var2 = {var2}")
print("Swapped variable : var1 = {}, var2 = {}".format(var1, var2),'\n')