# http fournit la classe Controller et le décorateur route.
from odoo import http
# request représente la requête du visiteur : elle permet de lire la base et de répondre.
from odoo.http import request


# En héritant de http.Controller, cette classe regroupe les adresses du site.
class BiblioSite(http.Controller):
    # auth='public' autorise aussi les visiteurs déconnectés.
    # type='http' permet ici de répondre avec une page HTML. website=True
    # permet à Odoo de tenir compte du site visité et de sa langue.
    # C’est le t-call="website.layout" du template qui affiche le menu et le pied de page.
    @http.route('/livres', type='http', auth='public', website=True)
    # self représente le contrôleur. **kw recueille les éventuels paramètres supplémentaires.
    def books(self, **kw):
        # request.env donne accès aux modèles. Le visiteur public ne peut pas lire
        # ces livres avec ses droits habituels. sudo() passe outre les droits
        # pour cette recherche, d’où le filtre explicite sur les livres publiés.
        # Dans le filtre, '=' compare le champ à True. Le signe = après books range le résultat dans la variable.
        books = request.env['biblio.web.book'].sudo().search([('is_published', '=', True)])
        # La clé 'books' donne son nom à la variable utilisée dans le template.
        return request.render('biblio_site.books', {'books': books})

    # Les chevrons indiquent la partie variable de l’adresse. book_id arrive dans la méthode ci-dessous.
    @http.route('/livres/<int:book_id>', type='http', auth='public', website=True)
    def book_page(self, book_id, **kw):
        # Dans /livres/3, le convertisseur int donne à book_id la valeur 3.
        # browse désigne le livre ; exists vérifie sa présence en base.
        book = request.env['biblio.web.book'].sudo().browse(book_id).exists()
        # La fiche peut être ouverte directement, sans passer par la liste.
        # On vérifie donc ici aussi la publication, avant de rendre la page.
        if not book or not book.is_published:
            # return arrête la méthode ici et envoie une réponse HTTP 404 (« page introuvable »).
            return request.not_found()
        # Dans le dictionnaire, 'book' est le nom que le template utilise et book est le livre trouvé.
        return request.render('biblio_site.book_page', {'book': book})
