{
    'name': 'GHR Equipment Code',
    'version': '1.0',
    'summary': 'Genera códigos automáticos para equipos de mantenimiento según prefijo Grupo GHR',
    'category': 'Maintenance',
    'author': 'Leandro Abreu',
    'depends': ['maintenance'],
    'data': [
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/maintenance_view.xml',
    ],
    'installable': True,
    'application': False,
}
