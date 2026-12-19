print("WELCOME TO ATM")
print ("1.check_the_balance")
print ("2.deposit money")
print ("3.withdrow money")
print("exit")
balance = float(input("please enter your balance : "))
while True :
 choice = input("enter your choice : ")
 if choice == "1" :
    print ("your current balance is : ",balance)
 elif choice == "2" :
    print ("how much money they want to deposit ??")
    deposit = float(input("your deposit is : "))
    balance = balance + deposit
    print (" your new deposit balance is : ", balance)
 elif choice == "3" :
    print ( " how much money they want to withdrow ?? ")
    withdrow = float(input("your withdrow is : "))
    if withdrow <= balance :
        balance = balance - withdrow
        print ("your new withdrow balance is : ",balance )
    else :
        print ("you have not deposit money...")
 elif choice == "4" :
    break
 else :
     print ( "envalid choice pleas try again..." )
