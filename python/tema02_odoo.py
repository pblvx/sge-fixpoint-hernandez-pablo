# Tema 2 en Odoo: Leer campos de un contacto y ver sus tipos equivalentes
cliente = records[0]               # Primer contacto seleccionado
nombre = cliente.name              # str
email = cliente.email              # str o False si está vacío
es_empresa = cliente.is_company    # bool (True/False)
identificador = cliente.id         # int

raise UserError(f'Nombre: {nombre}\nEmail: {email}\nEmpresa: {es_empresa}\nId: {identificador}')