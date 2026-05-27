from odoo import models, fields,api


class ResPartner(models.Model):
    _inherit = 'res.partner'

    department_id = fields.Many2one('contacts.department', string='Department')
    department_count = fields.Integer(
        compute='_compute_department_count',
        string='Departments'
    )

    def _compute_department_count(self):
        for rec in self:
            if rec.company_type == 'company':
                contacts = self.env['contacts.department'].search([('company_partner_id', '=', rec.id)])
                rec.department_count = len(contacts)
            else:
                rec.department_count = 0

    def action_open_departments(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Departments',
            'res_model': 'contacts.department',
            'view_mode': 'list,form',
            'domain': [('company_partner_id', '=', self.id)],
            'context': {
                'default_company_partner_id': self.id
            }
        }