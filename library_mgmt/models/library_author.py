from odoo import api, fields, models

class LibraryAuthor(models.Model):
    _name = 'library.author'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Library Author'
    _order = 'name'

    name = fields.Char(string="Author's Name", required=True, tracking=True)
    image_1920 = fields.Image()
    email = fields.Char(tracking=True)
    country = fields.Char(string='Country / Nationality', tracking=True)
    birth_date = fields.Date(tracking=True)
    death_date = fields.Date()
    website = fields.Char()
    biography = fields.Text()
    book_ids = fields.Many2many(
        'library.book',
        'library_book_author_rel',
        'author_id',
        'book_id',
        string='Books',
    )
    book_count = fields.Integer(compute='_compute_book_count', string='Books')
    active = fields.Boolean(default=True, tracking=True)
    notes = fields.Text()

    @api.depends('book_ids')
    def _compute_book_count(self):
        for author in self:
            author.book_count = len(author.book_ids)
