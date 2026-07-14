print("CUSTOM RECRUITMENT CONTROLLER LOADED")

from odoo import http
from odoo.http import request


class RecruitmentWebsite(http.Controller):

    @http.route('/jobs', type='http', auth='public', website=True)
    def jobs_page(self, **kwargs):
        return request.render('custom_recruitment.jobs_page')

    @http.route('/jobs/submit', type='http', auth='public', website=True, methods=['POST'], csrf=False)
    def submit_application(self, **post):

        request.env['recruitment.request'].sudo().create({
            'name': post.get('name'),
            'email': post.get('email'),
            'phone': post.get('phone'),
            'city': post.get('city'),
            'country': post.get('country'),
            'position': post.get('position'),
            'experience': post.get('experience'),
        })    

        return request.render('custom_recruitment.thank_you_page')