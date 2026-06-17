from odoo import fields, models


class EduCustomNote(models.Model):
    _name = "edu.custom.note"
    _description = "Educational Custom Note"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "create_date desc"

    name = fields.Char(required=True, tracking=True)
    active = fields.Boolean(default=True)
    description = fields.Text()

