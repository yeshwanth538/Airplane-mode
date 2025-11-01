import frappe
from frappe.utils import today
def send_rent_due_reminders():
    contracts = frappe.get_all("Shop Lease Contract", filters={"status": "Active"})
    for contract in contracts:
        tenant_email = frappe.get_value("Tenant", contract.tenant, "email")
        if tenant_email:
            frappe.sendmail(
                recipients=tenant_email,
                subject=f"Rent Due Reminder for Shop {contract.shop}",
                message=f"Dear {contract.tenant}, your rent for {contract.shop} is due. Please pay promptly."
            )
