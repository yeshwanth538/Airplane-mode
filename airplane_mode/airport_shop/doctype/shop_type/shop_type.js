// Copyright (c) 2025, Yaswanth reddy and contributors
// For license information, please see license.txt


frappe.ui.form.on("Shop Type", {
	refresh(frm) {
        if (!frm.is_new()) {
            frm.set_df_property("shop_type_name", "read_only", true);
            frm.set_df_property("shop_type_name", "hidden", false);
        } else {
            frm.set_df_property("shop_type_name", "read_only", false);
        }
	},
});