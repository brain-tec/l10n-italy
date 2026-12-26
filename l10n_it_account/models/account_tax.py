# -*- coding: utf-8 -*-
# Copyright 2017 Agile Business Group (<http://www.agilebg.com>)
# Copyright 2018-2024 SHS-AV s.r.l. <https://www.zeroincombenze.it/>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class AccountTax(models.Model):
    _inherit = "account.tax"

    cee_type = fields.Selection(
        [("sale", "Sale"), ("purchase", "Purchase")],
        string="Include in VAT register",
        help="Use in the case of tax with 'VAT integration'. This "
        "specifies the VAT register (sales / purchases) where the "
        "tax must be computed.",
    )
    parent_tax_ids = fields.Many2many(
        "account.tax",
        "account_tax_filiation_rel",
        "child_tax",
        "parent_tax",
        string="Parent Taxes",
    )

    @api.multi
    def copy_data(self, default=None):
        """Assign a free name to the duplicated tax: core copy() always sets the name
        "X (Copy)", which violates the unique constraint from the second copy onwards.
        """
        default = dict(default or {})
        if default.get("name"):
            default["name"] = self._get_free_copy_name(
                default["name"],
                default.get("company_id", self.company_id.id),
                default.get("type_tax_use", self.type_tax_use),
            )
        return super(AccountTax, self).copy_data(default)

    @api.model
    def _get_free_copy_name(self, name, company_id, type_tax_use):
        """Return name or, if already used, "X (Copy 2)", "X (Copy 3)" and so on.
        Names are matched like the SQL constraint does: untranslated value, archived
        taxes included.
        """
        taxes = self.sudo().with_context(lang=None, active_test=False)
        mask = "%s %d)" if name.endswith(")") else "%s (%d)"
        base = name[:-1] if name.endswith(")") else name
        free_name = name
        number = 1
        while taxes.search_count(
            [
                ("name", "=", free_name),
                ("company_id", "=", company_id),
                ("type_tax_use", "=", type_tax_use),
            ]
        ):
            number += 1
            free_name = mask % (base, number)
        return free_name

    @api.multi
    def copy_translations(self, new):
        """Odoo 10.0 core writes the source name of the original tax on the new one,
        when the tax is translated in the user language: this violates the unique
        constraint. Like Odoo 11.0 does, restore the source value only for the fields
        not changed by copy().
        """
        super(AccountTax, self.with_context(lang=None)).copy_translations(new)
        if not self.env.lang:
            return
        old_wo_lang = self.with_context(lang=None)
        new_wo_lang = new.with_context(lang=None)
        for name, field in self._fields.items():
            if not (field.copy and field.store and field.translate is True):
                continue
            new_value = new_wo_lang[name]
            if new_value == self[name]:
                new_wo_lang[name] = old_wo_lang[name]
            else:
                new.with_context(lang=self.env.lang)[name] = new_value

    def is_rc(self, nature=None):
        nature = (
            nature
            or (hasattr(self, "nature_id") and self.nature_id.code)
            or (hasattr(self, "kind_id") and self.kind_id.code)
        )
        return bool(
            nature
            and (
                nature.startswith("N6")
                or (nature.startswith("N3") and nature != "N3.5")
            )
        )

    def _get_tax_amount(self):
        self.ensure_one()
        res = 0.0
        if self.amount_type == "group":
            for child in self.children_tax_ids:
                res += child.amount
        else:
            res = self.amount
        return res

    def _get_tax_name(self):
        self.ensure_one()
        name = self.name
        if self.parent_tax_ids and len(self.parent_tax_ids) == 1:
            name = self.parent_tax_ids[0].name
        return name

    def _compute_totals_tax(self, data):
        """
        Args:
            data: date range, journals and registry_type
        Returns:
            A tuple: (tax_name, base, tax, deductible, undeductible)

        """
        self.ensure_one()
        context = {
            "from_date": data["from_date"],
            "to_date": data["to_date"],
        }
        registry_type = data.get("registry_type", "customer")
        if data.get("journal_ids"):
            context["vat_registry_journal_ids"] = data["journal_ids"]

        tax = self.env["account.tax"].with_context(context).browse(self.id)
        if "payability" in tax and tax.payability == "S":
            # deferred_vat = False
            split_payment = True
        elif "payability" in tax and tax.payability == "D":
            # deferred_vat = True
            split_payment = False
        else:
            # deferred_vat = False
            split_payment = False
        # [antoniov: 2022-03-08] strange bug
        # tax_name = tax._get_tax_name()
        tax_name = self.name
        deductible = 0
        undeductible = 0
        if tax.parent_tax_ids:
            return (tax_name, 0, 0, 0, 0)
        elif not tax.children_tax_ids:
            base_balance = tax.base_balance
            deductible = tax_balance = tax.balance
            if base_balance >= 0 and tax_balance < 0:
                base_balance = 0
            if registry_type == "supplier":
                return (
                    tax_name,
                    -base_balance,
                    -tax_balance,
                    -deductible,
                    -undeductible,
                )
            if split_payment and registry_type == "customer":
                return (tax_name, base_balance, tax_balance, 0, tax_balance)
            return (tax_name, base_balance, tax_balance, deductible, undeductible)
        else:
            base_balance = tax.base_balance

            tax_balance = 0
            for child in tax.children_tax_ids:
                child_balance = child.balance
                if (registry_type == "customer" and child.cee_type == "sale") or (
                    registry_type == "supplier" and child.cee_type == "purchase"
                ):
                    # Prendo la parte di competenza di ogni registro e lo
                    # sommo sempre
                    child_balance = child_balance

                elif child.cee_type:
                    continue

                tax_balance += child_balance
                if child.account_id:
                    deductible += child_balance
                else:
                    undeductible += child_balance
            if base_balance >= 0 and tax_balance < 0:
                base_balance = 0
            if (hasattr(tax, "rc") and tax.rc) or tax.is_rc():
                undeductible = tax_balance
                deductible = 0
            if registry_type == "supplier":
                return (
                    tax_name,
                    -base_balance,
                    -tax_balance,
                    -deductible,
                    -undeductible,
                )
            if split_payment and registry_type == "customer":
                return (tax_name, base_balance, tax_balance, undeductible, deductible)
            return (tax_name, base_balance, tax_balance, deductible, undeductible)
