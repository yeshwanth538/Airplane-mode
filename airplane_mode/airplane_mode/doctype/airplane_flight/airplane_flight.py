# Copyright (c) 2025, Yaswanth reddy and contributors
# For license information, please see license.txt

import frappe
from frappe import enqueue
from frappe.website.website_generator import WebsiteGenerator



class AirplaneFlight(WebsiteGenerator):
	###Controller Methods
	def on_submit(self):
		self.status = "Completed"
			
	def validate(self):
		self.check_crew_conflicts()

	def on_update(self):
		if self.has_value_changed("gate_number"):
			self.update_gate_number_in_tickets()

	### validate Utils
	def check_crew_conflicts(self):
		# to check crew member already active or not by date of departure date
		if not self.date_of_departure or not self.flight_crew_assignments:
			return

		assigned_crew = [row.crew_member for row in self.flight_crew_assignments if row.crew_member]
		if not assigned_crew:
			return

		other_flights = frappe.get_all(
			"Airplane Flight",
			filters={
				"date_of_departure": self.date_of_departure,
				"name": ["!=", self.name]
			},
			pluck="name"
		)

		if not other_flights:
			return

		conflicting_assignments = frappe.get_all(
			"Flight Crew Assignment",
			filters={
				"parent": ["in", other_flights],
				"crew_member": ["in", assigned_crew]
			},
			fields=["crew_member", "parent"]
		)

		if conflicting_assignments:
			conflict_details = "\n".join(
				f"- {row.crew_member} (already in flight: {row.parent})" for row in conflicting_assignments
			)
			frappe.throw(
				f"The following crew members are already assigned to another flight on {self.date_of_departure}:\n{conflict_details}"
			)

    ### on_update utils
	def update_gate_number_in_tickets(self):
		tickets = frappe.get_all(
			"Airplane Ticket",
			filters={"flight": self.name},
			fields=["name"]
		)

		for ticket in tickets:
			frappe.db.set_value('Airplane Ticket', ticket.name, 'gate_number', self.gate_number)