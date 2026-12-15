# Tema 10 en Odoo: filtered(), sorted() y comprensiones sobre recordsets
con_email = records.filtered(lambda p: p.email)
dominios = [p.email.split('@')[1] for p in con_email]
por_nombre = records.sorted(key=lambda p: p.name)

raise UserError(
    f'Seleccionados: {len(records)}\n'
    f'Con email: {len(con_email)}\n'
    f'Dominios: {dominios}\n'
    f'Ordenados: {por_nombre.mapped("name")}'
)