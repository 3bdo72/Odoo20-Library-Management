from odoo import models, fields
from odoo.exceptions import UserError


class LibraryBook(models.Model):
    _inherit = 'library.book'

    shelf_location = fields.Char(string='Shelf Location')

    def unlink(self):
        for book in self:
            if book.status == 'borrowed':
                raise UserError('Cannot delete a book that is currently borrowed.')
        return super().unlink()
