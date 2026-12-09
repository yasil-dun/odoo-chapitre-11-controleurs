# fields fournit les types de champs et models.Model sert de base aux modèles Odoo.
from odoo import fields, models


# Chaque enregistrement de ce modèle représente un livre de la médiathèque.
class BiblioWebBook(models.Model):
    # Nom technique utilisé par le contrôleur pour retrouver le modèle.
    _name = 'biblio.web.book'
    # Libellé qui décrit le modèle aux utilisateurs.
    _description = 'Livre présenté sur le site'
    # Par défaut, search renvoie les livres triés par titre (le champ name).
    _order = 'name'

    # Char contient un texte court. required=True oblige à donner un titre.
    name = fields.Char('Titre', required=True)
    # Le libellé « Auteur » apparaît sur le formulaire. Le champ est facultatif.
    author = fields.Char('Auteur')
    # Integer contient un nombre entier. À zéro, le site affiche « Tous empruntés ».
    copies_available = fields.Integer('Exemplaires disponibles')
    # Text permet de saisir un résumé sur plusieurs lignes.
    summary = fields.Text('Résumé')
    # Boolean correspond à une case à cocher. Par défaut elle est décochée.
    is_published = fields.Boolean('Publié sur le site')
    # help affiche une aide à la saisie. La confidentialité côté site vient du choix
    # des champs affichés dans les templates.
    internal_note = fields.Char('Note interne', help="Confidentiel : ne doit jamais apparaître sur le site.")
