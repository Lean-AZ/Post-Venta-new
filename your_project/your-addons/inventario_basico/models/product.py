# basic_inventory/models/product.py
from odoo import models, fields

class Product(models.Model):
    _name = "basic_inventory.product"
    _description = "Producto de Inventario"

    name = fields.Char(string="Nombre del Producto", required=True)
    description = fields.Text(string="Descripción")
    quantity = fields.Integer(string="Cantidad en Stock", default=0)
    price = fields.Float(string="Precio", digits=(6,2))
