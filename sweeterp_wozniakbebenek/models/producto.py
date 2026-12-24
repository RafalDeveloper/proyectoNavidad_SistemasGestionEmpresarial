from odoo import fields, models


class Producto(models.Model):
    _name = "sweeterp.producto"
    _description = "Producto de SweetERP"
    _rec_name = "nombre"
    _order = "nombre"

    nombre = fields.Char(string="Nombre", required=True)
    precio = fields.Float(string="Precio", required=True)
    stock = fields.Integer(string="Stock", default=0)
    disponible = fields.Boolean(string="Disponible", default=True)
    fecha_creacion = fields.Date(
        string="Fecha de creación",
        default=fields.Date.context_today,
    )
    categoria_id = fields.Many2one(
        "sweeterp.categoria",
        string="Categoría",
        required=True,
    )
    ingrediente_ids = fields.Many2many("sweeterp.ingrediente", "sweeterp_producto_ingrediente_rel", "producto_id", "ingrediente_id", string="Ingredientes")
