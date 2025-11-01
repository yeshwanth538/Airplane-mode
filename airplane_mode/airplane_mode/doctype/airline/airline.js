// Copyright (c) 2025, Yaswanth reddy and contributors
// For license information, please see license.txt
frappe.ui.form.on("Airline", {
    // Standard Events
    refresh(frm) {
        if (frm.doc.website) {
            frm.add_web_link(frm.doc.website, 'Visit Website');
        }
    }
});