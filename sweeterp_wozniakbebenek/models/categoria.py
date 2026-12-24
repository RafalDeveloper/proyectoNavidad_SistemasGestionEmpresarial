from odoo import api, fields, models


class Categoria(models.Model):
    _name = "sweeterp.categoria"
    _description = "Categoría de producto de SweetERP"
    _rec_name = "nombre"
    _order = "nombre"

    nombre = fields.Char(string="Nombre", required=True)
    descripcion = fields.Text(string="Descripción")
    activa = fields.Boolean(string="Activa", default=True)
    producto_ids = fields.One2many(
        "sweeterp.producto",
        "categoria_id",
        string="Productos",
    )
    numero_productos = fields.Integer(
        string="Número de productos",
        compute="_compute_numero_productos",
        store=True,
        readonly=True,
    )

    @api.depends("producto_ids")
    def _compute_numero_productos(self):
        for categoria in self:
            categoria.numero_productos = len(categoria.producto_ids)
