# -*- coding: utf-8 -*-
from odoo import fields, models


class CrmLead(models.Model):
    """Reflejo del Buyer Persona del contacto en la oportunidad.

    Todos los campos son related al partner_id con readonly=False: lo que se
    edita acá se guarda directamente en el contacto (y viceversa).
    """
    _inherit = 'crm.lead'

    # Moneda auxiliar (la del contacto)
    x_bp_currency_id = fields.Many2one(
        related='partner_id.x_bp_currency_id', readonly=True)

    # Sección A — Clasificación y rol
    x_bp_segment_id = fields.Many2one(
        related='partner_id.x_bp_segment_id', readonly=False)
    x_bp_role = fields.Selection(
        related='partner_id.x_bp_role', readonly=False)
    x_bp_person_type = fields.Selection(
        related='partner_id.x_bp_person_type', readonly=False)
    x_bp_is_decisor = fields.Boolean(
        related='partner_id.x_bp_is_decisor', readonly=False)
    x_bp_decisor_id = fields.Many2one(
        related='partner_id.x_bp_decisor_id', readonly=False)
    x_bp_icp_fit = fields.Selection(
        related='partner_id.x_bp_icp_fit', readonly=False)

    # Sección B — Perfil y situación
    x_bp_company_size = fields.Selection(
        related='partner_id.x_bp_company_size', readonly=False)
    x_bp_structure = fields.Char(
        related='partner_id.x_bp_structure', readonly=False)
    x_bp_current_system = fields.Selection(
        related='partner_id.x_bp_current_system', readonly=False)
    x_bp_revenue = fields.Monetary(
        related='partner_id.x_bp_revenue', readonly=False,
        currency_field='x_bp_currency_id')
    x_bp_channels = fields.Char(
        related='partner_id.x_bp_channels', readonly=False)

    # Sección C — Disparadores y conciencia
    x_bp_trigger_ids = fields.Many2many(
        related='partner_id.x_bp_trigger_ids', readonly=False)
    x_bp_awareness = fields.Selection(
        related='partner_id.x_bp_awareness', readonly=False)
    x_bp_temperature = fields.Selection(
        related='partner_id.x_bp_temperature', readonly=False)

    # Sección D — Dolores (cuatro niveles)
    x_bp_pain_visible = fields.Text(
        related='partner_id.x_bp_pain_visible', readonly=False)
    x_bp_pain_economic = fields.Text(
        related='partner_id.x_bp_pain_economic', readonly=False)
    x_bp_pain_cost_monthly = fields.Monetary(
        related='partner_id.x_bp_pain_cost_monthly', readonly=False,
        currency_field='x_bp_currency_id')
    x_bp_pain_emotional = fields.Text(
        related='partner_id.x_bp_pain_emotional', readonly=False)
    x_bp_pain_strategic = fields.Text(
        related='partner_id.x_bp_pain_strategic', readonly=False)
    x_bp_pain_ids = fields.Many2many(
        related='partner_id.x_bp_pain_ids', readonly=False)
    x_bp_client_words = fields.Text(
        related='partner_id.x_bp_client_words', readonly=False)

    # Sección E — Motivaciones
    x_bp_motivation = fields.Selection(
        related='partner_id.x_bp_motivation', readonly=False)
    x_bp_keeps_awake = fields.Text(
        related='partner_id.x_bp_keeps_awake', readonly=False)
    x_bp_success_measure = fields.Text(
        related='partner_id.x_bp_success_measure', readonly=False)
    x_bp_fears = fields.Text(
        related='partner_id.x_bp_fears', readonly=False)

    # Sección F — Decisión y calificación
    x_bp_budget = fields.Selection(
        related='partner_id.x_bp_budget', readonly=False)
    x_bp_target_date = fields.Date(
        related='partner_id.x_bp_target_date', readonly=False)
    x_bp_date_reason = fields.Char(
        related='partner_id.x_bp_date_reason', readonly=False)
    x_bp_decision_process = fields.Text(
        related='partner_id.x_bp_decision_process', readonly=False)
    x_bp_veto_players = fields.Text(
        related='partner_id.x_bp_veto_players', readonly=False)
    x_bp_success_criteria = fields.Text(
        related='partner_id.x_bp_success_criteria', readonly=False)
    x_bp_qualification_notes = fields.Text(
        related='partner_id.x_bp_qualification_notes', readonly=False)

    # Sección G — Comunicación y seguimiento
    x_bp_channel = fields.Selection(
        related='partner_id.x_bp_channel', readonly=False)
    x_bp_best_time = fields.Char(
        related='partner_id.x_bp_best_time', readonly=False)
    x_bp_objections = fields.Text(
        related='partner_id.x_bp_objections', readonly=False)
    x_bp_next_step = fields.Char(
        related='partner_id.x_bp_next_step', readonly=False)
    x_bp_next_step_date = fields.Date(
        related='partner_id.x_bp_next_step_date', readonly=False)

    # Sección H — Scoring (solo lectura: se calculan en el contacto)
    x_bp_completeness = fields.Integer(
        related='partner_id.x_bp_completeness', readonly=True)
    x_bp_avatar_state = fields.Selection(
        related='partner_id.x_bp_avatar_state', readonly=True)
