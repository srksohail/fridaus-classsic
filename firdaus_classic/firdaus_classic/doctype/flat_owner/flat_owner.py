# Copyright (c) 2026, yes and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class FlatOwner(Document):
	def before_save(self):
		self.set_full_name()

	def set_full_name(self):
			f_name = self.first_name.strip()
			m_name = (self.middle_name or "").strip()
			l_name = self.last_name.strip()
			
			if self.middle_name:
				self.full_name = f"{f_name} {m_name} {l_name}"
			else:
				self.full_name = f"{f_name} {l_name}"