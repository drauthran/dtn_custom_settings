# -*- coding: utf-8 -*-
from odoo import fields, models

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    dtn_my_custom_boolean = fields.Boolean(
        string="Активувати мою кастомну функцію",
        help="Це налаштування вмикає або вимикає демонстраційну функцію.",
        config_parameter='dtn_custom_settings.dtn_my_custom_boolean'
    )