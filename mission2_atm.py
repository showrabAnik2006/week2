Money_Account_Balance=25000
pin=1234
i=1
while i<4:
    user_pin=int(input("Enter your pin: "))
    if user_pin==pin:
        print("Welcome to ATM")
        print("Your account balance is ",Money_Account_Balance)
        print(f"You enter your pin correctly in {i} attempts")
        x=int(input("Enter the amount to withdraw: "))
        if x>Money_Account_Balance:
            print("Insufficient Balance")
        elif x>20000:
            print("You can not withdraw 20000 at a time")
        elif x%500!=0:
            print("you can not withdraw this.Because ATM only gives 500,1000 notes.Please enter the amount in multiples of 500")
        elif x<=0:
            print("Invalid Amount")
            break
        else:
            one_thousand_notes=x//1000
            five_hundred_notes=(x%1000)//500
            Money_Account_Balance=Money_Account_Balance-x
            print(f"Your transaction is successful. You have withdrawn {x} rupees,and One thousand notes={one_thousand_notes},Five hundred notes={five_hundred_notes} and your remaining balance is {Money_Account_Balance}")
            print(f"Are you want to continue your transaction? (yes/no)")
            user_choice=input()
            if user_choice=="yes":
                print("how much amount you want to withdraw?")
                withdraw_amount=int(input())
                if withdraw_amount>Money_Account_Balance:
                    print("Insufficient Balance")
                    break
                else:
                    if withdraw_amount%500==0:
                        one_thousand_notes=withdraw_amount//1000
                        five_hundred_notes=(withdraw_amount%1000)//500
                        Money_Account_Balance=Money_Account_Balance-withdraw_amount
                        print(f"Your transaction is successful. You have withdrawn {withdraw_amount} rupees,and One thousand notes={one_thousand_notes},Five hundred notes={five_hundred_notes} and your remaining balance is {Money_Account_Balance}")
                    else:
                        print("you can not withdraw this.Because ATM only gives 500,1000 notes.Please enter the amount in multiples of 500")
            else:
                print("Thank you for using our ATM")
    else:
        if i==3:
            print("Your account is blocked due to 3 invalid attempts")
            break
        else:
            print("Invalid pin,you have ",3-i," attempts left")
            i+=1
