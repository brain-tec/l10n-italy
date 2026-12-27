# -*- coding: utf-8 -*-
# Copyright 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).
"""Data of the old model italy.ade.tax.nature (l10n_it_ade up to 10.0.0.3.10) become
data of the OCA model account.tax.kind. The table is renamed, so record ids and all the
foreign keys stay valid.

This is a hook and not a migration script because l10n_it_account_tax_kind is a new
module of the database: Odoo does not run migration scripts of new modules."""

from odoo.exceptions import UserError
from openupgradelib import openupgrade

OLD_MODEL = "italy.ade.tax.nature"
NEW_MODEL = "account.tax.kind"
OLD_TABLE = "italy_ade_tax_nature"
NEW_TABLE = "account_tax_kind"
OLD_MODULE = "l10n_it_ade"
NEW_MODULE = "l10n_it_account_tax_kind"
# Records declared in data/account.tax.kind.csv
KIND_XMLID = r"^n[1-7](_[1-9])?$"


def pre_init_hook(cr):
    if not openupgrade.table_exists(cr, OLD_TABLE):
        return
    if openupgrade.table_exists(cr, NEW_TABLE):
        raise UserError(
            "Tables %s and %s both exist: tax natures cannot be migrated. "
            "Merge the two tables, then update again." % (OLD_TABLE, NEW_TABLE)
        )
    # External references of the fields are created again by the modules. They cannot be
    # renamed: field_account_tax_kind_id is also the field kind_id of account.tax
    openupgrade.logged_query(
        cr,
        "DELETE FROM ir_model_data WHERE model = 'ir.model.fields' AND name LIKE %s",
        ("field_" + OLD_TABLE + "_%",),
    )
    openupgrade.rename_tables(cr, [(OLD_TABLE, NEW_TABLE)])
    openupgrade.rename_models(cr, [(OLD_MODEL, NEW_MODEL)])
    # References not managed by rename_models()
    for table, column in (
        ("ir_ui_view", "model"),
        ("ir_act_window", "res_model"),
        ("ir_act_window", "src_model"),
        ("ir_values", "model"),
    ):
        openupgrade.logged_query(
            cr,
            "UPDATE %s SET %s = %%s WHERE %s = %%s" % (table, column, column),
            (NEW_MODEL, OLD_MODEL),
        )
    # The unique constraint on code is declared with another name by l10n_it_ade
    old_constraint = OLD_TABLE + "_code"
    openupgrade.logged_query(
        cr,
        "ALTER TABLE %s DROP CONSTRAINT IF EXISTS %s_code" % (NEW_TABLE, NEW_TABLE),
    )
    openupgrade.logged_query(
        cr, "DELETE FROM ir_model_constraint WHERE name = %s", (old_constraint,)
    )
    # External references of the records
    cr.execute(
        "SELECT name FROM ir_model_data WHERE module = %s AND model = %s AND name ~ %s",
        (OLD_MODULE, NEW_MODEL, KIND_XMLID),
    )
    openupgrade.rename_xmlids(
        cr,
        [
            ("%s.%s" % (OLD_MODULE, name), "%s.%s" % (NEW_MODULE, name))
            for (name,) in cr.fetchall()
        ],
    )
