# -*- coding: utf-8 -*-
from odoo import fields, models


class BpSegment(models.Model):
    """Segmentos de mercado del buyer persona."""
    _name = 'bp.segment'
    _description = 'Segmento de buyer persona'
    _order = 'sequence, name'
    _rec_name = 'name'

    name = fields.Char(string='Nombre', required=True, translate=True)
    description = fields.Char(string='Descripción')
    sequence = fields.Integer(string='Secuencia', default=10)
    active = fields.Boolean(string='Activo', default=True)


class BpTrigger(models.Model):
    """Disparadores de compra (eventos que activan la necesidad)."""
    _name = 'bp.trigger'
    _description = 'Disparador de compra'
    _order = 'name'
    _rec_name = 'name'

    name = fields.Char(string='Nombre', required=True, translate=True)
    color = fields.Integer(string='Color')
    active = fields.Boolean(string='Activo', default=True)


class BpPain(models.Model):
    """Dolores típicos, asociados a un segmento."""
    _name = 'bp.pain'
    _description = 'Dolor típico'
    _order = 'segment_id, name'
    _rec_name = 'name'

    name = fields.Char(string='Nombre', required=True, translate=True)
    segment_id = fields.Many2one(
        'bp.segment', string='Segmento', ondelete='set null')
    color = fields.Integer(string='Color')
    active = fields.Boolean(string='Activo', default=True)
