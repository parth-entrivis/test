/** @odoo-module */

import { DepartmentChart } from "@hr/components/department_chart/department_chart";
import { patch } from "@web/core/utils/patch";

patch(DepartmentChart.prototype, {
    async fetchHierarchy(departmentId) {
        this.state.hierarchy = await this.orm.call(this.props.record.resModel, "get_department_hierarchy", [
            departmentId,
        ]);
    }
});
