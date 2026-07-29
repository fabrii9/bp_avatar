# -*- coding: utf-8 -*-
from odoo import api, fields, models


class ResPartner(models.Model):
    """Extensión del contacto con la ficha de Buyer Persona (avatar)."""
    _inherit = 'res.partner'

    # Moneda auxiliar para los campos monetarios (la de la compañía del contacto)
    x_bp_currency_id = fields.Many2one(
        'res.currency', string='Moneda',
        related='company_id.currency_id', readonly=True)

    # ------------------------------------------------------------------
    # Sección A — Clasificación y rol
    # ------------------------------------------------------------------
    x_bp_segment_id = fields.Many2one(
        'bp.segment', string='Segmento', ondelete='set null')
    x_bp_role = fields.Selection(
        selection=[
            ('decisor_economico', 'Decisor económico'),
            ('usuario', 'Usuario'),
            ('tecnico', 'Técnico'),
            ('champion', 'Champion'),
            ('coach', 'Coach'),
            ('bloqueador', 'Bloqueador'),
            ('influenciador', 'Influenciador'),
        ],
        string='Rol en la compra')
    x_bp_person_type = fields.Selection(
        selection=[
            ('dueno', 'Dueño/socio'),
            ('hijo', 'Hijo/sucesor'),
            ('gerente', 'Gerente'),
            ('encargado', 'Encargado'),
            ('administrativo', 'Administrativo'),
            ('contador', 'Contador externo'),
            ('sistemas', 'Responsable de sistemas'),
            ('otro', 'Otro'),
        ],
        string='Tipo de persona')
    x_bp_is_decisor = fields.Boolean(string='¿Es el decisor final?')
    x_bp_decisor_id = fields.Many2one(
        'res.partner', string='¿Quién decide?', ondelete='set null')
    x_bp_icp_fit = fields.Selection(
        selection=[
            ('a', 'A — Ideal'),
            ('b', 'B — Posible'),
            ('c', 'C — Fuera de target'),
        ],
        string='Fit ICP')

    # ------------------------------------------------------------------
    # Sección B — Perfil y situación
    # ------------------------------------------------------------------
    x_bp_company_size = fields.Selection(
        selection=[
            ('s1', '1–3 (anti-target)'),
            ('s2', '4–10'),
            ('s3', '10–50'),
            ('s4', '50–100'),
            ('s5', '+100'),
        ],
        string='Tamaño (empleados)')
    x_bp_structure = fields.Char(string='Estructura')
    x_bp_current_system = fields.Selection(
        selection=[
            ('excel', 'Excel/papel'),
            ('trello', 'Trello'),
            ('viejo', 'Sistema viejo local'),
            ('otro_erp', 'Otro ERP'),
            ('odoo_ce', 'Odoo Community'),
            ('odoo_ee', 'Odoo Enterprise'),
            ('ninguno', 'Ninguno'),
        ],
        string='Sistema actual')
    x_bp_revenue = fields.Monetary(
        string='Facturación estimada', currency_field='x_bp_currency_id')
    x_bp_channels = fields.Char(string='Canales de venta')

    # ------------------------------------------------------------------
    # Sección C — Disparadores y conciencia
    # ------------------------------------------------------------------
    x_bp_trigger_ids = fields.Many2many(
        'bp.trigger', string='Disparadores activos')
    x_bp_awareness = fields.Selection(
        selection=[
            ('n1', '1 — Siente el dolor, no nombra solución'),
            ('n2', '2 — Sabe que necesita un sistema'),
            ('n3', '3 — Compara opciones'),
            ('n4', '4 — Evalúa Odoo específicamente'),
            ('n5', '5 — Ya tiene Odoo y sufre'),
        ],
        string='Nivel de conciencia')
    x_bp_temperature = fields.Selection(
        selection=[
            ('caliente', 'Caliente'),
            ('tibio', 'Tibio'),
            ('frio', 'Frío'),
            ('nutrir', 'Nutrir'),
        ],
        string='Temperatura')

    # ------------------------------------------------------------------
    # Sección D — Dolores (cuatro niveles)
    # ------------------------------------------------------------------
    x_bp_pain_visible = fields.Text(string='Dolor visible (operativo)')
    x_bp_pain_economic = fields.Text(string='Dolor económico')
    x_bp_pain_cost_monthly = fields.Monetary(
        string='Costo mensual del dolor', currency_field='x_bp_currency_id')
    x_bp_pain_emotional = fields.Text(string='Dolor emocional')
    x_bp_pain_strategic = fields.Text(string='Dolor estratégico')
    x_bp_pain_ids = fields.Many2many('bp.pain', string='Dolores típicos')
    x_bp_client_words = fields.Text(string='Sus palabras exactas')

    # ------------------------------------------------------------------
    # Sección E — Motivaciones
    # ------------------------------------------------------------------
    x_bp_motivation = fields.Selection(
        selection=[
            ('dinero', 'Dinero'),
            ('tiempo', 'Tiempo'),
            ('seguridad', 'Seguridad'),
            ('estatus', 'Estatus'),
            ('pertenencia', 'Pertenencia'),
            ('crecimiento', 'Crecimiento'),
        ],
        string='Motivación dominante')
    x_bp_keeps_awake = fields.Text(string='Qué le quita el sueño')
    x_bp_success_measure = fields.Text(string='Cómo mide su éxito')
    x_bp_fears = fields.Text(string='Qué teme de un proyecto así')

    # ------------------------------------------------------------------
    # Sección F — Decisión y calificación
    # ------------------------------------------------------------------
    x_bp_budget = fields.Selection(
        selection=[
            ('confirmado', 'Confirmado'),
            ('posible', 'Posible'),
            ('sin_presupuesto', 'Sin presupuesto'),
            ('desconocido', 'Desconocido'),
        ],
        string='Presupuesto')
    x_bp_target_date = fields.Date(string='Fecha objetivo')
    x_bp_date_reason = fields.Char(string='Motivo de la fecha')
    x_bp_decision_process = fields.Text(string='Proceso de decisión')
    x_bp_veto_players = fields.Text(string='Quién veta / influye')
    x_bp_success_criteria = fields.Text(string='Criterio de éxito del proyecto')
    x_bp_qualification_notes = fields.Text(
        string='Notas de calificación (BANT/MEDDIC)')

    # ------------------------------------------------------------------
    # Sección G — Comunicación y seguimiento
    # ------------------------------------------------------------------
    x_bp_channel = fields.Selection(
        selection=[
            ('whatsapp', 'WhatsApp'),
            ('llamada', 'Llamada'),
            ('email', 'Email'),
            ('linkedin', 'LinkedIn'),
            ('presencial', 'Presencial'),
        ],
        string='Canal preferido')
    x_bp_best_time = fields.Char(string='Mejor horario')
    x_bp_objections = fields.Text(string='Objeciones que planteó')
    x_bp_next_step = fields.Char(string='Próximo paso')
    x_bp_next_step_date = fields.Date(string='Fecha del próximo paso')

    # ------------------------------------------------------------------
    # Sección H — Scoring (calculados)
    # ------------------------------------------------------------------
    x_bp_completeness = fields.Integer(
        string='% de completitud', compute='_compute_x_bp_completeness',
        store=True)
    x_bp_avatar_state = fields.Selection(
        selection=[
            ('vacio', 'Vacío'),
            ('inicial', 'Inicial'),
            ('perfilado', 'Perfilado'),
            ('completo', 'Completo'),
        ],
        string='Estado del avatar', compute='_compute_x_bp_avatar_state',
        store=True)

    # 15 campos clave que cambian una conversación comercial (ver diseño §6)
    BP_KEY_FIELDS = [
        'x_bp_segment_id', 'x_bp_role', 'x_bp_person_type', 'x_bp_icp_fit',
        'x_bp_current_system', 'x_bp_trigger_ids', 'x_bp_awareness',
        'x_bp_temperature', 'x_bp_pain_visible', 'x_bp_pain_economic',
        'x_bp_motivation', 'x_bp_decision_process', 'x_bp_channel',
        'x_bp_objections', 'x_bp_next_step',
    ]

    @api.depends(*BP_KEY_FIELDS)
    def _compute_x_bp_completeness(self):
        total = len(self.BP_KEY_FIELDS)
        for partner in self:
            # Vale cualquier valor cargado: selección, m2o/m2m, texto o fecha
            completados = sum(1 for fname in self.BP_KEY_FIELDS if partner[fname])
            partner.x_bp_completeness = round(completados / total * 100)

    @api.depends('x_bp_completeness')
    def _compute_x_bp_avatar_state(self):
        for partner in self:
            pct = partner.x_bp_completeness
            if pct <= 25:
                partner.x_bp_avatar_state = 'vacio'
            elif pct <= 50:
                partner.x_bp_avatar_state = 'inicial'
            elif pct <= 80:
                partner.x_bp_avatar_state = 'perfilado'
            else:
                partner.x_bp_avatar_state = 'completo'
