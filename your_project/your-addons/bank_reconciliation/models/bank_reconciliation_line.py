# -*- coding: utf-8 -*-

from odoo import models, fields, api


class BankReconciliationLine(models.Model):
    _name = 'bank.reconciliation.line'
    _order = "date asc"

    bank_reconciliation_id = fields.Many2one('bank.reconciliation', string=u"Conciliación")
    date = fields.Date('Fecha')
    ref = fields.Char('Referencia')
    account_id = fields.Many2one('account.account', string="Cuenta")
    partner_id = fields.Many2one('res.partner', string="Empresa")
    debit = fields.Float("Débito")
    credit = fields.Float("Crédito")
    bank_reconciliated = fields.Boolean("Conciliado con el banco?")