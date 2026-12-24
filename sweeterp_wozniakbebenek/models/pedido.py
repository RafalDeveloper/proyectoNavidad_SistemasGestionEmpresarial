from odoo import api, fields, models


class Pedido(models.Model):
    _name = "sweeterp.pedido"
    _description = "Pedido de SweetERP"
    _rec_name = "referencia"
    _order = "fecha desc, referencia"

    referencia = fields.Char(string="Referencia", required=True)
    fecha = fields.Date(
        string="Fecha",
        default=fields.Date.context_today,
        required=True,
    )
    estado = fields.Selection(
        [
            ("borrador", "Borrador"),
            ("confirmado", "Confirmado"),
            ("preparado", "Preparado"),
            ("entregado", "Entregado"),
        ],
        string="Estado",
        default="borrador",
        required=True,
    )
    producto_id = fields.Many2one(
        "sweeterp.producto",
        string="Producto principal",
        required=True,
    )
    cantidad = fields.Integer(string="Cantidad", default=1)
    importe_total = fields.Float(
        string="Importe total",
        compute="_compute_importe_total",
        store=True,
        readonly=True,
    )

    @api.depends("cantidad", "producto_id.precio")
    def _compute_importe_total(self):
        for pedido in self:
            pedido.importe_total = pedido.cantidad * pedido.producto_id.precio

    def confirmar_pedido(self):
        self.write({"estado": "confirmado"})

    def marcar_entregado(self):
        self.write({"estado": "entregado"})
