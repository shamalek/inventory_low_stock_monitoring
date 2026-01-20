from odoo import models,fields

class inventoryClass(models.Model):
    _inherit = 'product.template'

    stock_availability = fields.Boolean(string="Low Stock",default=False,store=True)