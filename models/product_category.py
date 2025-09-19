from odoo import models, fields


class ProductCategory(models.Model):
    _inherit = 'product.category'

    business_unit = fields.Boolean(
        string='Business Unit',
        default=False,
        help='Check this box if this category represents a business unit'
    )

