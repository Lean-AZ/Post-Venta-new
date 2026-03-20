# -*- coding: utf-8 -*-
{
    'name': 'Real Estate Post-Venta',
    'version': '1.0',
    'summary': 'Gestión de post-venta inmobiliaria y unidades',
    'category': 'Real Estate',
    'author': ' Leandro Dev',
    'website': 'https://www.ghr.com',
    'depends': ['base', 'mail', 'helpdesk', 'web' ],  # Depende de base para res.partner y res.users
    'data': [
        'security/ir.model.access.csv',
        'data/ir_sequence_data.xml',
        'data/helpdesk_stage_data.xml',
        'views/real_estate_views.xml',
        'views/helpdesk_ticket_views.xml'
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}