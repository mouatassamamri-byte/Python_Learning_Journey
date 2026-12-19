while True :
    password =input('enter a new password : ')
    letter = False
    space = False
    character = False
    number = False
    majuscule = False
    miniscule = False
    for char in password :
        if char.isalpha():
            letter =True
        if char.isdigit():
            number =True
        if not char.isalnum() and not char.isspace():
            character = True
        if char.isupper():
            majuscule =True
        if char.islower() :
            miniscule =True
        else :
            character =True
    if len(password)<8 :
        print("pleas rewright your password_-_")
    if not letter :
        print ("please enter a leter in your password :")
    if not number :
        print("pleas enter a number in your password :")
    if space :
        print ("pleas enter a space in your password :")
    if not majuscule :
        print("pleas enter a majuscule in your password ")
    if not miniscule :
        print ("pleas enter a miniscule in your password :")
    if not character :
        print ("pleas enter a character in your password :")
    if (len(password)>=8 and letter and number and not space and majuscule and miniscule and character):
        print ("great you finaly end your password _-_")
        break

