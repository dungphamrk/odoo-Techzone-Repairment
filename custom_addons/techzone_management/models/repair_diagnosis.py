# -*- coding: utf-8 -*-

from odoo import models, fields, api


class RepairDiagnosis(models.Model):
    """
    Mẫu Checklist để kiểm tra thiết bị (Loa, Mic, Màn hình, Cảm ứng...)
    """
    _name = 'repair.diagnosis'
    _description = 'Mẫu kiểm tra thiết bị'
    _order = 'sequence, name'

    name = fields.Char(
        string='Hạng mục kiểm tra',
        required=True,
        help='Tên hạng mục: Loa, Mic, Màn hình, Cảm ứng, Camera...'
    )
    
    description = fields.Text(
        string='Mô tả',
        help='Mô tả chi tiết về mục kiểm tra'
    )
    
    is_active = fields.Boolean(
        string='Kích hoạt',
        default=True,
        help='Chỉ các hạng mục được kích hoạt mới xuất hiện trong checklist'
    )
    
    sequence = fields.Integer(
        string='Thứ tự',
        default=10,
        help='Thứ tự hiển thị trong danh sách'
    )


class RepairOrderChecklist(models.Model):
    """
    Kết quả checklist cho từng phiếu sửa chữa (quan hệ 1-nhiều với repair.order)
    """
    _name = 'repair.order.checklist'
    _description = 'Kết quả kiểm tra phiếu sửa chữa'
    _order = 'sequence, id'

    order_id = fields.Many2one(
        comodel_name='repair.order',
        string='Phiếu sửa chữa',
        required=True,
        ondelete='cascade'
    )
    
    diagnosis_id = fields.Many2one(
        comodel_name='repair.diagnosis',
        string='Hạng mục',
        required=True,
        help='Hạng mục kiểm tra từ mẫu'
    )
    
    diagnosis_name = fields.Char(
        string='Tên hạng mục',
        related='diagnosis_id.name',
        readonly=True
    )
    
    result = fields.Selection(
        string='Kết quả',
        selection=[
            ('completed', 'Hoàn thành'),
            ('in_progress', 'Đang thực thi'),
            ('cannot_fix', 'Không thể sửa'),
            ('na', 'Không áp dụng'),
        ],
        default='na',
        required=True,
        help='Kết quả kiểm tra'
    )
    
    state = fields.Selection(
        string='Trạng thái',
        selection=[
            ('draft', 'Chưa kiểm tra'),
            ('checking', 'Đang kiểm tra'),
            ('done', 'Hoàn thành'),
        ],
        default='draft',
        required=True,
        help='Trạng thái kiểm tra'
    )
    
    note = fields.Text(
        string='Ghi chú',
        help='Ghi chú thêm về kết quả kiểm tra'
    )
    
    sequence = fields.Integer(
        string='Thứ tự',
        related='diagnosis_id.sequence',
        store=True,
        readonly=True
    )
    
    checked_by = fields.Many2one(
        comodel_name='res.users',
        string='Người kiểm tra',
        default=lambda self: self.env.user
    )
    
    check_date = fields.Datetime(
        string='Ngày kiểm tra',
        default=fields.Datetime.now
    )
    
    def action_confirm(self):
        """
        Xác nhận hoàn thành kiểm tra.
        Sau khi xác nhận, không thể thay đổi kết quả nữa.
        """
        for record in self:
            record.state = 'done'
    
    def action_reset_to_draft(self):
        """
        Đặt lại trạng thái về Chưa kiểm tra (chỉ Manager)
        """
        for record in self:
            record.state = 'draft'
