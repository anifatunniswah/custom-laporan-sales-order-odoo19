{
    'name': 'Sale Custom',
    'version': '1.0',
    'summary': 'Custom Sales Order Fields',
    'depends': ['sale'],
    'data': [
        'security/ir.model.access.csv',
        'views/sale_order_view.xml',
    ],
    'installable': True,
    'application': False,
}