import re
from datetime import date

from odoo import models, fields, api
from odoo.exceptions import UserError, ValidationError


class RecruitmentRequest(models.Model):
    _name = "recruitment.request"
    _description = "Recruitment Request"

    # =====================
    # Applicant Information
    # =====================
    name = fields.Char(string="Applicant Full Name")
    phone = fields.Char(string="Phone")
    email = fields.Char(string="Email")
    position = fields.Char(string="Position")
    experience = fields.Text(string="Experience")
    city = fields.Char(string="City")
    country = fields.Char(string="Country")
    # =====================
    # Interview
    # =====================
    interview_date = fields.Date(string="Interview Date")
    agreed_salary = fields.Float(string="Agreed Salary")

    interview_status = fields.Selection([
        ('pending', 'Pending'),
        ('passed', 'Passed'),
        ('failed', 'Failed')
    ], string="Interview Status", default='pending')

    # =====================
    # Exam
    # =====================
    exam_score = fields.Float(string="Exam Score")

    # =====================
    # Workflow
    # =====================
    stage = fields.Selection([
        ('draft', 'Draft'),
        ('under_ceo_review', 'CEO Review'),
        ('interview_scheduled', 'Interview'),
        ('exam_scheduled', 'Exam'),
        ('hired', 'Hired'),
        ('rejected', 'Rejected')
    ], string="Status", default='draft')

    # =====================
    # Buttons
    # =====================
    def action_send_to_ceo(self):
        for record in self:
            record.stage = 'under_ceo_review'

    def action_schedule_interview(self):
        for record in self:
            if not record.interview_date:
                raise UserError("Please select an interview date.")

            if record.agreed_salary <= 0:
                raise UserError("Please enter a valid agreed salary.")

            record.stage = 'interview_scheduled'

    def action_pass_interview(self):
        for record in self:
            record.interview_status = 'passed'
            record.stage = 'exam_scheduled'

    def action_submit_exam(self):
        for record in self:
            if record.exam_score >= 50:
                record.stage = 'hired'
            else:
                record.stage = 'rejected'

    # =====================
    # Validations
    # =====================

    @api.constrains('phone')
    def _check_phone(self):
        pattern = r'^(09\d{8}|\+2519\d{8})$'

        for record in self:
            if record.phone and not re.match(pattern, record.phone):
                raise ValidationError(
                    "Phone number must be in the format 09XXXXXXXX or +2519XXXXXXXX."
                )

    @api.constrains('email')
    def _check_email(self):
        pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

        for record in self:
            if record.email and not re.match(pattern, record.email):
                raise ValidationError(
                    "Please enter a valid email address."
                )

    @api.constrains('interview_date')
    def _check_interview_date(self):
        for record in self:
            if record.interview_date and record.interview_date < date.today():
                raise ValidationError(
                    "Interview date cannot be in the past."
                )

    @api.constrains('exam_score')
    def _check_exam_score(self):
        for record in self:
            if record.exam_score < 0 or record.exam_score > 100:
                raise ValidationError(
                    "Exam score must be between 0 and 100."
                )

    @api.constrains('agreed_salary')
    def _check_agreed_salary(self):
        for record in self:
            if record.agreed_salary <= 0:
                raise ValidationError(
                    "Agreed salary must be greater than 0."
                )