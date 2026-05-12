// Copyright (c) 2026, yes and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Maintenace", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on("Maintenace", {

    // Fires instantly when user selects a Flat No
    flat_no(frm) {
        if (!frm.doc.flat_no) return;
        fetch_maintenance_amount(frm);
    }

});

function fetch_maintenance_amount(frm) {

    // Step 1 — get flat_type and is_rented from selected Flat
    frappe.db.get_value("Flat", frm.doc.flat_no, ["flat_type", "is_rented"])
        .then(r => {
            if (!r || !r.message) return;

            const { flat_type, is_rented } = r.message;

            if (!flat_type || is_rented === undefined) {
                frappe.show_alert({
                    message: `Flat ${frm.doc.flat_no} is missing Flat Type or Is Rented.`,
                    indicator: "orange"
                });
                return;
            }

            // Step 2 — map flat_type + is_rented to correct field in Maintances setting
            const field = get_setting_field(flat_type, is_rented);

            if (!field) {
                frappe.show_alert({
                    message: `No matching amount found for ${flat_type}`,
                    indicator: "orange"
                });
                return;
            }

            // Step 3 — fetch amount from Maintances setting
            frappe.db.get_single_value("Maintances setting", field)
                .then(amount => {
                    if (amount) {
                        // Set monthly_maintenace field instantly
                        frm.set_value("monthly_maintenace", amount);
                        frappe.show_alert({
                            message: `Monthly maintenance set to ₹${amount}`,
                            indicator: "green"
                        });
                    } else {
                        frappe.show_alert({
                            message: `Amount not set in Maintances setting for ${flat_type}. Please update settings.`,
                            indicator: "red"
                        });
                    }
                });
        });
}

function get_setting_field(flat_type, is_rented) {
    const map = {
        "1 BHK|0": "1_bhk_owner",
        "1 BHK|1": "1_bhk_rental",
        "2 BHK|0": "2_bhk_owner",   // double underscore — matches your fieldname
        "2 BHK|1": "2_bhk_rental",
    };
    return map[`${flat_type}|${is_rented}`] || null;
}
