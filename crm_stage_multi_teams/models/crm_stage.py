# -*- coding: utf-8 -*-
from odoo import api, fields, models


class CrmStage(models.Model):
    _inherit = "crm.stage"

    # New many2many replacing the classic single 'team_id'
    team_ids = fields.Many2many(
        "crm.team",
        "crm_stage_team_rel",
        "stage_id",
        "team_id",
        string="Teams",
        help="If left empty, the stage is available to all teams. "
             "Otherwise, only the selected teams can use this stage."
    )
