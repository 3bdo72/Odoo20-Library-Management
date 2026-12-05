{
    'name': 'Library Management',
    'version': '1.0.0',
    'category': 'Services',
    'summary': 'Manage books, members and loans in a library',
    'author': 'Abdelrahman Soliman',
    'license': 'LGPL-3',
    'depends': ['base', 'mail'],
    "data": [
        "security/library_security.xml",
        "security/ir.access.csv",
        "views/base_menu.xml",
        "views/library_author_views.xml",
        "views/library_book_views.xml",
        "views/library_category_views.xml",
        "views/library_loan_views.xml"
    ],
    'installable': True,
    'application': True,
}
