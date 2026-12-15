# Pruébalo Tema 3 en Odoo: Contar contactos que NO son empresas
Partner = env['res.partner']
particulares = Partner.search_count([('is_company', '=', False)])
total_contactos = Partner.search_count([])

raise UserError(f'Contactos que NO son empresas: {particulares} de {total_contactos}')