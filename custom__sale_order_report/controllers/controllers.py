# -*- coding: utf-8 -*-
# from odoo import http


# class CustomSaleOrderReport(http.Controller):
#     @http.route('/custom__sale_order_report/custom__sale_order_report', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/custom__sale_order_report/custom__sale_order_report/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('custom__sale_order_report.listing', {
#             'root': '/custom__sale_order_report/custom__sale_order_report',
#             'objects': http.request.env['custom__sale_order_report.custom__sale_order_report'].search([]),
#         })

#     @http.route('/custom__sale_order_report/custom__sale_order_report/objects/<model("custom__sale_order_report.custom__sale_order_report"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('custom__sale_order_report.object', {
#             'object': obj
#         })
