{
    'name': 'Job Application Tracker',
    'version': '17.0.1.0.0',
    'summary': 'Track your job applications in Odoo',
    'author': 'Hasan Alsaafin',
    'category': 'Tools',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/job_application_views.xml',
    ],
    'installable': True,
    'application': True,
}
