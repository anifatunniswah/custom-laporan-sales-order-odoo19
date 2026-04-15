from odoo import models, fields

class ShippingCarrierCustom(models.Model):
    _name = 'shipping.carrier.custom'
    _description = 'Shipping Carrier Custom'

    name = fields.Char(string='Ekspedisi', required=True)
    code = fields.Char(string='Kode')
    active = fields.Boolean(default=True)