# -*- coding: utf-8 -*-
#
# Copyright 2014    - Davide Corio <davide.corio@abstract.it>
# Copyright 2015-16 - Lorenzo Battistini - Agile Business Group
# Copyright 2018-19 - Odoo Italia Associazione <https://www.odoo-italia.org>
# Copyright 2018-26 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).
#
{
    "name": "Fiscal payment term",
    "summary": "Electronic & Fiscal invoices payment",
    "version": "10.0.1.0.2",
    "category": "Localization/Italy",
    "author": "Odoo Italia Associazione," "Odoo Community Association (OCA)",
    "website": "https://github.com/OCA/l10n-italy",
    "license": "LGPL-3",
    "depends": [
        "account",
        "l10n_it_ade",
    ],
    "version_depends": ["l10n_it_ade>=10.0.0.3.11"],
    "data": [
        "security/ir.model.access.csv",
        "views/payment_term_view.xml",
        "views/payment_method_view.xml",
        "data/fatturapa_data.xml",
    ],
    "installable": True,
    "pre_init_hook": "check_4_depending",
}
