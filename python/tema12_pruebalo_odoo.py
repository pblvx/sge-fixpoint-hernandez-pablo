# Pruébalo Tema 12 en Odoo: Lanzar UserError claro si falta el email en algún contacto
contactos_sin_email = records.filtered(lambda c: not c.email)

if contactos_sin_email:
    nombres = ', '.join(contactos_sin_email.mapped('name'))
    raise UserError(
        f'Falta el correo electrónico en: {nombres}.\n'
        'Por favor, añade un email válido antes de continuar.'
    )

raise UserError('Validación correcta: todos los contactos seleccionados tienen email.')