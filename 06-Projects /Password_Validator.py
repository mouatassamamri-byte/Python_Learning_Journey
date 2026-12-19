while True :
    password =input('enter a new password : ')
    letter = False
    space = False
    character = False
    number = False
    upper_case = False
    lower_case = False
    for char in password :
        if char.isspace():
            space = True
        if char.isalpha():
            letter = True
        if char.isdigit():
            number = True
        if not char.isalnum() and not char.isspace():
            character = True
        if char.isupper():
            upper_case = True
        if char.islower() :
            lower_case = True
    if len(password)<8 :
        print("password must be at least 8 characters long. Please try again.")
    if not letter :
        print ("please enter a leter in your password :")
    if not number :
        print("please enter a number in your password :")
    if space :
        print ("please do not use spaces in your password :")
    if not upper_case :
        print("please enter an uppercase letter in your password ")
    if not lower_case :
        print ("please enter a lowercase letter in your password :")
    if not character :
        print ("please enter a character in your password :")
    if (len(password)>=8 and letter and number and not space and upper_case and lower_case and character):
        print ("great you finaly end your password _-_")
        break

