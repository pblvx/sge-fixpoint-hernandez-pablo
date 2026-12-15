# Pruébalo Tema 2 en Odoo: Mostrar nombre y teléfono (False si está vacío)
contacto = records[0]
nombre_contacto = contacto.name
telefono_contacto = contacto.phone

raise UserError(f'Contacto: {nombre_contacto}\nTeléfono: {telefono_contacto}')