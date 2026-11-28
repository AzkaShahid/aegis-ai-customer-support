def generate_report(tickets):
    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    sorted_tickets = sorted(
        tickets,
        key=lambda ticket: priority_order[ticket["priority"]]
    )

    high_priority = [
        ticket for ticket in tickets
        if ticket["priority"] == "High"
    ]

    total_value = sum(
        ticket["order_amount"]
        for ticket in tickets
        if ticket["order_amount"] is not None
    )

    print("\n===== CUSTOMER SUPPORT REPORT =====")
    print("Total Tickets:", len(tickets))
    print("High Priority:", len(high_priority))
    print("Total Valid Order Value:", total_value)

    for ticket in sorted_tickets:
        print(
            f"{ticket['name']} | "
            f"{', '.join(ticket['categories'])} | "
            f"{ticket['priority']}"
        )