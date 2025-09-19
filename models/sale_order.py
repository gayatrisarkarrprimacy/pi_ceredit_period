from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    business_unit = fields.Many2one(
        'product.category',
        string='Business Unit',
        help='Select business unit category',
        domain="[('business_unit', '=', True)]"

    )