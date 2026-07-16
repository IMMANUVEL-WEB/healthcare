import frappe
from healthcare.healthcare.api.patient_portal import update_payment_record

def execute():
	try:
		update_payment_record("Patient Appointment", "HLC-APP-2026-00015")
		frappe.db.commit()
		print("Successfully updated payment record for HLC-APP-2026-00015")
	except Exception as e:
		print("Error:", e)
