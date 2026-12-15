# Tema 6 en Odoo: search_read() devuelve diccionarios y create() recibe uno
datos = env['res.partner'].search_read([], ['name', 'email'], limit=3)
lineas = [f"{fila['name']} -> {fila['email']}" for fila in datos]

# Creamos un registro temporal (se deshará al lanzar UserError)
nuevo = env['res.partner'].create({'name': 'Contacto de prueba', 'email': 'prueba@fp.es'})
lineas.append(f'Creado el contacto con id {nuevo.id} (se deshará al mostrar el mensaje)')

raise UserError('\n'.join(lineas))