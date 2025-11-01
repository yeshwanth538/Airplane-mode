import frappe
import random


def execute():
    # Fetch all Airplane Ticket documents that don't have a seat assigned yet
    tickets = frappe.get_all("Airplane Ticket", filters={"seat": None}, fields=["name"])

    for ticket in tickets:
        random_number = random.randint(1, 99)  # Random number between 1 and 99
        random_letter = random.choice(
            ["A", "B", "C", "D", "E"]
        )  # Random letter between A-E
        seat = f"{random_number}{random_letter}"

        # Update the document directly
        frappe.db.set_value("Airplane Ticket", ticket.name, "seat", seat)

    frappe.db.commit()  # Commit the changes