# -*- coding: utf-8 -*-
{
    'name': "Мої кастомні налаштування",
    'summary': """
        Демонстраційний модуль для додавання власної вкладки в загальні налаштування Odoo.
    """,
    'description': """
        Цей модуль додає нову вкладку "Мої Налаштування" в загальні налаштування системи,
        де можна керувати кастомними параметрами. Також модуль створює окрему сторінку-додаток
        для демонстрації роботи цих налаштувань.
    """,
    'author': "Drauthran",
    'website': "https://github.com/drauthran",
    'category': 'Extra Tools',
    'version': '18.0.1.0.0',
    'depends': ['base', 'web'], 
    'data': [
        'views/res_config_settings_views.xml',
        'views/main_action.xml', 
        'views/menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            # 
            # ВИПРАВЛЕННЯ:
            # Ми завантажуємо JS-файл компоненту напряму,
            # замість 'main.js', який його імпортував.
            # 
            'dtn_custom_settings/static/src/components/main_app/main_app.js',
            'dtn_custom_settings/static/src/components/main_app/main_app.xml',
        ],
    },
    'application': True,
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}