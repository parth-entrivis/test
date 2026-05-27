from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class XlyourDepartment(models.Model):
    _name = 'contacts.department'
    _description = 'Contact Department'
    _order = "name"
    _rec_name = 'complete_name'
    _parent_store = True

    name = fields.Char('Department Name', required=True, translate=True)
    complete_name = fields.Char('Complete Name', compute='_compute_complete_name', recursive=True, store=True)
    active = fields.Boolean('Active', default=True)
    company_id = fields.Many2one('res.company', string='Company', index=True, default=lambda self: self.env.company)
    parent_id = fields.Many2one('contacts.department', string='Department Parent ', index=True, check_company=True)

    manager_id = fields.Many2one('res.partner', string='Manager')
    member_ids = fields.One2many('res.partner', 'department_id', string='Members')
    member_count = fields.Integer(compute='_compute_member_count', string='Member Count')
    company_partner_id = fields.Many2one('res.partner',string='Company Partner')
    child_ids = fields.One2many('contacts.department', 'parent_id', string='Child Departments')

    def action_employee_from_department(self):
        return {
            'name': _('Contacts'),
            'type': 'ir.actions.act_window',
            'res_model': 'res.partner',
            'view_mode': 'list,form',
            'domain': [('department_id', '=', self.id)],
            'context': {'default_department_id': self.id},
            'target': 'current',
        }

    def get_department_hierarchy(self):
        if not self:
            return {}

        hierarchy = {
            'parent': {
                'id': self.parent_id.id,
                'name': self.parent_id.name,
                'employees': self.parent_id.member_count,
            } if self.parent_id else False,
            'self': {
                'id': self.id,
                'name': self.name,
                'employees': self.member_count,
            },
            'children': [
                {
                    'id': child.id,
                    'name': child.name,
                    'employees': child.member_count
                } for child in self.child_ids
            ]
        }

        return hierarchy


    def _compute_member_count(self):
        for department in self:
            department.member_count = len(department.member_ids)

    def action_view_contacts(self):
        self.ensure_one()
        return {
            'name': _('Contacts'),
            'type': 'ir.actions.act_window',
            'res_model': 'res.partner',
            'view_mode': 'list,form',
            'domain': [('department_id', '=', self.id)],
            'context': {'default_department_id': self.id},
            'target': 'current',
        }

    color = fields.Integer('Color Index')
    parent_path = fields.Char(index=True)

    @api.model
    def name_create(self, name):
        record = self.create({'name': name})
        return record.id, record.display_name

    @api.depends('name', 'parent_id.complete_name')
    def _compute_complete_name(self):
        for department in self:
            if department.parent_id:
                department.complete_name = '%s / %s' % (department.parent_id.complete_name, department.name)
            else:
                department.complete_name = department.name