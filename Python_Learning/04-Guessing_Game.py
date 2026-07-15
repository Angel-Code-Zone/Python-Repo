##### The Guessing Number Game #####
'''
# Print random number
import random
number = random.randint(1,100)
print(number, "number printed randomaly")

# Print range function
num0 = list(range(1,20))
num1 = list(range(10))
num2 = list(range(1,15,3))
print(num0)
print(num1)
print(num2)
'''

# import random librerie for guessing number game
import random
num1 = random.randint(1,100)

# Take the input from user
guess = int(input("Guess the number : "))
counter = 1

# Used while looped
while guess != num1:
    if guess > 100:
        print("Guess the number between 1 - 100 pls.")
    elif guess < num1:
        print("Guess higher number")
    else:
        print("Guess Lower number")
    guess = int(input("Guess the number again : "))
    counter+=1
print("You guess the", num1, "correct number in ", counter, "attempts.")