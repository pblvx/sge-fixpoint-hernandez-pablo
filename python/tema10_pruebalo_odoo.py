# Pruébalo Tema 10 en Odoo: Filtrar empresas seleccionadas con filtered()
solo_empresas = records.filtered(lambda p: p.is_company)
nombres_empresas = solo_empresas.mapped('name')

raise UserError(
    f'Total seleccionados: {len(records)}\n'
    f'Empresas encontradas ({len(solo_empresas)}): {nombres_empresas}'
)