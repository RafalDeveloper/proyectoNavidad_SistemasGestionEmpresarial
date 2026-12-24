from odoo import fields, models


class Categoria(models.Model):
    _name = "sweeterp.categoria"
    _description = "Categoría de producto de SweetERP"
    _order = "nombre"

    nombre = fields.Char(string="Nombre", required=True)
    descripcion = fields.Text(string="Descripción")
    activa = fields.Boolean(string="Activa", default=True)
