balance=100000
pin="2102"

def check_balance():
    print("Balance= ",balance)


def deposit_money():
    global balance
    money=int(input("enter the deposit money= "))
    balance+=money
    print(money, "deposited successfully")
    print("__________________________")

def update_pin():
    global pin
    new_pin=input("enter the new pin")
    confirm_pin=input("enter the confirm pin")
    if new_pin==confirm_pin:
        pin=new_pin
        print("pin updated successfully")
    else:
        print("pins do not match")

def withdraw_money():
    global balance
    money=int(input("enter the amount= "))
    if money<=balance:
        balance-=money
        print("money withdraw succesfully")
        print("______________________")
    else:
        print("insufficent funds")

entered_pin=input("PLEASE ENTER THE PIN= ")
if entered_pin==pin:

    while True:
        print("1.check balance")
        print("2.deposit money")
        print("3.withdraw money")
        print("4.exit")

        choice=input("enter the choice= ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit_money()

        elif choice == "3":
            withdraw_money()

        elif choice == "4":
            print("Thank you for using the ATM.")
            break

        else:
            print("Invalid choice.")
            break

else:
    print("Incorrect PIN. Access denied.")
