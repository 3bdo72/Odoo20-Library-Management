from odoo import models, fields, api
from odoo.exceptions import ValidationError

class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Library Book'

    name = fields.Char(string='Title', required=True)
    author_ids = fields.Many2many('library.author', 'library_book_author_rel', 'book_id', 'author_id', string='Authors')
    isbn = fields.Char(string='ISBN')
    published_date = fields.Date()
    pages = fields.Integer()
    active = fields.Boolean(default=True)
    category_ids = fields.Many2many(
        'library.category',
        'library_book_category_rel',
        'book_id',
        'category_ids',
        string='Categories',
    )
    status = fields.Selection([
        ('available', 'Available'),
        ('borrowed', 'Borrowed'),
        ('lost', 'Lost')
    ], default='available', string='Status')

    author_count = fields.Integer(string='Author Count', compute='_compute_author_count', store=True)
    age_years = fields.Integer(string= 'Age (Years)', compute='_compute_age_years')

    @api.depends('author_ids')
    def _compute_author_count(self):
        for book in self:
            book.author_count = len(book.author_ids)

    @api.depends('published_date')
    def _compute_age_years(self):
        today = fields.Date.today()
        for book in self:
            if book.published_date:
                book.age_years = today.year - book.published_date.year
            else:
                book.age_years = 0

    _check_pages_positive = models.Constraint(
        'CHECK(pages >= 0)',
        'Number of pages cannot be negative.',
    )
    _isbn_unique = models.Constraint(
        'UNIQUE(isbn)',
        'This ISBN already exists.',
    )

    @api.constrains('published_date')
    def _check_published_date(self):
        today = fields.Date.today()
        for book in self:
            if book.published_date and book.published_date > today:
                raise ValidationError('Published date cannot be in the future.')
