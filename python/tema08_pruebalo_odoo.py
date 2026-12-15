# Pruébalo Tema 8 en Odoo: Indicar si cada contacto seleccionado tiene teléfono o no
resumen = []
for contacto in records:
    if contacto.phone:
        resumen.append(f'{contacto.name}: Sí tiene teléfono ({contacto.phone})')
    else:
        resumen.append(f'{contacto.name}: NO tiene teléfono')

raise UserError('\n'.join(resumen))