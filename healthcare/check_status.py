import frappe

def execute():
	app = frappe.get_doc("Patient Appointment", "HLC-APP-2026-00015")
	print(f"Appointment invoiced: {app.invoiced}, ref_sales_invoice: {app.ref_sales_invoice}, status: {app.status}")
	
	payments = frappe.get_all("Healthcare Payment Record", filters={"payment_for_document": "HLC-APP-2026-00015"}, fields=["name", "status"])
	print(f"Payments: {payments}")
	
	requests = frappe.get_all("Integration Request", filters={"reference_docname": "HLC-APP-2026-00015"}, fields=["name", "status"])
	print(f"Integration Requests: {requests}")
