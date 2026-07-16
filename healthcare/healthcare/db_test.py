import frappe

def run():
    print("DEPARTMENTS:", frappe.db.get_all("Medical Department", fields=["name", "show_in_portal"]))
    print("PRACTITIONERS:", frappe.db.get_all("Healthcare Practitioner", fields=["name", "practitioner_name", "show_in_portal"]))
    settings = frappe.get_single("Healthcare Settings")
    print("COLLECT PAYMENT:", settings.collect_payment)
    print("SHOW DIAGNOSTICS:", settings.show_diagnostics_tab)
