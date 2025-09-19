{
    'name': 'Credit period',
    'version': '18.0.1.0.1',
    'category': 'Inventory',
    'summary': 'Add Business Unit checkbox to Product Category',
    'description': """
        This module adds a Business Unit checkbox field to Product Category.
    """,
    'author': 'Primacy Infotech Pvt. Ltd.',
    'depends': ['product', 'sale','base'],
    'data': [
        'security/ir.model.access.csv',
        'views/product_category_views.xml',
        'views/credit_period_views.xml',
        'views/sale_order_views.xml',

    ],
    'installable': True,
    'auto_install': False,
    'application': False,
}
