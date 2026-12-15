# Pruébalo Tema 5 en Odoo: Obtener lista de emails de los contactos seleccionados
lista_emails = records.mapped('email')

raise UserError(f'Contactos seleccionados: {len(records)}\nEmails: {lista_emails}')