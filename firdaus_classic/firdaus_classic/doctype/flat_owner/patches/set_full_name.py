import frappe
def execute():
     flat_owners = frappe.db.get_all("Flat Owner",pluck="name")
     for name in flat_owners:
        owner=frappe.get_doc("Flat Owner",name)
        owner.set_full_name()
        owner.save()
        
      frappe.db.commit()