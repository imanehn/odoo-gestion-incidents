from odoo import models, fields

class Incident(models.Model):
    _name = 'incident.simple'
    _description = 'Incident Simple'

    name = fields.Char(string="Titre de l'incident", required=True)
    description = fields.Text(string="Description")
    date_incident = fields.Date(
        string="Date de l'incident",
        default=fields.Date.today
    )
    state = fields.Selection(
        [
            ('nouveau', 'Nouveau'),
            ('en_cours', 'En cours'),
            ('resolu', 'Résolu')
        ],
        string="Statut",
        default='nouveau'
    )
    user_id = fields.Many2one(
        'res.users',
        string="Responsable",
        default=lambda self: self.env.user
    )
