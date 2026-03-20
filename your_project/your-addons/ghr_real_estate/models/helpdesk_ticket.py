from odoo import models, fields, api, _
from odoo.exceptions import UserError
from datetime import date

class HelpdeskTicketCategory(models.Model):
    _name = 'helpdesk.ticket.category'
    _description = 'Categoría de Ticket Inmobiliario'
    name = fields.Char(string='Nombre', required=True)

class HelpdeskTicketQuestion(models.Model):
    _name = 'helpdesk.ticket.question'
    _description = 'Pregunta/Problema Específico'
    name = fields.Char(string='Pregunta', required=True)
    # Agregamos ondelete='cascade' para permitir borrar categorías sin errores de bloqueo
    category_id = fields.Many2one('helpdesk.ticket.category', string='Categoría', ondelete='cascade')

class HelpdeskTicket(models.Model):
    _inherit = 'helpdesk.ticket'

    # --- Campos de Identificación ---
    radicado = fields.Char(string='Nº Radicado', readonly=True, copy=False, default='/')
    unit_id = fields.Many2one('real.estate.unit', string='Unidad Inmobiliaria', required=True, tracking=True)
    project_id = fields.Many2one('real.estate.project', string='Proyecto', related='unit_id.project_id', store=True, readonly=True)
    
    # --- Clasificación ---
    category_inm_id = fields.Many2one('helpdesk.ticket.category', string='Categoría Inmobiliaria')
    question_inm_id = fields.Many2one('helpdesk.ticket.question', string='Problema Específico')

    # --- Equipo Asignado ---
    inspector_id = fields.Many2one('res.users', string='Inspector (Visita Técnica)')
    technician_id = fields.Many2one('res.users', string='Técnico (Reparación)')
    ticket_photos = fields.Many2many('ir.attachment', string='Fotos del Hallazgo')

   # --- Planificación ---
    preferred_visit_days = fields.Selection([
        ('lunes', 'Lunes'),
        ('martes', 'Martes'),
        ('miercoles', 'Miércoles'),
        ('jueves', 'Jueves'),
        ('viernes', 'Viernes'),
        ('sabado', 'Sábado') # El domingo ya queda fuera al no estar en la lista
    ], string='Días Preferidos')
    
    preferred_time_slot = fields.Selection([
        ('am', '08:00 AM - 12:00 PM'),
        ('pm_early', '02:00 PM - 04:00 PM'),
        ('pm_late', '04:00 PM - 06:00 PM')
    ], string='Horario Preferido')

    # --- Validación de Horarios ---
    @api.constrains('preferred_visit_days', 'preferred_time_slot')
    def _check_saturday_schedule(self):
        for ticket in self:
            if ticket.preferred_visit_days == 'sabado':
                if ticket.preferred_time_slot in ['pm_early', 'pm_late']:
                    raise UserError(_('Atención: Los sábados solo se permiten visitas en horario de la mañana (08:00 AM - 12:00 PM).'))
    
    # --- Fechas y KPIs ---
    date_visit_initial = fields.Datetime(string='Fecha Visita Inspección')
    date_visit_solution = fields.Datetime(string='Fecha Visita Reparación')
    days_to_solve = fields.Integer(string='Días para Resolver', compute='_compute_days_to_solve', store=True)

    # --- Cierre y Garantía ---
    conformity_sent = fields.Boolean(string='Conformidad Enviada')
    signature_client = fields.Binary(string='Firma del Cliente', copy=False)
    signature_engineer = fields.Binary(string='Firma del Ingeniero', copy=False)
    warranty_status = fields.Boolean(related='unit_id.warranty_status', string="Garantía Activa", readonly=True)

    # --- Lógica de Dependencia de Categorías (NUEVO) ---
    @api.onchange('category_inm_id')
    def _onchange_category_inm_id(self):
        """ Limpia el problema específico si la categoría cambia para evitar datos inconsistentes """
        self.question_inm_id = False

    # --- Lógica de Auto-llenado ---
    @api.onchange('unit_id')
    def _onchange_unit_id_team(self):
        if self.unit_id and self.unit_id.project_id:
            project = self.unit_id.project_id
            if project.default_inspector_id:
                self.inspector_id = project.default_inspector_id
            if project.default_technician_id:
                self.technician_id = project.default_technician_id

    @api.onchange('partner_id')
    def _onchange_partner_id_unit(self):
        if self.partner_id:
            units = self.env['real.estate.unit'].search([('partner_ids', 'in', self.partner_id.id)])
            if len(units) == 1:
                self.unit_id = units[0].id
            else:
                self.unit_id = False

    # --- Lógica de Negocio ---
    @api.depends('date_visit_initial', 'date_visit_solution')
    def _compute_days_to_solve(self):
        for ticket in self:
            if ticket.date_visit_initial and ticket.date_visit_solution:
                diff = ticket.date_visit_solution - ticket.date_visit_initial
                ticket.days_to_solve = diff.days
            else:
                ticket.days_to_solve = 0

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('radicado', '/') == '/':
                vals['radicado'] = self.env['ir.sequence'].next_by_code('ghr.radicado') or '/'
        return super(HelpdeskTicket, self).create(vals_list)
    
    # --- Métodos de Acción ---
    def action_start_diagnostic(self):
        stage = self.env.ref('ghr_real_estate.stage_diagnostic_ghr', raise_if_not_found=False)
        if stage:
            self.stage_id = stage.id

    def action_start_execution(self):
        if not self.technician_id:
            raise UserError(_('Debes asignar un técnico antes de iniciar la ejecución.'))
        stage = self.env.ref('ghr_real_estate.stage_execution_ghr', raise_if_not_found=False)
        if stage:
            self.stage_id = stage.id

    def action_request_conformity(self):
        stage = self.env.ref('ghr_real_estate.stage_validation_ghr', raise_if_not_found=False)
        if stage:
            self.stage_id = stage.id

    def action_close_ticket(self):
        self.ensure_one()
        if not self.signature_client and not self.conformity_sent:
            raise UserError('No puedes cerrar el ticket sin la firma de conformidad o el envío de la misma.')
        try:
            stage = self.env.ref('ghr_real_estate.stage_validation_ghr')
            self.stage_id = stage.id
        except ValueError:
            stage = self.env['helpdesk.stage'].search([('name', 'ilike', 'Cerrado')], limit=1)
            if stage:
                self.stage_id = stage.id