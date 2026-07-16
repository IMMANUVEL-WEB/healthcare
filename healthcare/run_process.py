import frappe

def execute():
	try:
		doc = frappe.get_doc("Healthcare Payment Record", "f03j71t3jj")
		doc.process_sales_invoice()
		frappe.db.commit()
		print("Successfully processed sales invoice for payment.")
	except Exception as e:
		print("Error:", e)
