##### if else condition #####

# 1 ---- Example...Simple login page.
email = input("Enter your email :")
passwd = input("Enter your password :")

if email == "ramji@gmail.com" and passwd == "12345":
    print("welcom")
else:
    print("Incorrect credentials")


# 2 ---- Example.
email = input("Enter your email :")
passwd = input("Enter your password :")

if email == "ramji@gmail.com" and passwd == "12345":
    print("welcom 1st loggin")
elif email == "ramji@gmail.com" and passwd != "12345":
    print("Password incorrect")
    passwd = input("Pls re-enter password :")
    if passwd == "12345":
        print("Finally logged In")
    else:
        print("Password still incorrect")
else:
    print("Incorrect credentials")


# 3 ---- Example.
email = input("Enter email : ")

# - Neasted loop
if '@gmail.com' in email:
    password = input("Enter password : ")

    if email == "r@gmail.com" and password == "123":
        print("welcome")

    # elif condition
    elif email == "r@gmail.com" and password != "123":
        print("password in incorrect")
        password = input("Enter again passwd :")
        if password == "123":
            print("final correct passwd")
        else:
            print("still incorrect")
    else:
        print("Incorrect credential")
else:
    print("Check your mail pls")