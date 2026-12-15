# Tema 8 en Odoo: Clasificar los contactos seleccionados según email y tipo
lineas = []
for p in records:
    if not p.email:
        estado = 'sin email'
    elif p.is_company:
        estado = 'empresa con email'
    else:
        estado = 'persona con email'
    lineas.append(f'{p.name}: {estado}')

raise UserError('\n'.join(lineas))