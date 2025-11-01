
# Copyright (c) 2025, Karthik and contributors
# For license information, please see license.txt

import frappe
import random
from frappe.model.document import Document
from frappe.utils import flt


class AirplaneTicket(Document):
    ### Controllers Method
    def before_insert(self):
        self.generate_random_seat()
        self.validate_capacity()

    def validate(self):
        self.validate_unique_addons()

    def before_save(self):
        self.calculate_total_amount()

    def before_submit(self):
        self.validate_status_before_submission()

    def generate_random_seat(self):
        seat_number = random.randint(1, 100)
        seat_letter = random.choice(["A", "B", "C", "D", "E"])
        self.seat = f"{seat_number}{seat_letter}"

    def validate_unique_addons(self):
        addon_items = [addon.item for addon in self.add_ons]
        if len(addon_items) != len(set(addon_items)):
            frappe.throw("Duplicate add-ons are not allowed.")

    def calculate_total_amount(self):
        total_addon_amount = sum([addon.amount for addon in self.add_ons]) or 0
        self.total_amount = flt(self.flight_price) + total_addon_amount



    def validate_status_before_submission(self):
        if self.airplane_status != "Boarded":
            frappe.throw("Ticket cannot be submitted unless status is 'Boarded'.")

    def validate_capacity(self):
        airplane_flight = frappe.get_doc("Airplane Flight", self.flight)
        airplane = frappe.get_doc("Airplane", airplane_flight.airplane)

        capacity = airplane.capacity

        ticket_count = frappe.db.count("Airplane Ticket", filters={"flight": self.flight})

        if ticket_count >= capacity:
            frappe.throw(f"Cannot create ticket. The airplane flight has reached its full capacity of {capacity} passengers.")
