{
    'name': 'Custom Recruitment',
    'version': '17.0.1.0.0',
    'summary': 'Recruitment Management System',
    'author': 'Your Name',
    'license': 'LGPL-3',

    'depends': [
        'base',
        'website',
    ],

    'data': [
        'security/recruitment_groups.xml',
        'security/ir.model.access.csv',

        'views/recruitment_views.xml',
        'views/website_templates.xml',
        'views/thank_you_template.xml',
    ],

    'installable': True,
    'application': True,
}