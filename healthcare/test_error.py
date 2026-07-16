import frappe

def execute():
    errors = frappe.get_all("Error Log", fields=["creation", "method", "error"], order_by="creation desc", limit=3)
    for e in errors:
        print(f"--- {e.creation} - {e.method} ---")
        print(e.error)
