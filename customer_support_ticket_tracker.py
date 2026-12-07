tickets = []
next_ticket_id = 1
def show_menu():
    print("\nCustomer Support Ticket Management System")
    print("1. Create Ticket")
    print("2. View All Tickets")
    print("3. Search Ticket")
    print("4. Update Ticket Status")
    print("5. Count Open Tickets")
    print("6. View High Priority Tickets")
    print("7. Filter Tickets by Category")
    print("8. Exit")

def create_ticket():
    global next_ticket_id

    customer_name = input("Enter Customer Name: ")
    category = input("Enter issue category: ")
    description = input("Enter issue description: ")
    priority = input("Enter priority (Low/Medium/High): ")

    ticket = {
        "ticket_id": next_ticket_id,
        "customer_name": customer_name,
        "category": category,
        "description": description,
        "priority": priority,
        "status": "Open"
    }
    tickets.append(ticket)
    print("\nTicket created successfully!")
    print(ticket)

    next_ticket_id += 1

def view_all_tickets():
    if len(tickets) == 0:
        print("\nNo tickets found.")
    else:
        print("\nAll Tickets:")
        for ticket in tickets:
            print(ticket)

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            create_ticket()
        elif choice == "2":
            view_all_tickets()
        elif choice == "3":
            print("Search Ticket selected.")
        elif choice == "4":
            print("Update Ticket Status selected.")
        elif choice == "5":
            print("Count Open Tickets selected.")
        elif choice == "6":
            print("View High Priority Tickets selected.")
        elif choice == "7":
            print("Filter Tickets by Category selected.")
        elif choice == "8":
            print("Goodbye.")
            break
        else:
            print("Invalid Choice. Please try again.")
main()


