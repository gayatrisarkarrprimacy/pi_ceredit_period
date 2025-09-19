from odoo import models, fields, api


class CreditPeriod(models.Model):
    _name = 'credit.period'
    _description = 'Credit Period'


    # name = fields.Char(
    #     string='Name',
    #     required=True,
    #     help='Credit Period Name'
    # )

    category_id = fields.Many2one(
        'product.category',
        string='Category',
        required=True,
        help='Product Category',
        domain=[('business_unit', '=', False)]
    )

    state_id = fields.Many2one(
        'res.country.state',
        string='State',
        required=True,
        help='Select state',
        domain=[('country_id.code', '=', 'IN')]
    )

    credit_days = fields.Many2one(
        'account.payment.term',
        string='Payment Terms',
        required=True,
        help='Select payment terms from accounting configuration'
    )

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        return records
