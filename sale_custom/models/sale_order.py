from odoo import models, fields


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    # Ekspedisi
    ekspedisi_id = fields.Many2one(
        'shipping.carrier.custom',
        string='Ekspedisi'
    )

    # Delivery Note
    x_delivery_note = fields.Char(
        string="Delivery Note"
    )

    # Keterangan
    keterangan = fields.Text(
        string="Keterangan"
    )

    # Diskon Global
    diskon_global = fields.Float(
        string="Diskon"
    )

    # Biaya Lain-lain
    biaya_lain = fields.Float(
        string="Biaya Lain-lain"
    )