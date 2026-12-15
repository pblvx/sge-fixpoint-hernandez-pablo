# Tema 12 en Odoo: Validar selección y capturar errores al convertir teléfonos
if not records:
    raise UserError('Selecciona al menos un contacto antes de lanzar la acción.')

lineas = []
for p in records:
    try:
        numero = int(p.phone.replace(' ', '').replace('+', ''))
        lineas.append(f'{p.name}: teléfono numérico {numero}')
    except Exception:
        lineas.append(f'{p.name}: sin teléfono o con formato no numérico')

raise UserError('\n'.join(lineas))