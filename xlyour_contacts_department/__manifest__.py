{
    'name': 'Contacts Department',
    'version': '18.0.0.2',
    'summary': 'Add Department to Contacts',
    'description': """
        This module adds a custom Department model to the Contacts app and allows linking partners to departments.
        It replicates the structure of HR Departments but is independent of the HR app data.
    """,
    'category': 'Human Resources',
    'author': 'XLYOUR',
    'depends': ['contacts', 'hr'],
    'data': [
        'security/ir.model.access.csv',
        'views/contacts_department_views.xml',
        'views/res_partner_views.xml',
        'views/menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'xlyour_contacts_department/static/src/components/department_chart/department_chart_patch.js',
        ],
    },
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3',
}
