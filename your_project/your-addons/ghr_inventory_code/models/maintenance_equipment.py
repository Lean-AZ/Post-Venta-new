from odoo import models, fields, api

class MaintenanceEquipmentCategory(models.Model):
    _inherit = 'maintenance.equipment.category'

    # Campo para guardar: EQUIPM, EQUIPE, EQIPMAN, etc.
    x_code_prefix = fields.Char(string="Prefijo de Código", size=10, help="Ej. EQUIPM")

class MaintenanceEquipment(models.Model):
    _inherit = 'maintenance.equipment'

    x_inventory_code = fields.Char(string="Código de Inventario", readonly=True, copy=False, default='Nuevo')

    @api.model
    def create(self, vals):
        # Solo generamos código si no tiene uno o es "Nuevo"
        if vals.get('x_inventory_code', 'Nuevo') == 'Nuevo':
            
            # 1. Definir prefijo base por defecto (por si no hay categoría)
            prefix = 'GEN' 
            
            # 2. Buscar si viene una categoría en los datos
            category_id = vals.get('category_id')
            
            if category_id:
                # Buscamos la categoría en la BD
                category = self.env['maintenance.equipment.category'].browse(category_id)
                
                # Si la categoría tiene un prefijo configurado, lo usamos
                if category.x_code_prefix:
                    prefix = category.x_code_prefix
            
            # 3. Obtener el número (Asegúrate que la secuencia en Ajustes NO tenga prefijo)
            next_seq = self.env['ir.sequence'].next_by_code('maintenance.equipment.sequence') or '000'
            
            # 4. Forzar la escritura del código
            vals['x_inventory_code'] = f"{prefix}{next_seq}"

        return super(MaintenanceEquipment, self).create(vals)