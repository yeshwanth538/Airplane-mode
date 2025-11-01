# Copyright (c) 2025, Yaswanth reddy and contributors
# For license information, please see license.txt


import frappe
from frappe.model.document import Document


class ShopLeaseContract(Document):
	### Standard Methods
	def validate(self):
		self.validate_contract_dates()

	def on_submit(self):
		self.update_airport_shop_on_submit()

	def on_cancel(self):
		self.reset_airport_shop_on_cancel()

	def validate_contract_dates(self):
		if self.start_date and self.end_date and self.start_date > self.end_date:
			frappe.throw("Start date cannot be after end date.")

	def update_airport_shop_on_submit(self):
		if self.contract_status == "Active" and self.shop:
			frappe.db.set_value("Airport Shop", self.shop, {
				"is_occupied": 1,
				"current_contract": self.name,
				"rent_amount":self.rent_amount
			})

	def reset_airport_shop_on_cancel(self):
		if self.shop:
			frappe.db.set_value("Airport Shop", self.shop, {
				"is_occupied": 0,
				"current_contract": None,
				"rent_amount":0
			})