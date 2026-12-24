{
    'name': 'SweetERP',
    'version': '19.0.1.0.0',
    'category': 'Sales',
    'summary': 'Gestión de una pastelería artesanal',
    'author': 'Rafal Wozniak Bebenek',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/categoria_views.xml',
        'views/producto_views.xml',
        'views/ingrediente_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
