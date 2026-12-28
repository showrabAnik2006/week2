total_seats = 40
total_buys = 0
total_sells=0
while True:
        print("Welcome to the Student Result Management System")
        print("Please select an option:")
        print("1. buy ticket")
        print("2. View available tickets")
        print("3. view today's collection")
        print("4. Exit")
        
        choice = input("Enter your choice (1/2/3/4): ")
        
        available_tickets = 40-total_buys
        ticket_price = 800
        
        if choice == '1':
            x=int(input("Buying ticket...How many tickets do you want to buy? "))
            
            if x>available_tickets:
                print("Sorry, not enough tickets available.")
            elif x>=5:
                y=input("enter the type ")
                available_tickets -= x
                total_buys += x
                if y=="student":
                    sell_amount=((ticket_price-(ticket_price*0.2))*x)-100
                    total_sells+=sell_amount
                    print(f"Total price after 20% discount for student is: {sell_amount}")
                elif y=="baby":
                    sell_amount=((ticket_price-(ticket_price*0.5))*x)-100
                    total_sells+=sell_amount
                    print(f"Total price after 50% discount for baby is: {sell_amount}")
                                
                else:
                    sell_amount=(ticket_price*x)-100
                    total_sells+=sell_amount
                    print(f"Total price for generel: {sell_amount}")
                print(f"You have successfully bought {x} tickets.")
                print(f"Remaining tickets: {available_tickets}")
            else:
                y=input("enter the type ")
                available_tickets -= x
                total_buys += x
                if y=="student":
                    sell_amount=(ticket_price-(ticket_price*0.2))*x
                    total_sells+=sell_amount
                    print(f"Total price after 20% discount for student is: {sell_amount}")
                elif y=="baby":
                    sell_amount=(ticket_price-(ticket_price*0.5))*x
                    total_sells+=sell_amount
                    print(f"Total price after 50% discount for baby is: {sell_amount}")
                
                else:
                    sell_amount=ticket_price*x
                    total_sells+=sell_amount
                    print(f"Total price for generel: {sell_amount}")
                print(f"You have successfully bought {x} tickets.")
                print(f"Remaining tickets: {available_tickets}")

        elif choice == '2':
            print(f"Available tickets: {available_tickets}")
        elif choice == '3':
            print(f"Today's collection: {total_buys} tickets sold.")
            print(f"Total sells amount: {total_sells}")
        elif choice == '4': 
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")
print("\n")