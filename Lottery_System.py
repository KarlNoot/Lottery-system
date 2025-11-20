try:
    purchased_tickets = []
    import random
    from colorama import Fore, Back
    winning_ticket = random.randint(1,1000)

    # I define a function
    def determine_winner(bought_ticket):
     """Determines if the client won or not.
     
     Args
     Ticket (int): Purchased ticket.
     
     Returns
     Boolean: true if won, else if not won
     
     """
     if winning_ticket in bought_ticket:
        print("You won")
     else:
        print("You didn't win, better luck next time")
    
        
        return True
    
    print("Welcome to Don Panchito Lottery")
    # I make a loop with the while keyword
    while True:
        print("Would you like to buy a ticket?")
        decision = input()
        if decision.lower() == "no":
            break
        else:
            print("Which ticket do you want to buy?")
            desired_tickets = int(input())
            # Adds the purchased tickets to the list
            purchased_tickets.append(int(desired_tickets))
    # Raffle result
    amount = 50 * len(purchased_tickets)
    print(f"Total to pay: {amount }")

    print("Raffle results")
    print("---------------------------------")
    print(f"The winning ticket is {winning_ticket}")
    determine_winner(purchased_tickets)
except ValueError:
    print("Please enter a valid character")