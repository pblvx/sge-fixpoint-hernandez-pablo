# Tema 9 en Odoo: Modificar registros con write() y message_post() (SÍ guarda cambios)
revisados = 0
for partner in records:
    partner.message_post(body='Ficha revisada desde Python')
    if not partner.phone:
        partner.write({'comment': 'Pendiente: pedir teléfono'})
    revisados += 1

# Notificación verde para confirmar el guardado sin deshacer la transacción
action = {
    'type': 'ir.actions.client',
    'tag': 'display_notification',
    'params': {
        'title': 'Laboratorio Python',
        'message': f'{revisados} contactos revisados',
        'type': 'success',
    },
}