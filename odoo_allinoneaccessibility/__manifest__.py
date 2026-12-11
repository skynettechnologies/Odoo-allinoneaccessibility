# -*- coding: utf-8 -*-
{
    'name': 'All in One Accessibility',
    'category': 'Website',
    'version': '1.5',
    'license': 'OPL-1',
    'summary': 'Website accessibility widget for improving WCAG 2.0, 2.1, 2.2 and ADA, EAA compliance',
    'description': '',
    'author': 'Skynet Technologies USA LLC',
    'website': 'https://www.skynettechnologies.com/all-in-one-accessibility',
    # Data module: no Python code. The settings page is a client action whose
    # JavaScript talks to the Skynet Technologies API from the admin's browser,
    # and the widget script is added to the website by a QWeb template.
    'depends': ['web', 'website'],
    'data': [
        'views/aioa_settings_action.xml',
        'views/res_config_settings_views.xml',
        'views/website_templates.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'odoo_allinoneaccessibility/static/src/js/aioa_clipboard_polyfill.js',
            'odoo_allinoneaccessibility/static/src/settings/aioa_settings.css',
            'odoo_allinoneaccessibility/static/src/settings/aioa_config.js',
            'odoo_allinoneaccessibility/static/src/settings/aioa_router.js',
            'odoo_allinoneaccessibility/static/src/settings/aioa_page.js',
            'odoo_allinoneaccessibility/static/src/settings/aioa_settings_action.js',
            'odoo_allinoneaccessibility/static/src/settings/aioa_settings_action.xml',
        ],
    },
    'images': ['static/description/banner.jpg'],
    'installable': True,
    'application': True,
    'auto_install': False,
    'support': 'hello@skynettechnologies.com',
}
