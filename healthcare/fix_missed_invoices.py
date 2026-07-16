import frappe

def execute():
    # Find all captured payment records that haven't created an invoice for their appointment
    records = frappe.get_all("Healthcare Payment Record", filters={"status": "Captured", "payment_for_doctype": "Patient Appointment"})
    for r in records:
        pr = frappe.get_doc("Healthcare Payment Record", r.name)
        app = frappe.get_doc("Patient Appointment", pr.payment_for_document)
        if not app.invoiced:
            print(f"Processing invoice for {pr.name} (Appointment {app.name})")
            pr.process_sales_invoice()
            print("Done.")
