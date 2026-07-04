from odoo import fields, models, api
from odoo.exceptions import ValidationError
from datetime import date
class JobApplication(models.Model):
    _name = 'job.application'
    _description = 'Job Application'
    _order = 'date_applied desc, id desc'
    
    company_name = fields.Char(string='Company Name', required=True)
    position = fields.Char(string='Position', required=True)
    location = fields.Char(string='Location')
    
    state = fields.Selection([
        ('applied', 'Applied'),
        ('interview', 'Interview'),
        ('technical', 'Technical Test'),
        ('offer', 'Offer'),
        ('rejected', 'Rejected'),
    ], string='Status', default='applied', required=True)
    
    date_applied = fields.Date(string='Date Applied', default=fields.Date.today)
    
    salary_expectation = fields.Float(string='Salary Expectation')
    notes = fields.Text(string='Notes')
    job_url = fields.Char(string='Job URL')
    days_since_applied = fields.Integer(
    string='Days Since Applied',
    compute='_compute_days_since_applied',
    store=True,
    )

    @api.depends('date_applied')
    def _compute_days_since_applied(self):
        for record in self:
            if record.date_applied:
                record.days_since_applied = (date.today() - record.date_applied).days
            else:
                record.days_since_applied = 0
    _sql_constraints = [
    (
        'unique_company_position',
        'UNIQUE(company_name, position)',
        'You have already applied to this position at this company.',
    ),
    ]

    @api.constrains('date_applied')
    def _check_date_applied(self):
        for record in self:
            if record.date_applied and record.date_applied > date.today():
                raise ValidationError(
                    'Date Applied cannot be in the future.'
                )