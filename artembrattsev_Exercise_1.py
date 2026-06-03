# This function gets the number of tickets from the user
def get_tickets_remaining(remaining_tickets):

    print("Tickets remaining:", remaining_tickets)

    tickets = int(input("How many cinema tickets would you like to purchase? (1-4): ")) # updated question, specifying that customer buys specificly cinema tickets

    # Check if the number is valid
    if tickets < 1 or tickets > 4:
        print("You can only buy between 1 and 4 tickets.")
        return 0

    # Check if there are enough tickets left
    if tickets > remaining_tickets:
        print("Not enough tickets remaining.")
        return 0

    return tickets


# Controls ticket selling process
def main():

    total_tickets = 10 # ticket count decreased from 20 to 10
    buyer_count = 0 # variable buyer reassigned as buyers_count

    # Loop until all tickets are sold
    while total_tickets > 0:

        tickets_bought = get_tickets_remaining(total_tickets)

        # Only count valid purchases
        if tickets_bought > 0:
            total_tickets = total_tickets - tickets_bought
            buyer_count = buyer_count + 1

            print("Purchase successful.")
            print("Tickets left:", total_tickets)
            print()

    print("All tickets have been sold.")
    print("Total number of buyers:", buyer_count) # changed from buyers to buyers count


# Call the main function
main()
