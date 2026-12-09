{
    'name': 'Médiathèque — site web',
    'summary': "Exercice à rendre du chapitre 11 : contrôleurs et site web",
    'version': '19.0.1.0.0',
    'category': 'Training',
    'author': 'HELB — Cours ERP',
    'license': 'LGPL-3',
    # Odoo installe website avant ce module : il fournit la mise en page et le menu du site.
    'depends': ['website'],
    # Fichiers à charger dans cet ordre lors de l’installation ou de la mise à jour.
    'data': [
        # Dans le CSV, base.group_user désigne les utilisateurs internes. Les quatre 1 autorisent,
        # dans l’ordre, la lecture, la modification, la création et la suppression des livres.
        'security/ir.model.access.csv',
        # La liste et le formulaire servent au personnel qui gère les livres dans Odoo.
        'views/book_views.xml',
        # Odoo charge les deux pages QWeb et le lien du menu à l'installation.
        'views/templates.xml',
        # Ces trois exemples permettent de tester publication et disponibilité séparément.
        'data/book_data.xml',
    ],
    # Classe ce module parmi les applications d’Odoo.
    'application': True,
}
