# -*- coding: utf-8 -*-
{
    'name': "La Résidence — Caisse sur tablette",
    'version': '19.0.2',
    'category': 'Point of Sale',
    'summary': "Ajustements d'affichage de la caisse pour les tablettes de salle",
    'description': """
Les tablettes de salle font tourner la caisse dans l'application Odoo, sans
réglage de zoom. Leur largeur utile passe sous le seuil à partir duquel Odoo
réorganise l'écran produit, et des commandes courantes deviennent alors
inatteignables.

Ce module regroupe les ajustements d'affichage rendus nécessaires par ce
format d'écran. Il ne touche à aucune donnée et n'ajoute aucun champ : il ne
modifie que des gabarits de l'interface de caisse.

**Bouton « Actions » (11/12/2026).** Odoo masque le bouton « … » qui ouvre le
panneau Actions dès que la largeur utile descend sous 768 px :

    get isSmallProductScreen() { return this.ui.size < SIZES.MD; }

Ce panneau contient l'Addition, la Remise et le Fractionnement. Sur les
tablettes de salle il n'existe aucun autre accès : le second déclencheur
prévu par Odoo s'affiche à côté de la flèche de retour, absente de cette
disposition. L'addition ne pouvait donc plus être imprimée pour signature.
Un bouton « Actions » est ajouté dans la barre du haut, qui reste visible
quelle que soit la largeur. Il ouvre le panneau d'Odoo, inchangé. La rangée
de boutons de la commande n'est pas modifiée : elle est déjà pleine à quatre
boutons sur ce format d'écran.
    """,
    'author': 'Djakaridja Traore',
    'license': 'LGPL-3',
    'depends': [
        'point_of_sale',
        'pos_restaurant',
    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'laresidence_pos_tablette/static/src/app/navbar_button.js',
            'laresidence_pos_tablette/static/src/app/navbar_button.xml',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
}
