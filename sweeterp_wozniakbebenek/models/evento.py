from odoo import api, fields, models


class Evento(models.Model):
    _name = "sweeterp.evento"
    _description = "Evento o encargo de SweetERP"
    _rec_name = "nombre"
    _order = "fecha_evento, nombre"

    nombre = fields.Char(string="Nombre", required=True)
    cliente = fields.Char(string="Cliente", required=True)
    fecha_evento = fields.Date(string="Fecha del evento", required=True)
    tipo = fields.Selection(
        [
            ("cumpleanos", "Cumpleaños"),
            ("boda", "Boda"),
            ("comunion", "Comunión"),
            ("empresa", "Empresa"),
            ("otro", "Otro"),
        ],
        string="Tipo",
        default="cumpleanos",
        required=True,
    )
    estado = fields.Selection(
        [
            ("borrador", "Borrador"),
            ("confirmado", "Confirmado"),
            ("preparado", "Preparado"),
            ("entregado", "Entregado"),
            ("cancelado", "Cancelado"),
        ],
        string="Estado",
        default="borrador",
        required=True,
    )
    producto_id = fields.Many2one(
        "sweeterp.producto",
        string="Producto encargado",
        required=True,
    )
    cantidad = fields.Integer(string="Cantidad", default=1)
    importe_total = fields.Float(
        string="Importe total",
        compute="_compute_importe_total",
        store=True,
        readonly=True,
    )
    notas = fields.Text(string="Notas")

    @api.depends("cantidad", "producto_id.precio")
    def _compute_importe_total(self):
        for evento in self:
            evento.importe_total = evento.cantidad * evento.producto_id.precio

    def confirmar_evento(self):
        self.write({"estado": "confirmado"})
