# Copyright (c) 2026, yes and contributors
# For license information, please see license.txt

# # import frappe
# from frappe.model.document import Document


# 
	
import frappe
from frappe.model.document import Document
from frappe.utils import getdate, get_last_day


class Maintenace(Document):

    def before_save(self):
        self.fetch_maintenance_amount()
        self.set_due_date()
        self.set_default_status()

    def fetch_maintenance_amount(self):
        """Auto-fetch monthly maintenance from Maintances setting based on flat type."""
        if not self.flat_no:
            frappe.throw("Please select a Flat No first.")

        flat_doc = frappe.get_doc("Flat", self.flat_no)

        if not flat_doc.flat_type or flat_doc.is_rented is None:
            frappe.throw(
                f"Flat {self.flat_no} is missing Flat Type or Is Rented. "
                f"Please update the Flat record first."
            )

        settings = frappe.get_single("Maintances setting")

        amount_map = {
            ("1 BHK",0): settings.get("1_bhk_owner"),
            ("1 BHK",1): settings.get("1_bhk_rental"),
            ("2 BHK",0): settings.get("2_bhk_owner"),
            ("2 BHK","1"): settings.get("2_bhk_rental"),
        }

        key = (flat_doc.flat_type, flat_doc.is_rented)
        amount = amount_map.get(key)
        frappe.log(amount)
        if not amount:
            frappe.throw(
                f"No amount set in Maintances setting for "
                f"{flat_doc.flat_type} "
                f"({'Rental' if flat_doc.is_rented else 'Owner'})."
            )

        # ← uses your exact fieldname 'monthly_maintenace' (your DocType spelling)
        self.monthly_maintenace = amount
        frappe.msgprint(
            f"Monthly maintenance set to ₹{amount}",
            alert=True
        )

    def set_due_date(self):
        """Build due date from month + year select fields."""
        if not self.month or not self.year:
            return

        # Convert "April" + "2026" → last day of April 2026
        month_map = {
            "January": 1, "February": 2, "March": 3,
            "April": 4,   "May": 5,      "June": 6,
            "July": 7,    "August": 8,   "September": 9,
            "October": 10,"November": 11,"December": 12
        }
        month_num = month_map.get(self.month)
        year_num  = int(self.year)

        import datetime
        first_day = datetime.date(year_num, month_num, 1)
        self.date_of_pyment = get_last_day(first_day)   # last day of selected month

    def set_default_status(self):
        """Set status to Unpaid if not already set."""
        if not self.status:
            self.status = "Unpaid"