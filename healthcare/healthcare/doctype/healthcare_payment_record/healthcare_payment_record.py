# Copyright (c) 2025, earthians Health Informatics Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import flt, getdate

from healthcare.healthcare.api.patient_portal import update_payment_record
from healthcare.healthcare.doctype.healthcare_settings.healthcare_settings import (
	get_receivable_account,
)
from healthcare.healthcare.doctype.patient_appointment.patient_appointment import (
	get_appointment_item,
)


class HealthcarePaymentRecord(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		failure_reason: DF.SmallText | None
		order_id: DF.Data | None
		payment_id: DF.Data | None
		signature: DF.Data | None
		status: DF.Literal["Captured", "Failed", "Pending"]
		user: DF.Link | None
	# end: auto-generated types

	def on_update(self):
		if self.has_value_changed("status") and self.status == "Captured":
			self.process_sales_invoice()

	def process_sales_invoice(self):
		original_user = frappe.session.user
		frappe.session.user = "Administrator"
		try:
			appointment_doc = frappe.get_doc("Patient Appointment", self.payment_for_document)

			# Make sure customer exists
			customer = frappe.get_value("Patient", appointment_doc.patient, "customer")
			if not customer:
				patient = frappe.get_doc("Patient", appointment_doc.patient)
				from healthcare.healthcare.doctype.patient.patient import create_customer
				create_customer(patient)
				customer = frappe.get_value("Patient", appointment_doc.patient, "customer")

			sales_invoice = frappe.new_doc("Sales Invoice")
			sales_invoice.patient = appointment_doc.patient
			sales_invoice.customer = customer
			sales_invoice.appointment = appointment_doc.name
			sales_invoice.due_date = getdate()
			sales_invoice.company = appointment_doc.company
			sales_invoice.debit_to = get_receivable_account(appointment_doc.company)
			sales_invoice.allocate_advances_automatically = 0

			item = sales_invoice.append("items", {})
			item = get_appointment_item(appointment_doc, item)
			paid_amount = flt(self.amount)
			mode_of_payment = frappe.get_single_value("Healthcare Settings", "mode_of_payment")

			sales_invoice.set_missing_values(for_validate=True)
			sales_invoice.flags.ignore_mandatory = True
			sales_invoice.flags.ignore_permissions = True
			sales_invoice.save(ignore_permissions=True)
			sales_invoice.submit()

			# Create Payment Entry
			from erpnext.accounts.doctype.payment_entry.payment_entry import get_payment_entry
			pe = get_payment_entry("Sales Invoice", sales_invoice.name, bank_account=None)
			pe.mode_of_payment = mode_of_payment
			pe.reference_no = self.payment_id
			pe.reference_date = getdate(self.creation)
			pe.flags.ignore_permissions = True
			pe.save(ignore_permissions=True)
			pe.submit()

			frappe.db.set_value(
				"Patient Appointment",
				appointment_doc.name,
				{
					"invoiced": 1,
					"ref_sales_invoice": sales_invoice.name,
					"paid_amount": paid_amount,
					"mode_of_payment": mode_of_payment,
					"billing_item": item.item_code,
					"status": "Open",
				},
			)

			appointment_doc.notify_update()
		finally:
			frappe.session.user = original_user

	@frappe.whitelist()
	def sync(self):
		try:
			update_payment_record(self.payment_for_doctype, self.payment_for_document)
		except Exception:
			frappe.log_error(
				title="Failed to sync Payment Record",
				message=f"Exception:\n{frappe.get_traceback(with_context=True)}\n",
				reference_doctype=self.doctype,
				reference_name=self.name,
			)
