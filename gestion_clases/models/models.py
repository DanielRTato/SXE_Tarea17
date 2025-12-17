# -*- coding: utf-8 -*-
from odoo import models, fields, api


class gestion_clases(models.Model):
    _name = 'gestion_clases.gestion_clases'
    _description = 'gestion_clases.gestion_clases'

    name = fields.Char(string="NAME", required=True)
    phone = fields.Char(string="PHONE", required=True)
    address = fields.Text(string="ADDRESS")
    cursos = fields.Selection([
        ("basico_medio_superior", "Básico, Medio y Superior"),
        ("solo_superior", "Solo Superior"),
        ("medio_superior", "Medio y Superior"),
    ], string="CURSOS")
    horas_mensuales = fields.Integer(string="HORAS MENSUALES")
    horas_anuales = fields.Integer(string="HORAS ANUALES", compute="_compute_horas_anuales")


    @api.depends('horas_mensuales')
    def _compute_horas_anuales(self):
        for record in self:
            record.horas_anuales = record.horas_mensuales * 12
