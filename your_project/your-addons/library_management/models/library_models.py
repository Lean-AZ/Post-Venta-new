from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import date

# ---------------------------------------------------------
# PUNTO 3: Nuevo Modelo para Sucursales
# ---------------------------------------------------------
class LibraryBranch(models.Model):
    _name = 'library.branch'
    _description = 'Sucursal de Biblioteca'

    name = fields.Char(string='Nombre de la Sucursal', required=True)
    address = fields.Char(string='Dirección')

# ---------------------------------------------------------
# CLASES EXISTENTES ACTUALIZADAS
# ---------------------------------------------------------

class LibraryAuthor(models.Model):
    _name = 'library.author'
    _description = 'Autor del Libro'
    _rec_name = 'name'

    name = fields.Char(string='Nombre Completo', required=True)
    
    # PUNTO 1: Nacionalidad (Campo origen para el Related)
    # Usamos un Char simple, pero podría ser un Many2one a res.country
    nationality = fields.Char(string='Nacionalidad')
    
    book_ids = fields.One2many('library.book', 'author_id', string='Libros Escritos')


class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Ficha del Libro'

    name = fields.Char(string='Título', required=True)
    date_published = fields.Date(string='Fecha de Publicación')
    isbn = fields.Char(string='ISBN / Código')
    genre = fields.Selection([
        ('sci_fi', 'Ciencia Ficción'),
        ('horror', 'Terror'),
        ('novel', 'Novela'),
        ('biography', 'Biografía'),
        ('education', 'Educativo')
    ], string='Género Literario')

    author_id = fields.Many2one('library.author', string='Autor', required=True)

    # --- NUEVOS CAMPOS FASE 2 ---

    # PUNTO 1: Nacionalidad Automática (Related)
    # Al poner related, es solo lectura por defecto y se trae el valor del autor.
    author_nationality = fields.Char(
        string='Nacionalidad del Autor', 
        related='author_id.nationality', 
        readonly=True
    )

    # PUNTO 2: Década de Publicación (Computed & Stored)
    # store=True es OBLIGATORIO para poder Agrupar por este campo en la vista
    publication_decade = fields.Char(
        string='Década', 
        compute='_compute_decade', 
        store=True
    )

    # PUNTO 3: Ubicación Física (Relación con Sucursal)
    branch_id = fields.Many2one('library.branch', string='Sucursal Física')

    # PUNTO 5: Historial de Préstamos (Relación inversa)
    loan_ids = fields.One2many('library.loan', 'book_id', string='Historial de Préstamos')

    # PUNTO 6: Estado de Disponibilidad
    state = fields.Selection([
        ('available', 'Disponible'),
        ('loaned', 'Prestado'),
        ('lost', 'Perdido')
    ], string='Estado', default='available', tracking=True)

    @api.depends('date_published')
    def _compute_decade(self):
        for record in self:
            if record.date_published:
                year = record.date_published.year
                # Lógica matemática: 1985 // 10 = 198 -> 198 * 10 = 1980
                decade = (year // 10) * 10 
                record.publication_decade = f"{decade}s"
            else:
                record.publication_decade = 'Desconocida'

# ---------------------------------------------------------
# PUNTO 4: Nuevo Modelo para Préstamos
# ---------------------------------------------------------
class LibraryLoan(models.Model):
    _name = 'library.loan'
    _description = 'Préstamo de Libro'
    _rec_name = 'book_id'

    # Relación con el libro
    book_id = fields.Many2one('library.book', string='Libro', required=True, domain=[('state', '=', 'available')])
    
    # PUNTO 4: Integración con Contactos (res.partner nativo)
    partner_id = fields.Many2one('res.partner', string='Lector / Contacto', required=True)
    
    date_start = fields.Date(string='Fecha Préstamo', default=fields.Date.today, required=True)
    date_return = fields.Date(string='Fecha Devolución Estimada')
    date_real_return = fields.Date(string='Fecha Devolución Real')
    
    state = fields.Selection([
        ('draft', 'Borrador'),
        ('ongoing', 'En Curso'),
        ('returned', 'Devuelto')
    ], string='Estado del Préstamo', default='draft')

    # PUNTO 6: Validaciones y Lógica de Cambio de Estado
    
    def action_lend(self):
        """Acción para confirmar el préstamo"""
        for loan in self:
            if loan.book_id.state != 'available':
                raise ValidationError(f"El libro '{loan.book_id.name}' no está disponible actualmente.")
            
            loan.state = 'ongoing'
            loan.book_id.state = 'loaned' # Cambia el estado del libro automáticamente

    def action_return(self):
        """Acción para devolver el libro"""
        for loan in self:
            loan.state = 'returned'
            loan.date_real_return = fields.Date.today()
            loan.book_id.state = 'available' # Libera el libro