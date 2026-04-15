{
    'name': 'Custom Sales Order Report',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Custom Report Sales Order',
    'depends': ['sale', 'sale_custom'],
    'data': [
        'reports/sales_template.xml',
        'views/report_sales.xml',
        'views/res_users_view.xml',   
    ],
    'installable': True,
    'application': False,
}