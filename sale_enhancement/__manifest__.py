# -*- coding: utf-8 -*-
{
    'name': "sale_enhancement",
    'sequence':-111,
    'summary': "Sale Enhancement",
    'category': 'Uncategorized',
    'version': '0.1',
    'depends': ['base','sale_management','contacts'],
    'data': [
        'security/security.xml',
        'data/server_actions.xml',
        'data/cron.xml',
        'views/res_partner_view.xml',
        'views/sale_order_views.xml',
    ],
    "application": True,
    "installable": True,
}

