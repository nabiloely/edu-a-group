{
    "name": "Education Custom Base",
    "summary": "Base customizations for the standalone educational Odoo project.",
    "version": "19.0.1.0.0",
    "category": "Education",
    "author": "edu-a-group",
    "license": "LGPL-3",
    "depends": ["base", "mail"],
    "data": [
        "security/ir.model.access.csv",
        "views/edu_custom_note_views.xml",
    ],
    "application": True,
    "installable": True,
}

