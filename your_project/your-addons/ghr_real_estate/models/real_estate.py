from odoo import models, fields, api
from datetime import timedelta

class RealEstateProject(models.Model):
    _name = 'real.estate.project'
    _description = 'Proyecto Inmobiliario'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Nombre Comercial', required=True, tracking=True)
    code = fields.Char(string='Código Interno', tracking=True)
    city = fields.Char(string='Ciudad')
    date_start = fields.Date(string='Fecha de Inicio')
    date_finish = fields.Date(string='Fecha Estimada de Terminación')
    amenities = fields.Html(string='Amenidades')
    active = fields.Boolean(string='Activo', default=True)

    #  Usuarios predeterminados por edificio
    default_inspector_id = fields.Many2one('res.users', string='Inspector Predeterminado')
    default_technician_id = fields.Many2one('res.users', string='Técnico Predeterminado')
    
    state = fields.Selection([
        ('pre_sale', 'En Preventa'),
        ('construction', 'En Construcción'),
        ('finished', 'Terminado / Entregado'),
        ('stopped', 'Detenido')
    ], string='Estado', default='pre_sale', tracking=True)

class RealEstateUnit(models.Model):
    _name = 'real.estate.unit'
    _description = 'Unidad Inmobiliaria'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    project_id = fields.Many2one('real.estate.project', string='Proyecto', required=True)
    partner_ids = fields.Many2many('res.partner', string='Dueños')
    seller_id = fields.Many2one('res.users', string='Vendedor')
    currency_id = fields.Many2one('res.currency', string='Moneda', 
                                 default=lambda self: self.env.company.currency_id)

    name = fields.Char(string='Número de Unidad', required=True)
    block = fields.Char(string='Bloque/Torre')
    floor = fields.Char(string='Piso')
    unit_type = fields.Selection([
        ('apartment', 'Apartamento'),
        ('penthouse', 'Penthouse'),
        ('commercial', 'Local Comercial'),
        ('villa', 'Villa / Casa')
    ], string='Tipo de Unidad')

    area_const = fields.Float(string='Área Construcción (m²)')
    area_terrace = fields.Float(string='Área Terraza (m²)')
    area_total = fields.Float(string='Área Total (m²)', compute='_compute_area_total', store=True)
    
    list_price = fields.Monetary(string='Precio de Lista', currency_field='currency_id')
    sold_price = fields.Monetary(string='Precio de Venta', currency_field='currency_id')
    
    state = fields.Selection([
        ('available', 'Disponible'),
        ('reserved', 'Reservada'),
        ('sold', 'Vendida'),
        ('delivered', 'Entregada'),
        ('blocked', 'Bloqueada')
    ], string='Estado', default='available', tracking=True)

    bedrooms = fields.Integer(string='Habitaciones')
    bathrooms = fields.Float(string='Baños')
    parking_slots = fields.Integer(string='Parqueos')
    
    delivery_date = fields.Date(string='Fecha de Entrega')
    warranty_end_date = fields.Date(string='Fin de Garantía', compute='_compute_warranty', store=True)
    warranty_status = fields.Boolean(string='Garantía Activa', compute='_compute_warranty', store=True)

    @api.depends('area_const', 'area_terrace')
    def _compute_area_total(self):
        for record in self:
            record.area_total = record.area_const + record.area_terrace

    @api.depends('delivery_date')
    def _compute_warranty(self):
        for rec in self:
            if rec.delivery_date:
                rec.warranty_end_date = rec.delivery_date + timedelta(days=365)
                rec.warranty_status = fields.Date.today() <= rec.warranty_end_date
            else:
                rec.warranty_end_date = False
                rec.warranty_status = False