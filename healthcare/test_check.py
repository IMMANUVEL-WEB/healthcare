import frappe

def execute():
    app = frappe.get_doc("Patient Appointment", "HLC-APP-2026-00012")
    print(f"Invoiced: {app.invoiced}")
    print(f"Ref Sales Invoice: {app.ref_sales_invoice}")
    print(f"Status: {app.status}")
