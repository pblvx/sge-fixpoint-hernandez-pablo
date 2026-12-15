# Tema 13 en Odoo: Código de un módulo real (models/res_partner.py)
# Nota: No se ejecuta en Acciones del Servidor porque usa import y class.
from odoo import fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'  # Amplía el modelo existente de contactos

    nivel_fidelidad = fields.Selection(
        [('bronce', 'Bronce'), ('plata', 'Plata'), ('oro', 'Oro')],
        default='bronce',
    )

    def write(self, vals):
        res = super().write(vals)  # Mantiene la lógica original de Odoo
        return res
    