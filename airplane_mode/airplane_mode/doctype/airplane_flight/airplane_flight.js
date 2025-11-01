// Copyright (c) 2025, Yaswanth reddy and contributors
// For license information, please see license.txt


frappe.ui.form.on("Airplane Flight", {
	refresh(frm) {
        frm.fields_dict["flight_crew_assignments"].grid.get_field("crew_member").get_query = function (doc, cdt, cdn) {
            let selected_crew_members = (frm.doc.flight_crew_assignments || [])
                .map(row => row.crew_member)
                .filter(val => val);

            return {
                filters: [
                    ["name", "not in", selected_crew_members]
                ]
            };
        };

        frm.add_custom_button('Change GateNo', () => {
            let d = new frappe.ui.Dialog({
                title: 'Change Gate Number',
                fields: [
                    {
                        label: 'Gate No',
                        fieldname: 'gate_no',
                        fieldtype: 'Data'
                    },
                ],
                size: 'small', 
                primary_action_label: 'change',
                primary_action(values) {
                    if(values?.gate_no){
                    frm.set_value('gate_number', values?.gate_no);
                    }
                    d.hide();
                }
            });

            d.show();
        }, 'Action')
	},
});