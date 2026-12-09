# Stores all customer support tickets while the program is running.
tickets = []
next_ticket_id = 1
def show_menu():
    """Display the main menu options for the ticket management system."""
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
    """Create a new customer support ticket and add it to the tickets list."""
    global next_ticket_id

    customer_name = input("Enter Customer Name: ")
    category = input("Enter issue category: ")
    description = input("Enter issue description: ")
    priority = input("Enter priority (Low/Medium/High): ")
    # Create a dictionary to store all information for one support ticket.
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
    """Display all customer support tickets currently stored."""
    if len(tickets) == 0:
        print("\nNo tickets found.")
    else:
        print("\nAll Tickets:")
        for ticket in tickets:
            print(ticket)
def search_ticket():
    """Search for a ticket by its ticket ID."""
    try:
        search_id = int(input("Enter ticket ID to search:"))
    except ValueError:
        print("Please enter a valid ticket ID.")
        return
    for ticket in tickets:
        if ticket["ticket_id"] == search_id:
            print("\nTicket found:")
            print(ticket)
            return\
print("Ticket not found.")

def update_ticket_status():
    """Update the status of an existing ticket."""
    try:
        ticket_id = int(input("Enter ticket ID to update:"))
    except ValueError:
        print("Please enter a valid ticket number.")
        return
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            new_status = input("Enter new status (Open/Closed: ")
            ticket["status"] = new_status
            print("\nTicket status updated successfully!")
            print(ticket)
            return
    print("Ticket not found.")

def count_open_tickets():
    """Count and display the number tickets in an Open status."""

    count =    0
    for ticket in tickets:
        if ticket["status"] == "Open":
            count += 1
    print(f"\nOpen tickets: {count}")
def view_high_priority_tickets():
    """Display all tickets marked as High priority ."""
    found = False
    for ticket in tickets:
        if ticket["priority"] == "High":
            print(ticket)
            found = True
    if not found:
        print("No high priority tickets found.")
def filter_tickets_by_category():
    """Display tickets that match a category entered by the user."""
    category = input("Enter category to filter by:")
    found = False
    for ticket in tickets:
        if ticket["category"].lower() == category.lower():
            print(ticket)
            found = True
    if not found:
        print("No tickets found in that catergory.")
def main():
    """Run the main program loop and process the user's menu choices."""
    # Keep displaying the menu until the user chooses Exit.
    while True:
        show_menu()
        choice = input("Enter your choice: ")

    # Use the user's menu choice to call the correct function.
        if choice == "1":
            create_ticket()
        elif choice == "2":
            view_all_tickets()
        elif choice == "3":
            search_ticket()
        elif choice == "4":
            update_ticket_status()
        elif choice == "5":
            count_open_tickets()
        elif choice == "6":
            view_high_priority_tickets()
        elif choice == "7":
            filter_tickets_by_category()
        elif choice == "8":
            print("Goodbye.")
            break
        else:
            print("Invalid Choice. Please try again.")
main()

