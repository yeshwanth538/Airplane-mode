// Copyright (c) 2025, Yaswanth reddy and contributors
// For license information, please see license.txt

frappe.ui.form.on("Shop Lease Contract", {
    // Standard Events
	refresh(frm) {
		if (frm.is_new()) {
			frappe.db.get_single_value('Airport Shop Settings', 'default_rent_amount')
				.then(value => {
					if (value) {
						frm.set_value("rent_amount", value);
					}
				});
		}
	},
});