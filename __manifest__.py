# -*- coding: utf-8 -*-
{
    'name': 'Buyer Persona Avatar',
    'version': '19.0.1.0.0',
    'category': 'Sales/CRM',
    'summary': 'Buyer persona estructurado dentro de cada contacto',
    'author': 'AfterMoves',
    'license': 'LGPL-3',
    'depends': ['contacts', 'crm'],
    'data': [
        'security/ir.model.access.csv',
        'data/bp_segment_data.xml',
        'data/bp_trigger_data.xml',
        'data/bp_pain_data.xml',
        'views/bp_catalog_views.xml',
        'views/res_partner_views.xml',
        'views/crm_lead_views.xml',
    ],
    'installable': True,
    'application': False,
}
