from odoo import fields, models, api
from odoo.exceptions import UserError, ValidationError


class LibraryLoan(models.Model):
    _name = 'library.loan'
    _description = 'Library Loan'

    book_id = fields.Many2one('library.book', string='Book', required=True)
    borrower = fields.Char(string='Borrower', required=True)
    loan_date = fields.Date(string='Loan Date', default=fields.Date.today)
    return_date = fields.Date(string='Return Date')
    state = fields.Selection(
        [('draft', 'Draft'), ('borrowed', 'Borrowed'), ('returned', 'Returned')],
        default='draft',
        string='State',
    )

    @api.depends('book_id.name', 'borrower')
    def _compute_display_name(self):
        for loan in self:
            loan.display_name = f"{loan.book_id.name or ''} - {loan.borrower or ''}"

    def action_borrow(self):
        for loan in self:
            if loan.book_id.status != 'available':
                raise UserError('This book is not available.')
            loan.book_id.status = 'borrowed'
            loan.state = 'borrowed'
        return True

    def action_return(self):
        for loan in self:
            if loan.state != 'borrowed':
                raise UserError('Only a borrowed loan can be returned.')
            loan.book_id.status = 'available'
            loan.return_date = fields.Date.today()
            loan.state = 'returned'
        return True

    @api.constrains('book_id')
    def _check_book_available(self):
        for loan in self:
            if loan.state == 'draft' and loan.book_id.status != 'available':
                raise ValidationError('This book is not available for loan.')
