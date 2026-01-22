# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class RepairOrderCancelWizard(models.TransientModel):
    _name = 'repair.order.cancel.wizard'
    _description = 'Wizard hủy phiếu sửa chữa'

    order_id = fields.Many2one(
        comodel_name='repair.order',
        string='Phiếu sửa chữa',
        required=True,
        readonly=True
    )
    
    cancel_reason = fields.Text(
        string='Lý do hủy',
        required=True,
        help='Nhập lý do hủy phiếu sửa chữa'
    )

    def action_confirm_cancel(self):
        """Xác nhận hủy phiếu với lý do"""
        self.ensure_one()
        if not self.cancel_reason:
            raise ValidationError('Vui lòng nhập lý do hủy!')
        
        self.order_id.write({
            'state': 'cancel',
            'cancel_reason': self.cancel_reason,
            'date_cancelled': fields.Datetime.now()
        })
        
        return {'type': 'ir.actions.act_window_close'}
