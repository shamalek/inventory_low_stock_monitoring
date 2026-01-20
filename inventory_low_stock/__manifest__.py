{
    'name': 'low_stock',
    'category': 'Inventory',
    'sequence': 5,
    'summary': 'Centralize your address book',
    'description': """
This module gives you a quick view of your contacts directory, accessible from your home page.
You can track your vendors, customers and other contacts.
""",
    'depends': ['stock','product'],
    'data': [
        "views/tree_view.xml",
        "views/views.xml"
    ],
    'demo': [

    ],
    'application': True,
    'license': 'LGPL-3',
}
