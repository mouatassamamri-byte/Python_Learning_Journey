import random
secret_number = random.randint(1,100)
attempts = 0
for attempts in range(1,6) :
        guesse = int(input("guess a number between 1 and 100 : "))
        if guesse > secret_number :
            print ("your guesse is too high...")
            print ("your remaining attempts is : ", attempts)
        elif guesse < secret_number :
            print ("your guesse is too low...")
            print ("your remaining attempts is : ", attempts)
        elif guesse == secret_number :
            print ("you win Congratulations...")
            break
else :
    print (" Game over ! you lost ...","the secret number is : ",secret_number)

