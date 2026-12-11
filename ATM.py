pin=1234
balance=10000
max_attempts=3
attempts=0

while True:
    pin_enter=int(input("Enter Pin: "))

    if pin==pin_enter:
        print("Login Successful")

        while True:
            print("1. Check Balance\n2. Withdraw Money\n3. Deposit Money\n4. Change PIN\n5. Exit")
            choice=int(input("Enter Your Choice: "))

            if choice==1:
                print(f"Balance: {balance}")

            elif choice==2:
                print("Withdraw Balance: ")
                with_amount=int(input("Enter Withdraw Amount: "))

                if with_amount<=0:
                    print("Invalid Withdraw Amount")
                elif with_amount>balance:
                    print("Insufficient Balance")
                else:
                    balance-=with_amount
                    print("Balance Updated")
                    print(f"Updated Balance: {balance}")

            elif choice==3:
                print("Deposit Money: ")
                dep_money=int(input("Enter Deposit Amount: "))

                if dep_money<=0:
                    print("Invalid Deposit Amount")
                else:
                    balance+=dep_money
                    print("Money Updated")
                    print(f"Updated Balance is: {balance}")

            elif choice==4:
                print("Change Pin")
                check_pin=int(input("Enter old pin: "))

                if check_pin==pin:
                    pin=int(input("Enter Your New Pin: "))
                    print("PIN Update")
                else:
                    print("Wrong Pin")

            elif choice==5:
                print("Thankyou For Coming: ")
                break

            else:
                print("Invalid Choice Choose between 1 To 5: ")

        break

    else:
        attempts+=1

        if attempts==max_attempts:
            print("Account Locked")
            break
        else:
            print("Incorrect PIN")
