{
    'name': 'Gestion des Incidents',
    'version': '1.0',
    'summary': 'Gestion des incidents simples',
    'description': """
Module de gestion des incidents simples.
Permet de déclarer, suivre et traiter des incidents internes.
""",
    'category': 'Operations',
    'author': 'IMANE',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/incident_views.xml',
    ],
    'installable': True,
    'application': True,
}
