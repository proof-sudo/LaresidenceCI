/** Bouton « Actions » dans la barre du haut de la caisse.
 *
 *  Ouvre le meme panneau que le bouton « … » de la rangee de commande,
 *  que Odoo masque sous 768 px de largeur utile. Rien d'autre ne change :
 *  le panneau et ses actions restent ceux d'Odoo.
 */
import { patch } from "@web/core/utils/patch";
import { useService } from "@web/core/utils/hooks";
import { Navbar } from "@point_of_sale/app/components/navbar/navbar";
import { ControlButtonsPopup } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";

patch(Navbar.prototype, {
    setup() {
        super.setup(...arguments);
        this.laresidenceDialog = useService("dialog");
    },

    onClickLaresidenceActions() {
        if (!this.pos.getOrder()) {
            return;
        }
        this.laresidenceDialog.add(ControlButtonsPopup);
    },
});
