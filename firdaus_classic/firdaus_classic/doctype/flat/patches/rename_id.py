import frappe
def execute():
	flats = frappe.db.get_list("Flat", fieldes=["name","flat_no"], limit=0)
	for flat in flats:
		new_name = "FL-" + flat["flat_no"]
		if flat["name"] != new_name:
			frappe.rename_doc("Flat",flat["name"],new_name ,force=True)

	frappe.db.commit()