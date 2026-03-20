{
    'name': 'Gestión de Biblioteca Básica',
    'version': '1.0',
    'summary': 'Sistema sencillo para gestionar libros y autores',
    'author': 'Leandro Dev',
    'category': 'Tools',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv', 
        'views/library_views.xml',
    ],
    'installable': True,
    'application': True,
}