# Tema 5 en Odoo: Recordsets obtenidos con search() y método mapped()
contactos = env['res.partner'].search([], limit=10)
nombres = contactos.mapped('name')

raise UserError(
    f'Hay {len(contactos)} contactos\n'
    f'Primero: {contactos[0].name}\n'
    f'Nombres: {nombres}'
)