# Pruébalo Tema 9 en Odoo: Dejar nota en el historial de mi contacto de pruebas
total_anotados = 0
for contacto in records:
    contacto.message_post(body='Revisado por Pablo Hernández')
    total_anotados += 1

action = {
    'type': 'ir.actions.client',
    'tag': 'display_notification',
    'params': {
        'title': 'Pruébalo Tema 9',
        'message': f'Historial actualizado en {total_anotados} contacto(s)',
        'type': 'success',
    },
}