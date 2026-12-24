from odoo import fields, models


class Ingrediente(models.Model):
    _name = "sweeterp.ingrediente"
    _description = "Ingrediente de SweetERP"
    _rec_name = "nombre"
    _order = "nombre"

    nombre = fields.Char(string="Nombre", required=True)
    coste_kg = fields.Float(string="Coste por kg")
    alergenico = fields.Boolean(string="Alergénico", default=False)
    producto_ids = fields.Many2many(
        "sweeterp.producto",
        "sweeterp_producto_ingrediente_rel",
        "ingrediente_id",
        "producto_id",
        string="Productos",
    )
