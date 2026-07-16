import frappe
from erpnext.accounts.doctype.payment_entry.payment_entry import get_payment_entry

def execute():
    try:
        # get the payment record
        pr = frappe.get_doc("Healthcare Payment Record", "7d8murtvgh")
        pr.process_sales_invoice()
        print("SUCCESS")
    except Exception as e:
        print("ERROR:")
        print(frappe.get_traceback())
