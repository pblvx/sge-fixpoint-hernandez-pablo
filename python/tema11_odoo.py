# Tema 11 en Odoo: Definir una función auxiliar dentro de la acción de servidor
def tipo_contacto(partner):
    """Clasifica un contacto según sea empresa, empleado o particular."""
    if partner.is_company:
        return 'Empresa'
    if partner.parent_id:
        return f'Persona de {partner.parent_id.name}'
    return 'Particular'

lineas = [f'{p.name}: {tipo_contacto(p)}' for p in records]
raise UserError('\n'.join(lineas))