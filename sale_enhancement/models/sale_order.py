from odoo import api,fields,models
from odoo.exceptions import ValidationError
from datetime import timedelta



class ResPartners(models.Model):
    _inherit = 'res.partner'


    customer_ratings = fields.Integer(string="Customer Rating",default=0)

    @api.constrains('customer_ratings')
    def _customer_rating_constraint(self):
        for rec in self:
            if rec.customer_ratings < 0 or rec.customer_ratings > 5:
                raise ValidationError("Customer Rating must be between 0 to 5")
    
        


class SaleOrders(models.Model):
    _inherit = 'sale.order'

    delivery_deadline = fields.Date(string="Delivery Deadline")
    priority_level = fields.Selection([
        ('low','Low'),
        ('medium','Medium'),
        ('high','High')
    ],default="medium",string="Priority Level")
    is_deadline_overdue = fields.Boolean(string="Deadline Overdue", compute="_compute_deadline_overdue",store=True)
    deadline_delay_days = fields.Integer(string="Deadline Delay Days",compute="_compute_deadline_delay_days", store=True, default=0)
    customer_rating = fields.Float(string="Customer Rating",default=0.0)

    @api.onchange('partner_id')
    def get_customer_rating(self):
        for rec in self:
            rec.customer_rating = rec.partner_id.customer_ratings

    @api.depends('delivery_deadline')
    def _compute_deadline_overdue(self):
        for rec in self:
            order_date = rec.date_order.date() if rec.date_order else fields.Date.today()
            if rec.delivery_deadline and order_date > rec.delivery_deadline:
                rec.is_deadline_overdue = True
            else : 
                rec.is_deadline_overdue = False
            
 
    @api.depends('is_deadline_overdue','delivery_deadline')
    def _compute_deadline_delay_days(self):
        for rec in self:
            order_date = rec.date_order.date() if rec.date_order else fields.Date.today()
            if rec.is_deadline_overdue:
                rec.deadline_delay_days = (order_date - rec.delivery_deadline).days
            else : 
                rec.deadline_delay_days = 0


    @api.constrains('customer_rating')
    def _customer_rating_constraint(self):
        for rec in self:
            if rec.customer_rating < 0 or rec.customer_rating > 5:
                raise ValidationError("Customer Rating must be between 0 to 5")
            
    @api.onchange('delivery_deadline','priority_level')
    def priority_constrain(self):
        for rec in self:
            order_date = rec.date_order.date() if rec.date_order else fields.Date.today()
            limit_date = order_date + timedelta(days=3)
            if rec.priority_level == 'high' and rec.delivery_deadline and rec.delivery_deadline > limit_date  :
                raise ValidationError("Delivery Deadline must be within 3 days of order date as its priority is High.")
                


    def action_confirm(self):
        if not self.delivery_deadline : 
            raise ValidationError("Please set a Delivery Deadline before confirming the order.")
        return super(SaleOrders, self).action_confirm()
    


    @api.model
    def fields_get(self, allfields=None, attributes=None):
        res = super().fields_get(allfields=allfields, attributes=attributes)
        if 'priority_level' in res:
            if self.env.user.has_group('sale_enhancement.sales_userrs'):
                res['priority_level']['readonly'] = True
                res['priority_level']['help'] = 'Only Sales Manager can edit this field.'  
        
        if 'delivery_deadline' in res:
            if self.env.user.has_group('sale_enhancement.sales_userrs'):
                res['delivery_deadline']['readonly'] = True
                res['delivery_deadline']['help'] = 'Only Sales Manager can edit this field.'  
        return res
    

    def extend_deadline(self):
        for rec in self:
            if rec.delivery_deadline :
                rec.delivery_deadline += timedelta(days=3)
                rec.message_post(body="Deadline extended by 3 days.")
            else:
                raise ValidationError("There is no Delivery Deadline set.")
            

    def _overdue_cron(self):
        orders = self.search([])

        if orders:
            orders._compute_deadline_overdue()
            orders._compute_deadline_delay_days()