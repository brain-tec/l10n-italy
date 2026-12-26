# l10n-italy 10.0 — zeroincombenze fork vs OCA upstream

Source-code comparison (`.py` and `.js` only) between:

| Side | Path | Remote |
|---|---|---|
| **A** (zeroincombenze) | `/home/odoo/odoo10/l10n-italy` | `git@github.com:zeroincombenze/l10n-italy.git` |
| **B** (OCA) | `/home/odoo/tmp/10.0/l10n-italy` | `https://github.com/OCA/l10n-italy.git` |

In every diff below, `-` lines are from **A** (zeroincombenze) and `+` lines from **B** (OCA).

## Method

Before comparing, each file on both sides was normalized the same way:

1. Comments removed: Python `#` comments (via `tokenize`), JS `//` and `/* */` comments. Docstrings are kept.
2. `from openerp…` / `import openerp…` rewritten as `odoo` (equivalent in Odoo 10).
3. Imports sorted with `isort --profile black --force-single-line-imports --force-sort-within-sections --no-sections`.
4. Formatted with `black` (.py) and `prettier` (.js).
5. Blank lines and trailing whitespace removed.

Skipped folders: `.git`, `.idea`, `.claude`, `setup`, `node_modules`, `__pycache__`; symlinks ignored.
black and prettier formatted every file without errors.

Scripts: `normalize.py` and `run.sh` in the session scratchpad.

## Summary

- **91 files** differ after normalization.
- **33 modules** exist only in OCA; **1 module** (`multibase_plus`) exists only in the fork.
- Several modules split or renamed files, so moved code appears as "only on one side" rather than as a diff
  (e.g. `l10n_it_withholding_tax/models/account.py` in OCA vs `account_invoice.py` + `account_move.py` in the fork).

### Cosmetic / metadata differences

- **Manifests:** the fork sets `website` to `https://github.com/OCA/l10n-italy`; version numbers differ;
  `installable: False` in the fork for `account_invoice_report_ddt_group`, `l10n_it_ateco`, `l10n_it_riba_commission`;
  `auto_install: True` missing in the fork for `l10n_it_fiscalcode_invoice`, `l10n_it_riba_commission`,
  `l10n_it_website_sale_fiscalcode`; the fork adds a dependency on `l10n_it_ade` (`l10n_it_causali_pagamento`,
  `l10n_it_vat_registries`, and others).
- **Unused imports/variables** removed in the fork (`l10n_it_bill_of_entry/wizard/select_template.py`,
  `l10n_it_partially_deductible_vat/account.py`).

### Small logic differences

| File | Fork (A) | OCA (B) |
|---|---|---|
| `account_invoice_report_ddt_group/models/account_invoice.py` | `lines.append(ddt_dict[key])` | `lines.extend(ddt_dict[key])` |
| `l10n_it_withholding_tax_payment/models/withholding_tax.py` | `credit = wt_move.amount` | `credit = abs(wt_move.amount)` |
| `l10n_it_vat_registries_cash_basis/wizard/print_registro_iva.py` | always uses cash-basis move ids | falls back to standard moves when no cash-basis journal; sets `year_footer` |
| `l10n_it_ricevute_bancarie/wizard/wizard_riba_issue.py` | `browse` in a loop | single `search` on `active_ids` |
| `l10n_it_abicab/tests/test_abicab.py` | uses `base.res_partner_1` | creates a partner |

### Large functional differences

| Area | Fork (A) | OCA (B) |
|---|---|---|
| `l10n_it_ddt` (models, wizards, tests) | pricelist, carrier and delivery price, amounts (untaxed/tax/total), `get_delivery_value`, `preparare_ddt_data`, cancel/draft, delivery lines on sale order, line weight | simple carrier/parcels; `ddt_from_picking` wizard much larger |
| `account_vat_period_end_statement/models/account.py` | tax-nature debit/credit lines, previous-year credit, advance account/amount, annual prospect, fiscal year, show-zero | basic `_set_debit_lines` / `_set_credit_lines` |
| `l10n_it_reverse_charge` | `amount_rc`, supplier-invoice reconcile helpers, RC debit/credit move lines, `action_move_create`, `account_tax.py` | original-supplier flow, `onchange_rc_fiscal_position_id`, larger `account_rc_type.py` and tests |
| `l10n_it_ricevute_bancarie` | back-to-draft/accepted/accredited states, extra payments, `has_unsolved`; accounts `accreditation_account_debit_id/credit_id`, `liquidity_account_id`, `overdue_account_debit_id`, `overdue_expenses_account_id` | `accreditation_account_id`, `bank_account_id`, `overdue_effects_account_id`, `protest_charge_account_id`; `action_cancel_draft` |
| `l10n_it_central_journal` | date-range default, first date to print, progressive debit/credit, orientation, fiscal-year loading | simple required date range |
| `l10n_it_vat_registries/models/vat_registry.py` | extended `_tax_amounts_by_tax_id` with per-tax parser | simpler version |
| `l10n_it_withholding_tax/models/withholding_tax.py` | journal domain, payment reason (`causale_pagamento_id`), welfare fund type | `wt_type`, `full_reconcile_id` |
| `l10n_it_account/models/account_tax.py` | `is_rc()` and other helpers | — |
| `l10n_it_split_payment` | `config.py` settings, fiscal position / invoice split into files | `account.py`, `account_tax.py` |
| `l10n_it_prima_nota_cassa/report/prima_nota_cassa.py` | extended report | simpler version |
| `l10n_it_corrispettivi` | — | default journal, `corrispettivo_print`, `wizards/` |
| `l10n_it_rea/models/res_partner.py` | — | `constrain_rea_code` |
| `l10n_it_fiscal_payment_term/__init__.py` | — | `pre_init_hook` moving fatturapa XML ids |
| `l10n_it_causali_pagamento/tests/test_causali.py` | — | `test_renaming_causali` |

## Modules and files present on one side only

### Only in OCA (B)

- module `account_central_journal`
- `account_invoice_entry_date/models`
- module `account_invoice_sequential_dates`
- `account_vat_period_end_statement/tests`
- module `l10n_it_account_stamp`
- module `l10n_it_account_stamp_ddt`
- module `l10n_it_account_stamp_sale`
- module `l10n_it_account_tax_kind`
- `l10n_it_causali_pagamento/migrations`
- module `l10n_it_codici_carica`
- `l10n_it_corrispettivi/wizards`
- module `l10n_it_corrispettivi_sale`
- `l10n_it_ddt/models/sale.py`
- `l10n_it_ddt/models/stock.py`
- module `l10n_it_dichiarazione_intento`
- module `l10n_it_esigibilita_iva`
- module `l10n_it_fatturapa`
- module `l10n_it_fatturapa_export_zip`
- module `l10n_it_fatturapa_in`
- module `l10n_it_fatturapa_in_purchase`
- module `l10n_it_fatturapa_in_rc`
- module `l10n_it_fatturapa_out`
- module `l10n_it_fatturapa_out_ddt`
- module `l10n_it_fatturapa_out_di`
- module `l10n_it_fatturapa_out_rc`
- module `l10n_it_fatturapa_out_stamp`
- module `l10n_it_fatturapa_out_triple_discount`
- module `l10n_it_fatturapa_out_wt`
- module `l10n_it_fatturapa_pec`
- module `l10n_it_fiscal_document_type`
- `l10n_it_fiscalcode/model`
- module `l10n_it_intrastat`
- module `l10n_it_intrastat_statement`
- module `l10n_it_invoices_data_communication`
- module `l10n_it_invoices_data_communication_fatturapa`
- module `l10n_it_ipa`
- module `l10n_it_location_nuts`
- module `l10n_it_pos_fatturapa`
- module `l10n_it_pos_fiscalcode`
- `l10n_it_rea/tests`
- `l10n_it_reverse_charge/tests/rc_common.py`
- `l10n_it_reverse_charge/tests/test_account_rc_type.py`
- `l10n_it_ricevute_bancarie/models/account`
- `l10n_it_ricevute_bancarie/models/partner`
- `l10n_it_ricevute_bancarie/tests/riba_common.py`
- module `l10n_it_sdi_channel`
- `l10n_it_split_payment/models/account.py`
- `l10n_it_split_payment/models/account_tax.py`
- module `l10n_it_vat_registries_split_payment`
- module `l10n_it_website_portal_fatturapa`
- module `l10n_it_website_portal_fiscalcode`
- `l10n_it_website_sale_corrispettivi/models`
- module `l10n_it_website_sale_fatturapa`
- `l10n_it_withholding_tax/models/account.py`
- `l10n_it_withholding_tax/tests/test_withholding_tax.py`
- module `l10n_it_withholding_tax_causali`
- `l10n_it_withholding_tax_payment/migrations`
- module `l10n_it_withholding_tax_payment_order`

### Only in fork (A)

- `account_vat_period_end_statement/__tests`
- `l10n_it_account/migrations`
- `l10n_it_account/models/account_invoice.py`
- `l10n_it_account/tests`
- `l10n_it_corrispettivi/account.py`
- `l10n_it_corrispettivi/installer.py`
- `l10n_it_ddt/_check4deps_.py`
- `l10n_it_ddt/models/delivery_carrier.py`
- `l10n_it_ddt/models/ir_sequence.py`
- `l10n_it_ddt/models/res_company.py`
- `l10n_it_ddt/models/sale_order.py`
- `l10n_it_ddt/models/stock_picking.py`
- `l10n_it_ddt/tests/testenv.py`
- `l10n_it_ddt/wizard/create_ddt.py`
- `l10n_it_ddt/wizard/ddt_line_create_invoice.py`
- `l10n_it_fiscalcode/models`
- `l10n_it_reverse_charge/_check4deps_.py`
- `l10n_it_reverse_charge/migrations`
- `l10n_it_reverse_charge/models/account_tax.py`
- `l10n_it_reverse_charge/tests/testenv.py`
- `l10n_it_ricevute_bancarie/migrations`
- `l10n_it_ricevute_bancarie/models/account.py`
- `l10n_it_ricevute_bancarie/models/open_items.py`
- `l10n_it_ricevute_bancarie/models/partner.py`
- `l10n_it_ricevute_bancarie/tests/testenv.py`
- `l10n_it_ricevute_bancarie/wizard/wizard_line_settlement.py`
- `l10n_it_split_payment/_check4deps_.py`
- `l10n_it_split_payment/migrations`
- `l10n_it_split_payment/models/account_fiscal_position.py`
- `l10n_it_split_payment/models/account_invoice.py`
- `l10n_it_withholding_tax/_check4deps_.py`
- `l10n_it_withholding_tax/models/account_invoice.py`
- `l10n_it_withholding_tax/models/account_move.py`
- `l10n_it_withholding_tax/tests/test_invoice.py`
- module `multibase_plus`

## Files that differ

| File | Lines only in A | Lines only in B |
|---|---:|---:|
| `account_invoice_entry_date/__init__.py` | 0 | 1 |
| `account_invoice_entry_date/__manifest__.py` | 9 | 9 |
| `account_invoice_report_ddt_group/__manifest__.py` | 3 | 3 |
| `account_invoice_report_ddt_group/models/account_invoice.py` | 1 | 1 |
| `account_vat_period_end_statement/__manifest__.py` | 12 | 8 |
| `account_vat_period_end_statement/models/account.py` | 305 | 72 |
| `l10n_it_CEE_balance_generic/__manifest__.py` | 1 | 1 |
| `l10n_it_abicab/__manifest__.py` | 1 | 1 |
| `l10n_it_abicab/tests/test_abicab.py` | 1 | 1 |
| `l10n_it_account/__init__.py` | 0 | 1 |
| `l10n_it_account/__manifest__.py` | 12 | 5 |
| `l10n_it_account/models/__init__.py` | 1 | 0 |
| `l10n_it_account/models/account_tax.py` | 54 | 16 |
| `l10n_it_ateco/__manifest__.py` | 2 | 2 |
| `l10n_it_base_crm/__manifest__.py` | 1 | 1 |
| `l10n_it_base_location_geonames_import/__manifest__.py` | 1 | 1 |
| `l10n_it_bill_of_entry/__manifest__.py` | 1 | 1 |
| `l10n_it_bill_of_entry/wizard/select_template.py` | 0 | 3 |
| `l10n_it_causali_pagamento/__manifest__.py` | 2 | 1 |
| `l10n_it_causali_pagamento/tests/test_causali.py` | 0 | 13 |
| `l10n_it_central_journal/__manifest__.py` | 12 | 5 |
| `l10n_it_central_journal/models/account.py` | 16 | 2 |
| `l10n_it_central_journal/models/central_journal.py` | 51 | 11 |
| `l10n_it_central_journal/wizard/print_giornale.py` | 130 | 61 |
| `l10n_it_corrispettivi/__init__.py` | 0 | 1 |
| `l10n_it_corrispettivi/__manifest__.py` | 2 | 2 |
| `l10n_it_corrispettivi/models/account.py` | 10 | 30 |
| `l10n_it_ddt/__init__.py` | 1 | 0 |
| `l10n_it_ddt/__manifest__.py` | 24 | 7 |
| `l10n_it_ddt/models/__init__.py` | 5 | 2 |
| `l10n_it_ddt/models/account.py` | 135 | 6 |
| `l10n_it_ddt/models/partner.py` | 6 | 2 |
| `l10n_it_ddt/models/product.py` | 32 | 0 |
| `l10n_it_ddt/models/stock_picking_package_preparation.py` | 847 | 96 |
| `l10n_it_ddt/tests/test_ddt.py` | 712 | 473 |
| `l10n_it_ddt/wizard/__init__.py` | 2 | 0 |
| `l10n_it_ddt/wizard/add_picking_to_ddt.py` | 34 | 27 |
| `l10n_it_ddt/wizard/ddt_create_invoice.py` | 16 | 0 |
| `l10n_it_ddt/wizard/ddt_from_picking.py` | 7 | 129 |
| `l10n_it_fiscal_payment_term/__init__.py` | 0 | 15 |
| `l10n_it_fiscal_payment_term/__manifest__.py` | 8 | 8 |
| `l10n_it_fiscalcode/__init__.py` | 1 | 1 |
| `l10n_it_fiscalcode/__manifest__.py` | 12 | 8 |
| `l10n_it_fiscalcode_invoice/__manifest__.py` | 0 | 1 |
| `l10n_it_partially_deductible_vat/__manifest__.py` | 1 | 1 |
| `l10n_it_partially_deductible_vat/account.py` | 1 | 3 |
| `l10n_it_pec/__manifest__.py` | 2 | 1 |
| `l10n_it_prima_nota_cassa/__manifest__.py` | 1 | 1 |
| `l10n_it_prima_nota_cassa/report/prima_nota_cassa.py` | 49 | 26 |
| `l10n_it_rea/__manifest__.py` | 2 | 2 |
| `l10n_it_rea/models/res_partner.py` | 7 | 29 |
| `l10n_it_reverse_charge/__init__.py` | 1 | 0 |
| `l10n_it_reverse_charge/__manifest__.py` | 16 | 6 |
| `l10n_it_reverse_charge/models/__init__.py` | 1 | 0 |
| `l10n_it_reverse_charge/models/account_fiscal_position.py` | 30 | 1 |
| `l10n_it_reverse_charge/models/account_invoice.py` | 296 | 129 |
| `l10n_it_reverse_charge/models/account_rc_type.py` | 25 | 71 |
| `l10n_it_reverse_charge/tests/__init__.py` | 0 | 1 |
| `l10n_it_reverse_charge/tests/test_rc.py` | 134 | 287 |
| `l10n_it_riba_commission/__manifest__.py` | 2 | 3 |
| `l10n_it_ricevute_bancarie/__manifest__.py` | 18 | 10 |
| `l10n_it_ricevute_bancarie/models/__init__.py` | 1 | 0 |
| `l10n_it_ricevute_bancarie/models/riba.py` | 275 | 150 |
| `l10n_it_ricevute_bancarie/models/riba_config.py` | 56 | 8 |
| `l10n_it_ricevute_bancarie/tests/__init__.py` | 1 | 1 |
| `l10n_it_ricevute_bancarie/tests/test_riba.py` | 663 | 300 |
| `l10n_it_ricevute_bancarie/wizard/__init__.py` | 1 | 0 |
| `l10n_it_ricevute_bancarie/wizard/wizard_accreditation.py` | 15 | 12 |
| `l10n_it_ricevute_bancarie/wizard/wizard_riba_file_export.py` | 17 | 18 |
| `l10n_it_ricevute_bancarie/wizard/wizard_riba_issue.py` | 3 | 1 |
| `l10n_it_ricevute_bancarie/wizard/wizard_unsolved.py` | 50 | 97 |
| `l10n_it_split_payment/__init__.py` | 1 | 0 |
| `l10n_it_split_payment/__manifest__.py` | 15 | 5 |
| `l10n_it_split_payment/models/__init__.py` | 2 | 2 |
| `l10n_it_split_payment/models/config.py` | 10 | 0 |
| `l10n_it_split_payment/tests/test_splitpayment.py` | 67 | 63 |
| `l10n_it_vat_registries/__manifest__.py` | 3 | 2 |
| `l10n_it_vat_registries/models/vat_registry.py` | 85 | 36 |
| `l10n_it_vat_registries/wizard/print_registro_iva.py` | 5 | 2 |
| `l10n_it_vat_registries_cash_basis/__manifest__.py` | 3 | 4 |
| `l10n_it_vat_registries_cash_basis/wizard/print_registro_iva.py` | 1 | 5 |
| `l10n_it_website_sale_corrispettivi/__init__.py` | 0 | 1 |
| `l10n_it_website_sale_corrispettivi/__manifest__.py` | 5 | 4 |
| `l10n_it_website_sale_fiscalcode/__manifest__.py` | 2 | 3 |
| `l10n_it_withholding_tax/__init__.py` | 1 | 0 |
| `l10n_it_withholding_tax/__manifest__.py` | 17 | 4 |
| `l10n_it_withholding_tax/models/__init__.py` | 2 | 1 |
| `l10n_it_withholding_tax/models/withholding_tax.py` | 40 | 59 |
| `l10n_it_withholding_tax/tests/__init__.py` | 0 | 1 |
| `l10n_it_withholding_tax_payment/__manifest__.py` | 2 | 2 |
| `l10n_it_withholding_tax_payment/models/withholding_tax.py` | 1 | 1 |

## Full normalized diffs

### `account_invoice_entry_date/__init__.py`

```diff
--- A/account_invoice_entry_date/__init__.py
+++ B/account_invoice_entry_date/__init__.py
@@ -0,0 +1 @@
+from . import models
```

### `account_invoice_entry_date/__manifest__.py`

```diff
--- A/account_invoice_entry_date/__manifest__.py
+++ B/account_invoice_entry_date/__manifest__.py
@@ -1,14 +1,14 @@
 {
     "name": "Account Invoice entry Date",
-    "version": "10.0.0.2.0",
+    "version": "8.0.0.1.0",
     "category": "Generic Modules/Accounting",
-    "summary": "Set Account Invoice Entry Dates easy visible",
-    "author": "SHS-AV s.r.l.",
-    "website": "https://github.com/OCA/l10n-italy",
-    "license": "LGPL-3",
+    "description": """This module allows to specify the date to be used by the
+move created while confirming (supplier) invoice""",
+    "author": "Odoo Italian Community,Odoo Community Association (OCA)",
+    "website": "http://www.odoo-italia.org",
+    "license": "AGPL-3",
     "depends": ["account"],
-    "data": [
-        "views/account_invoice_view.xml",
-    ],
-    "installable": True,
+    "data": ["views/account_view.xml"],
+    "active": False,
+    "installable": False,
 }
```

### `account_invoice_report_ddt_group/__manifest__.py`

```diff
--- A/account_invoice_report_ddt_group/__manifest__.py
+++ B/account_invoice_report_ddt_group/__manifest__.py
@@ -1,10 +1,10 @@
 {
     "name": "Account invoice report grouped by DDT",
-    "version": "10.0.0.3.1",
+    "version": "10.0.0.3.2",
     "category": "Localization/Italy",
     "author": "Agile Business Group, Apulia Software, Openforce,"
     "Odoo Community Association (OCA)",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "http://www.agilebg.com",
     "license": "LGPL-3",
     "depends": [
         "account",
@@ -14,5 +14,5 @@
         "views/invoice_ddt.xml",
         "views/partner.xml",
     ],
-    "installable": False,
+    "installable": True,
 }
```

### `account_invoice_report_ddt_group/models/account_invoice.py`

```diff
--- A/account_invoice_report_ddt_group/models/account_invoice.py
+++ B/account_invoice_report_ddt_group/models/account_invoice.py
@@ -47,7 +47,7 @@
                         self._prepare_ddt_shipping_address(ddt.partner_shipping_id)
                     )
             else:
-                group[string_key]["lines"].append(ddt_dict[key])
+                group[string_key]["lines"].extend(ddt_dict[key])
         if group:
             group_ordered = collections.OrderedDict()
             keys_ordered = sorted(group.keys())
```

### `account_vat_period_end_statement/__manifest__.py`

```diff
--- A/account_vat_period_end_statement/__manifest__.py
+++ B/account_vat_period_end_statement/__manifest__.py
@@ -1,21 +1,18 @@
 {
-    "name": "ITA - Liquidazione IVA",
-    "summary": "Versamento Iva periodica (mensile o trimestrale) ",
-    "version": "10.0.1.5.4",
-    "category": "Localization/Italy",
+    "name": "Period End VAT Statement",
+    "version": "10.0.1.5.1",
+    "category": "Generic Modules/Accounting",
     "license": "AGPL-3",
     "depends": [
-        "account_accountant",
-        "account_fiscal_year",
-        "account_tax_balance",
-        "date_range",
         "l10n_it_account",
-        "l10n_it_ade",
-        "l10n_it_fiscalcode",
         "report",
+        "l10n_it_fiscalcode",
+        "date_range",
+        "account_accountant",
+        "account_tax_balance",
     ],
     "author": "Agile Business Group, Odoo Community Association (OCA)" ", LinkIt Spa",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "http://www.agilebg.com",
     "data": [
         "wizard/add_period.xml",
         "wizard/remove_period.xml",
@@ -27,5 +24,4 @@
         "views/account_view.xml",
     ],
     "installable": True,
-    "development_status": "Beta",
 }
```

### `account_vat_period_end_statement/models/account.py`

```diff
--- A/account_vat_period_end_statement/models/account.py
+++ B/account_vat_period_end_statement/models/account.py
@@ -1,4 +1,3 @@
-from datetime import datetime
 import math
 from odoo import api
 from odoo import fields
@@ -8,9 +7,6 @@
 from odoo.tools import float_is_zero
 from odoo.tools.translate import _
 class AccountVatPeriodEndStatement(models.Model):
-    _name = "account.vat.period.end.statement"
-    _description = "VAT period end statement"
-    _rec_name = "date"
     @api.multi
     def _compute_authority_vat_amount(self):
         for statement in self:
@@ -31,7 +27,6 @@
                 + statement.previous_debit_vat_amount
                 - statement.tax_credit_amount
                 + statement.interests_debit_vat_amount
-                - statement.advance_amount
             )
             statement.authority_vat_amount = authority_amount
     @api.multi
@@ -94,42 +89,29 @@
         if not company.of_account_end_vat_statement_interest:
             return 0
         return company.of_account_end_vat_statement_interest_percent
-    debit_vat_nature_line_ids = fields.One2many(
-        "statement.debit.account.line.nature",
-        "statement_id",
-        "Debit Nature VAT",
-        readonly=True,
-    )
-    credit_vat_nature_line_ids = fields.One2many(
-        "statement.credit.account.line.nature",
-        "statement_id",
-        "Credit Nature VAT",
-        readonly=True,
-    )
-    debit_vat_move_line_ids = fields.One2many(
-        "statement.debit.account.line.move",
-        "statement_id",
-        "Debit tax VAT",
-        readonly=True,
-    )
-    credit_vat_move_line_ids = fields.One2many(
-        "statement.credit.account.line.move",
-        "statement_id",
-        "Credit tax VAT",
-        readonly=True,
-    )
+    _name = "account.vat.period.end.statement"
+    _rec_name = "date"
     debit_vat_account_line_ids = fields.One2many(
         "statement.debit.account.line",
         "statement_id",
-        "Debit line VAT",
+        "Debit VAT",
         help="The accounts containing the debit VAT amount to write-off",
-        readonly=True,
+        states={
+            "confirmed": [("readonly", True)],
+            "paid": [("readonly", True)],
+            "draft": [("readonly", False)],
+        },
     )
     credit_vat_account_line_ids = fields.One2many(
         "statement.credit.account.line",
         "statement_id",
-        "Credit line VAT",
+        "Credit VAT",
         help="The accounts containing the credit VAT amount to write-off",
+        states={
+            "confirmed": [("readonly", True)],
+            "paid": [("readonly", True)],
+            "draft": [("readonly", False)],
+        },
     )
     previous_credit_vat_account_id = fields.Many2one(
         "account.account",
@@ -150,7 +132,6 @@
         },
         digits=dp.get_precision("Account"),
     )
-    previous_year_credit = fields.Boolean("Previous year credits")
     previous_debit_vat_account_id = fields.Many2one(
         "account.account",
         "Previous Debits VAT",
@@ -207,24 +188,6 @@
         },
         digits=dp.get_precision("Account"),
     )
-    advance_account_id = fields.Many2one(
-        "account.account",
-        "Down payment",
-        states={
-            "confirmed": [("readonly", True)],
-            "paid": [("readonly", True)],
-            "draft": [("readonly", False)],
-        },
-    )
-    advance_amount = fields.Float(
-        "Down payment Amount",
-        states={
-            "confirmed": [("readonly", True)],
-            "paid": [("readonly", True)],
-            "draft": [("readonly", False)],
-        },
-        digits=dp.get_precision("Account"),
-    )
     generic_vat_account_line_ids = fields.One2many(
         "statement.generic.account.line",
         "statement_id",
@@ -329,7 +292,6 @@
         "Interest - Percent", default=_get_default_interest_percent
     )
     fiscal_page_base = fields.Integer("Last printed page", required=True, default=0)
-    fiscal_year = fields.Char("Fiscal year for report")
     company_id = fields.Many2one(
         "res.company",
         "Company",
@@ -337,11 +299,9 @@
             "account.invoice"
         ),
     )
-    annual = fields.Boolean("Annual prospect")
     year_footer = fields.Char(
         string="Year for Footer", help="Value printed near number of page in the footer"
     )
-    show_zero = fields.Boolean("Show zero amount lines")
     @api.multi
     def unlink(self):
         for statement in self:
@@ -350,12 +310,6 @@
         res = super(AccountVatPeriodEndStatement, self).unlink()
         return res
     @api.multi
-    def set_fiscal_year(self):
-        for statement in self:
-            if statement.date_range_ids:
-                date = min([x.date_start for x in statement.date_range_ids])
-                statement.update({"fiscal_year": date.year})
-    @api.multi
     def _write(self, vals):
         pre_not_reconciled = self.filtered(lambda statement: not statement.reconciled)
         pre_reconciled = self - pre_not_reconciled
@@ -400,8 +354,7 @@
             for debit_line in statement.debit_vat_account_line_ids:
                 if debit_line.amount != 0.0:
                     debit_vat_data = {
-                        "name": "%s: %-16.16s"
-                        % (_("Debit VAT"), debit_line.tax_id.description),
+                        "name": _("Debit VAT"),
                         "account_id": debit_line.account_id.id,
                         "move_id": move_id,
                         "journal_id": statement.journal_id.id,
@@ -418,8 +371,7 @@
             for credit_line in statement.credit_vat_account_line_ids:
                 if credit_line.amount != 0.0:
                     credit_vat_data = {
-                        "name": "%s: %-16.16s"
-                        % (_("Credit VAT"), credit_line.tax_id.description),
+                        "name": _("Credit VAT"),
                         "account_id": credit_line.account_id.id,
                         "move_id": move_id,
                         "journal_id": statement.journal_id.id,
@@ -473,22 +425,6 @@
                         statement.tax_credit_amount
                     )
                 lines_to_create.append((0, 0, tax_credit_vat_data))
-            if statement.advance_amount:
-                advance_vat_data = {
-                    "name": _("Tax Credits"),
-                    "account_id": statement.advance_account_id.id,
-                    "move_id": move_id,
-                    "journal_id": statement.journal_id.id,
-                    "debit": 0.0,
-                    "credit": 0.0,
-                    "date": statement.date,
-                    "company_id": statement.company_id.id,
-                }
-                if statement.advance_amount < 0:
-                    advance_vat_data["debit"] = math.fabs(statement.advance_amount)
-                else:
-                    advance_vat_data["credit"] = math.fabs(statement.advance_amount)
-                lines_to_create.append((0, 0, advance_vat_data))
             if statement.previous_debit_vat_amount:
                 previous_debit_vat_data = {
                     "name": _("Previous Debits VAT"),
@@ -579,18 +515,14 @@
     @api.multi
     def compute_amounts(self):
         decimal_precision_obj = self.env["decimal.precision"]
-        debit_nature_model = self.env["statement.debit.account.line.nature"]
-        credit_nature_model = self.env["statement.credit.account.line.nature"]
-        debit_move_model = self.env["statement.debit.account.line.move"]
-        credit_move_model = self.env["statement.credit.account.line.move"]
-        debit_tax_model = self.env["statement.debit.account.line"]
-        credit_tax_model = self.env["statement.credit.account.line"]
+        debit_line_model = self.env["statement.debit.account.line"]
+        credit_line_model = self.env["statement.credit.account.line"]
         for statement in self:
             statement.previous_debit_vat_amount = 0.0
             prev_statements = self.search(
                 [("date", "<", statement.date)], order="date desc"
             )
-            if prev_statements and not statement.annual:
+            if prev_statements:
                 prev_statement = prev_statements[0]
                 if (
                     prev_statement.residual > 0
@@ -607,56 +539,17 @@
                             )
                         }
                     )
-                    company = statement.company_id or self.env.user.company_id
-                    statement_fiscal_year_dates = company.compute_fiscalyear_dates(
-                        datetime.strptime(statement.date, "%Y-%m-%d").date()
-                    )
-                    prev_statement_fiscal_year_dates = company.compute_fiscalyear_dates(
-                        datetime.strptime(statement.date, "%Y-%m-%d").date()
-                    )
-                    if (
-                        prev_statement_fiscal_year_dates["date_to"]
-                        < statement_fiscal_year_dates["date_from"]
-                    ):
-                        statement.write({"previous_year_credit": True})
-            (
-                credit_tax_ids,
-                debit_tax_ids,
-                debit_line_ids,
-                credit_line_ids,
-                debit_kind_ids,
-                credit_kind_ids,
-            ) = self._get_credit_debit_lines(statement)
-            for debit_line in statement.debit_vat_nature_line_ids:
-                debit_line.unlink()
-            for credit_line in statement.credit_vat_nature_line_ids:
-                credit_line.unlink()
+            credit_line_ids, debit_line_ids = self._get_credit_debit_lines(statement)
             for debit_line in statement.debit_vat_account_line_ids:
                 debit_line.unlink()
             for credit_line in statement.credit_vat_account_line_ids:
                 credit_line.unlink()
-            for debit_line in statement.debit_vat_move_line_ids:
-                debit_line.unlink()
-            for credit_line in statement.credit_vat_move_line_ids:
-                credit_line.unlink()
-            for debit_vals in debit_kind_ids:
-                debit_vals["statement_id"] = statement.id
-                debit_nature_model.create(debit_vals)
-            for credit_vals in credit_kind_ids:
-                credit_vals["statement_id"] = statement.id
-                credit_nature_model.create(credit_vals)
             for debit_vals in debit_line_ids:
-                debit_vals["statement_id"] = statement.id
-                debit_move_model.create(debit_vals)
+                debit_vals.update({"statement_id": statement.id})
+                debit_line_model.create(debit_vals)
             for credit_vals in credit_line_ids:
-                credit_vals["statement_id"] = statement.id
-                credit_move_model.create(credit_vals)
-            for debit_vals in debit_tax_ids:
-                debit_vals["statement_id"] = statement.id
-                debit_tax_model.create(debit_vals)
-            for credit_vals in credit_tax_ids:
-                credit_vals["statement_id"] = statement.id
-                credit_tax_model.create(credit_vals)
+                credit_vals.update({"statement_id": statement.id})
+                credit_line_model.create(credit_vals)
             interest_amount = 0.0
             acc_id = self.get_account_interest().id
             statement.interests_debit_vat_account_id = None
@@ -671,131 +564,66 @@
                 statement.interests_debit_vat_account_id = acc_id
                 statement.interests_debit_vat_amount = interest_amount
         return True
-    def evaluate_tax_values(self, tax, statement):
-        reg_type = {"sale": "customer", "purchase": "supplier"}.get(
-            tax.type_tax_use, ""
+    def _set_debit_lines(self, debit_tax, debit_line_ids, statement):
+        total = 0.0
+        for period in statement.date_range_ids:
+            total += debit_tax._compute_totals_tax(
+                {
+                    "from_date": period.date_start,
+                    "to_date": period.date_end,
+                    "registry_type": "customer",
+                }
+            )[3]
+        debit_line_ids.append(
+            {
+                "account_id": debit_tax.vat_statement_account_id.id,
+                "tax_id": debit_tax.id,
+                "amount": total,
+            }
         )
-        total_base = total_vat = total = 0.0
+    def _set_credit_lines(self, credit_tax, credit_line_ids, statement):
+        total = 0.0
         for period in statement.date_range_ids:
-            total_base, total_vat, total = map(
-                sum,
-                zip(
-                    (total_base, total_vat, total),
-                    tax._compute_totals_tax(
-                        {
-                            "from_date": period.date_start,
-                            "to_date": period.date_end,
-                            "registry_type": reg_type,
-                        }
-                    )[1:4],
-                ),
-            )
-        account_id = False
-        if not tax.children_tax_ids:
-            account_id = tax.account_id.id if tax.account_id else False
-        else:
-            for tax_child in tax.children_tax_ids:
-                if tax_child.account_id:
-                    account_id = tax_child.account_id.id
-                    break
-        return {
-            "kind_id": tax.kind_id.id if tax.kind_id else False,
-            "account_id": account_id,
-            "tax_id": tax.id,
-            "base_amount": total_base,
-            "vat_amount": total_vat,
-            "amount": total,
-        }, bool(total or total_base or total_vat)
-    def sum_to_account(self, vals, total):
-        def sum_item(id, level, vals, total):
-            hash = "%s-%s" % (level, id)
-            if hash not in total:
-                total[hash] = {
-                    "level": level,
+            total += credit_tax._compute_totals_tax(
+                {
+                    "from_date": period.date_start,
+                    "to_date": period.date_end,
+                    "registry_type": "supplier",
                 }
-                if level == "N":
-                    for nm in ("kind_id", "nature_code"):
-                        total[hash][nm] = vals.get(nm, False)
-                else:
-                    total[hash]["account_id"] = vals.get("account_id", False)
-                    total[hash]["tax_id"] = vals["tax_id"]
-                for nm in ("amount", "base_amount", "vat_amount"):
-                    total[hash][nm] = 0.0
-            for nm in ("amount", "base_amount", "vat_amount"):
-                total[hash][nm] += vals[nm]
-            if level == "A" and vals["tax_id"] != total[hash]["tax_id"]:
-                total[hash]["tax_id"] = False
-            return total
-        return sum_item(
-            vals["nature_code"],
-            "N",
-            vals,
-            sum_item(vals.get("account_id") or "~", "A", vals, total),
+            )[3]
+        credit_line_ids.append(
+            {
+                "account_id": credit_tax.vat_statement_account_id.id,
+                "tax_id": credit_tax.id,
+                "amount": total,
+            }
         )
-    def _set_dbtcrd_lines(self, tax, statement, line_ids, total):
-        vals, valid = self.evaluate_tax_values(tax, statement)
-        if self.show_zero or valid:
-            line_ids.append(vals)
-            vals["nature_code"] = tax.kind_id.code if tax.kind_id else " "
-            total = self.sum_to_account(vals, total)
-        return line_ids, total
-    def split_line_total(self, total):
-        kind_ids = []
-        line_ids = []
-        for hash in sorted(total.keys()):
-            vals = total[hash]
-            level = vals["level"]
-            del vals["level"]
-            if level == "N":
-                kind_ids.append(vals)
-            else:
-                line_ids.append(vals)
-        return kind_ids, line_ids
     def _get_credit_debit_lines(self, statement):
-        credit_tax_ids = []
-        debit_tax_ids = []
-        credit_total = {}
-        debit_total = {}
+        credit_line_ids = []
+        debit_line_ids = []
         tax_model = self.env["account.tax"]
         taxes = tax_model.search(
             [
+                ("vat_statement_account_id", "!=", False),
                 ("type_tax_use", "in", ["sale", "purchase"]),
-                ("company_id", "=", self.company_id.id),
             ]
         )
         for tax in taxes:
             if any(
-                tax_child
-                for tax_child in tax.children_tax_ids
-                if tax_child.cee_type in ("sale", "purchase")
+                tax_ch
+                for tax_ch in tax.children_tax_ids
+                if tax_ch.cee_type in ("sale", "purchase")
             ):
-                for tax_child in tax.children_tax_ids:
-                    if tax_child.cee_type == "sale":
-                        debit_tax_ids, debit_total = self._set_dbtcrd_lines(
-                            tax_child, statement, debit_tax_ids, debit_total
-                        )
-                    elif tax_child.cee_type == "purchase":
-                        credit_tax_ids, credit_total = self._set_dbtcrd_lines(
-                            tax_child, statement, credit_tax_ids, credit_total
-                        )
+                for tax_ch in tax.children_tax_ids:
+                    if tax_ch.cee_type == "sale":
+                        self._set_debit_lines(tax_ch, debit_line_ids, statement)
+                    elif tax_ch.cee_type == "purchase":
+                        self._set_credit_lines(tax_ch, credit_line_ids, statement)
             elif tax.type_tax_use == "sale":
-                debit_tax_ids, debit_total = self._set_dbtcrd_lines(
-                    tax, statement, debit_tax_ids, debit_total
-                )
+                self._set_debit_lines(tax, debit_line_ids, statement)
             elif tax.type_tax_use == "purchase":
-                credit_tax_ids, credit_total = self._set_dbtcrd_lines(
-                    tax, statement, credit_tax_ids, credit_total
-                )
-        debit_kind_ids, debit_line_ids = self.split_line_total(debit_total)
-        credit_kind_ids, credit_line_ids = self.split_line_total(credit_total)
-        return (
-            credit_tax_ids,
-            debit_tax_ids,
-            debit_line_ids,
-            credit_line_ids,
-            debit_kind_ids,
-            credit_kind_ids,
-        )
+                self._set_credit_lines(tax, credit_line_ids, statement)
+        return credit_line_ids, debit_line_ids
     @api.onchange("authority_partner_id")
     def on_change_partner_id(self):
         self.authority_vat_account_id = (
@@ -814,84 +642,23 @@
             if not company.of_account_end_vat_statement_interest_account_id:
                 raise UserError(_("The account for vat interest must be configurated"))
         return company.of_account_end_vat_statement_interest_account_id
-class StatementDebitAccountLineNature(models.Model):
-    _name = "statement.debit.account.line.nature"
-    _description = "VAT Statement debit nature line"
-    statement_id = fields.Many2one("account.vat.period.end.statement", "VAT statement")
-    nature_code = fields.Char("Tax nature code")
-    kind_id = fields.Many2one("italy.ade.tax.nature", "Tax nature", oldname="nature_id")
-    amount = fields.Float("Amount", required=True, digits=dp.get_precision("Account"))
-    base_amount = fields.Float("Base Amount", digits=dp.get_precision("Account"))
-    vat_amount = fields.Float("Vat Amount", digits=dp.get_precision("Account"))
-class StatementCreditAccountLineNature(models.Model):
-    _name = "statement.credit.account.line.nature"
-    _description = "VAT Statement credit nature line"
-    statement_id = fields.Many2one("account.vat.period.end.statement", "VAT statement")
-    nature_code = fields.Char("Tax nature code")
-    kind_id = fields.Many2one("italy.ade.tax.nature", "Tax nature", oldname="nature_id")
-    amount = fields.Float("Amount", required=True, digits=dp.get_precision("Account"))
-    base_amount = fields.Float("Base Amount", digits=dp.get_precision("Account"))
-    vat_amount = fields.Float("Vat Amount", digits=dp.get_precision("Account"))
-class StatementDebitAccountLineMove(models.Model):
-    _name = "statement.debit.account.line.move"
-    _description = "VAT Statement debit account line"
-    account_id = fields.Many2one("account.account", "Account")
-    tax_id = fields.Many2one(
-        "account.tax",
-        "Tax",
-    )
-    statement_id = fields.Many2one("account.vat.period.end.statement", "VAT statement")
-    amount = fields.Float("Amount", required=True, digits=dp.get_precision("Account"))
-    base_amount = fields.Float("Base Amount", digits=dp.get_precision("Account"))
-    vat_amount = fields.Float("Vat Amount", digits=dp.get_precision("Account"))
-class StatementCreditAccountLineMove(models.Model):
-    _name = "statement.credit.account.line.move"
-    _description = "VAT Statement credit account line"
-    account_id = fields.Many2one("account.account", "Account")
-    tax_id = fields.Many2one(
-        "account.tax",
-        "Tax",
-    )
-    statement_id = fields.Many2one("account.vat.period.end.statement", "VAT statement")
-    amount = fields.Float("Amount", required=True, digits=dp.get_precision("Account"))
-    base_amount = fields.Float("Base Amount", digits=dp.get_precision("Account"))
-    vat_amount = fields.Float("Vat Amount", digits=dp.get_precision("Account"))
 class StatementDebitAccountLine(models.Model):
     _name = "statement.debit.account.line"
-    _description = "VAT Statement debit tax line"
-    account_id = fields.Many2one("account.account", "Account")
-    tax_id = fields.Many2one(
-        "account.tax",
-        "Tax",
-    )
+    account_id = fields.Many2one("account.account", "Account", required=True)
+    tax_id = fields.Many2one("account.tax", "Tax", required=True)
     statement_id = fields.Many2one("account.vat.period.end.statement", "VAT statement")
     amount = fields.Float("Amount", required=True, digits=dp.get_precision("Account"))
-    base_amount = fields.Float("Base Amount", digits=dp.get_precision("Account"))
-    vat_amount = fields.Float("Vat Amount", digits=dp.get_precision("Account"))
-    kind_id = fields.Many2one("italy.ade.tax.nature", "Tax nature", oldname="nature_id")
 class StatementCreditAccountLine(models.Model):
     _name = "statement.credit.account.line"
-    _description = "VAT Statement credit account line"
-    account_id = fields.Many2one("account.account", "Account")
-    tax_id = fields.Many2one(
-        "account.tax",
-        "Tax",
-    )
+    account_id = fields.Many2one("account.account", "Account", required=True)
+    tax_id = fields.Many2one("account.tax", "Tax", required=True)
     statement_id = fields.Many2one("account.vat.period.end.statement", "VAT statement")
     amount = fields.Float("Amount", required=True, digits=dp.get_precision("Account"))
-    base_amount = fields.Float("Base Amount", digits=dp.get_precision("Account"))
-    vat_amount = fields.Float("Vat Amount", digits=dp.get_precision("Account"))
-    kind_id = fields.Many2one("italy.ade.tax.nature", "Tax nature", oldname="nature_id")
 class StatementGenericAccountLine(models.Model):
     _name = "statement.generic.account.line"
-    _description = "VAT Statement generic account line"
-    _sort = "kind_id, account_id, tax_id"
     account_id = fields.Many2one("account.account", "Account", required=True)
     statement_id = fields.Many2one("account.vat.period.end.statement", "VAT statement")
     amount = fields.Float("Amount", required=True, digits=dp.get_precision("Account"))
-    base_amount = fields.Float("Base Amount", digits=dp.get_precision("Account"))
-    vat_amount = fields.Float("Vat Amount", digits=dp.get_precision("Account"))
-    kind_id = fields.Many2one("italy.ade.tax.nature", "Tax nature", oldname="nature_id")
     name = fields.Char("Description")
 class AccountTax(models.Model):
     _inherit = "account.tax"
```

### `l10n_it_CEE_balance_generic/__manifest__.py`

```diff
--- A/l10n_it_CEE_balance_generic/__manifest__.py
+++ B/l10n_it_CEE_balance_generic/__manifest__.py
@@ -12,7 +12,7 @@
     """,
     "license": "AGPL-3",
     "category": "Localisation/Italy",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "http://www.openerp-italia.org/",
     "data": [
         "data/account.account.type.csv",
         "data/account.account.csv",
```

### `l10n_it_abicab/__manifest__.py`

```diff
--- A/l10n_it_abicab/__manifest__.py
+++ B/l10n_it_abicab/__manifest__.py
@@ -5,7 +5,7 @@
     "author": "Odoo Italia Network, Odoo Community Association (OCA)",
     "license": "AGPL-3",
     "depends": ["account"],
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "http://www.odoo-community.org",
     "data": ["views/abicab_view.xml"],
     "installable": True,
 }
```

### `l10n_it_abicab/tests/test_abicab.py`

```diff
--- A/l10n_it_abicab/tests/test_abicab.py
+++ B/l10n_it_abicab/tests/test_abicab.py
@@ -2,7 +2,7 @@
 class BankCase(TransactionCase):
     def setUp(self):
         super(BankCase, self).setUp()
-        self.partner1 = self.env.ref("base.res_partner_1")
+        self.partner1 = self.env["res.partner"].create({"name": "Partner1"})
     def test_create_bank(self):
         bank_model = self.env["res.bank"]
         pbank_model = self.env["res.partner.bank"]
```

### `l10n_it_account/__init__.py`

```diff
--- A/l10n_it_account/__init__.py
+++ B/l10n_it_account/__init__.py
@@ -1 +1,2 @@
 from . import models
+from . import tools
```

### `l10n_it_account/__manifest__.py`

```diff
--- A/l10n_it_account/__manifest__.py
+++ B/l10n_it_account/__manifest__.py
@@ -1,24 +1,17 @@
 {
     "name": "Italian Localization - Account",
-    "version": "10.0.1.2.14",
+    "version": "10.0.1.2.5",
     "category": "Hidden",
-    "summary": "Base account for Italian Localizzation",
-    "author": (
-        "Odoo Community Association (OCA),Abstract,Agile Business Group sagl"
-        ",LinkIt Spa,SHS-AV s.r.l."
-    ),
-    "website": "https://www.zeroincombenze.it/fatturazione-elettronica",
-    "development_status": "Beta",
+    "author": "Agile Business Group, Abstract, " "Odoo Community Association (OCA)",
+    "website": "http://www.odoo-italia.net",
     "license": "AGPL-3",
     "depends": [
-        "account",
         "account_fiscal_year",
-        "account_tax_balance",
     ],
     "data": [
-        "views/account_invoice_view.xml",
+        "views/account_setting.xml",
+        "views/account_view.xml",
         "reports/account_reports_view.xml",
     ],
-    "maintainer": "Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>",
     "installable": True,
 }
```

### `l10n_it_account/models/__init__.py`

```diff
--- A/l10n_it_account/models/__init__.py
+++ B/l10n_it_account/models/__init__.py
@@ -1,2 +1 @@
-from . import account_invoice
 from . import account_tax
```

### `l10n_it_account/models/account_tax.py`

```diff
--- A/l10n_it_account/models/account_tax.py
+++ B/l10n_it_account/models/account_tax.py
@@ -16,19 +16,6 @@
         "parent_tax",
         string="Parent Taxes",
     )
-    def is_rc(self, nature=None):
-        nature = (
-            nature
-            or (hasattr(self, "nature_id") and self.nature_id.code)
-            or (hasattr(self, "kind_id") and self.kind_id.code)
-        )
-        return bool(
-            nature
-            and (
-                nature.startswith("N6")
-                or (nature.startswith("N3") and nature != "N3.5")
-            )
-        )
     def _get_tax_amount(self):
         self.ensure_one()
         res = 0.0
@@ -60,40 +47,25 @@
         if data.get("journal_ids"):
             context["vat_registry_journal_ids"] = data["journal_ids"]
         tax = self.env["account.tax"].with_context(context).browse(self.id)
-        if "payability" in tax and tax.payability == "S":
-            split_payment = True
-        elif "payability" in tax and tax.payability == "D":
-            split_payment = False
-        else:
-            split_payment = False
-        tax_name = self.name
-        deductible = 0
-        undeductible = 0
-        if tax.parent_tax_ids:
-            return (tax_name, 0, 0, 0, 0)
-        elif not tax.children_tax_ids:
+        tax_name = tax._get_tax_name()
+        if not tax.children_tax_ids:
             base_balance = tax.base_balance
-            deductible = tax_balance = tax.balance
-            if base_balance >= 0 and tax_balance < 0:
-                base_balance = 0
+            balance = tax.balance
             if registry_type == "supplier":
-                return (
-                    tax_name,
-                    -base_balance,
-                    -tax_balance,
-                    -deductible,
-                    -undeductible,
-                )
-            if split_payment and registry_type == "customer":
-                return (tax_name, base_balance, tax_balance, 0, tax_balance)
-            return (tax_name, base_balance, tax_balance, deductible, undeductible)
+                base_balance = -base_balance
+                balance = -balance
+            return (tax_name, base_balance, balance, balance, 0)
         else:
             base_balance = tax.base_balance
             tax_balance = 0
+            deductible = 0
+            undeductible = 0
             for child in tax.children_tax_ids:
                 child_balance = child.balance
-                if (registry_type == "customer" and child.cee_type == "sale") or (
-                    registry_type == "supplier" and child.cee_type == "purchase"
+                if (
+                    data["registry_type"] == "customer" and child.cee_type == "sale"
+                ) or (
+                    data["registry_type"] == "supplier" and child.cee_type == "purchase"
                 ):
                     child_balance = child_balance
                 elif child.cee_type:
@@ -103,19 +75,9 @@
                     deductible += child_balance
                 else:
                     undeductible += child_balance
-            if base_balance >= 0 and tax_balance < 0:
-                base_balance = 0
-            if (hasattr(tax, "rc") and tax.rc) or tax.is_rc():
-                undeductible = tax_balance
-                deductible = 0
             if registry_type == "supplier":
-                return (
-                    tax_name,
-                    -base_balance,
-                    -tax_balance,
-                    -deductible,
-                    -undeductible,
-                )
-            if split_payment and registry_type == "customer":
-                return (tax_name, base_balance, tax_balance, undeductible, deductible)
+                base_balance = -base_balance
+                tax_balance = -tax_balance
+                deductible = -deductible
+                undeductible = -undeductible
             return (tax_name, base_balance, tax_balance, deductible, undeductible)
```

### `l10n_it_ateco/__manifest__.py`

```diff
--- A/l10n_it_ateco/__manifest__.py
+++ B/l10n_it_ateco/__manifest__.py
@@ -3,7 +3,7 @@
     "version": "10.0.1.0.0",
     "category": "Localization/Italy",
     "author": "Abstract,Odoo Community Association (OCA),Odoo Italia Network",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "http://abstract.it",
     "license": "AGPL-3",
     "depends": ["sales_team"],
     "data": [
@@ -12,5 +12,5 @@
         "view/partner_view.xml",
         "data/ateco_data.xml",
     ],
-    "installable": False,
+    "installable": True,
 }
```

### `l10n_it_base_crm/__manifest__.py`

```diff
--- A/l10n_it_base_crm/__manifest__.py
+++ B/l10n_it_base_crm/__manifest__.py
@@ -8,7 +8,7 @@
 - Automatistmi su crm.lead
 """,
     "author": "Agile Business Group,Odoo Community Association (OCA)",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "http://www.agilebg.com",
     "license": "AGPL-3",
     "depends": ["crm", "l10n_it_base"],
     "data": ["crm/crm_view.xml"],
```

### `l10n_it_base_location_geonames_import/__manifest__.py`

```diff
--- A/l10n_it_base_location_geonames_import/__manifest__.py
+++ B/l10n_it_base_location_geonames_import/__manifest__.py
@@ -9,7 +9,7 @@
 Italian provinces
 """,
     "author": "Agile Business Group,Odoo Community Association (OCA)",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "http://www.agilebg.com",
     "depends": ["base_location_geonames_import"],
     "test": [
         "test/import.yml",
```

### `l10n_it_bill_of_entry/__manifest__.py`

```diff
--- A/l10n_it_bill_of_entry/__manifest__.py
+++ B/l10n_it_bill_of_entry/__manifest__.py
@@ -31,7 +31,7 @@
 Alla conferma della fattura spedizioniere, verrà generata la scrittura contabile di giroconto per chiudere la bolla doganale.
 """,
     "author": "Agile Business Group,Odoo Community Association (OCA)",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "http://www.agilebg.com",
     "license": "AGPL-3",
     "depends": ["base", "account_invoice_template"],
     "data": [
```

### `l10n_it_bill_of_entry/wizard/select_template.py`

```diff
--- A/l10n_it_bill_of_entry/wizard/select_template.py
+++ B/l10n_it_bill_of_entry/wizard/select_template.py
@@ -1,4 +1,7 @@
+from odoo.osv import fields
 from odoo.osv import orm
+from odoo.osv import osv
+from odoo.tools.translate import _
 class wizard_select_invoice_template(orm.TransientModel):
     _inherit = "wizard.select.invoice.template"
     def load_template(self, cr, uid, ids, context=None):
```

### `l10n_it_causali_pagamento/__manifest__.py`

```diff
--- A/l10n_it_causali_pagamento/__manifest__.py
+++ B/l10n_it_causali_pagamento/__manifest__.py
@@ -5,11 +5,10 @@
     "version": "10.0.2.0.0",
     "category": "Account",
     "author": "Agile Business Group," "Odoo Community Association (OCA)",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "https://github.com/OCA/l10n-italy/",
     "license": "LGPL-3",
     "depends": [
         "account",
-        "l10n_it_ade",
     ],
     "data": [
         "security/ir.model.access.csv",
```

### `l10n_it_causali_pagamento/tests/test_causali.py`

```diff
--- A/l10n_it_causali_pagamento/tests/test_causali.py
+++ B/l10n_it_causali_pagamento/tests/test_causali.py
@@ -18,3 +18,16 @@
                 )
             ],
         )
+    def test_renaming_causali(self):
+        causale_zo = self.env.ref("l10n_it_causali_pagamento.z")
+        self.assertEqual(causale_zo.code, "ZO")
+        causale_l = self.env.ref("l10n_it_causali_pagamento.l")
+        name = (
+            "Redditi derivanti dall'utilizzazione economica di opere "
+            "dell'ingegno, di brevetti industriali e di processi, formule e "
+            "informazioni relativi a esperienze acquisite in campo "
+            "industriale, commerciale o scientifico, che sono percepiti dagli "
+            "aventi causa a titolo gratuito (ad es. eredi e "
+            "legatari dell'autore e inventore)"
+        )
+        self.assertEqual(causale_l.name, name)
```

### `l10n_it_central_journal/__manifest__.py`

```diff
--- A/l10n_it_central_journal/__manifest__.py
+++ B/l10n_it_central_journal/__manifest__.py
@@ -1,17 +1,11 @@
 {
-    "name": "ITA - Account central journal",
-    "version": "10.0.0.0.9",
+    "name": "Italian Localization - Account central journal",
+    "version": "10.0.1.0.3",
     "category": "Localization/Italy",
-    "summary": "Print fiscal account journal",
-    "author": "Dinamiche Aziendali,Odoo Community Association (OCA),SHS-AV s.r.l.",
-    "website": "https://github.com/OCA/l10n-italy/10.0/l10n_it_central_journal",
-    "development_status": "Alpha",
+    "author": "Dinamiche Aziendali, Odoo Community Association (OCA)",
+    "website": "https://github.com/OCA/l10n-italy/tree/" "10.0/l10n_it_central_journal",
     "license": "AGPL-3",
-    "depends": [
-        "account",
-        "l10n_it_account",
-        "date_range",
-    ],
+    "depends": ["account", "l10n_it_account", "date_range"],
     "data": [
         "security/ir.model.access.csv",
         "report/reports.xml",
@@ -19,6 +13,5 @@
         "views/report_account_central_journal.xml",
         "views/date_range_view.xml",
     ],
-    "maintainer": "Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>",
     "installable": True,
 }
```

### `l10n_it_central_journal/models/account.py`

```diff
--- A/l10n_it_central_journal/models/account.py
+++ B/l10n_it_central_journal/models/account.py
@@ -1,10 +1,10 @@
-from datetime import datetime
 from odoo import fields
 from odoo import models
 import odoo.addons.decimal_precision as dp
 class AccountJournalInherit(models.Model):
     _inherit = "account.journal"
-    central_journal_exclude = fields.Boolean("Exclude from General Journal")
+    central_journal_exclude = fields.Boolean("Exclude from Central \
+            Journal")
 class DateRangeInherit(models.Model):
     _inherit = "date.range"
     date_last_print = fields.Date("Last printed date")
@@ -20,17 +20,3 @@
         digits=dp.get_precision("Account"),
         default=lambda *a: float(),
     )
-    def get_fiscal_daterange(self):
-        fiscal_daterange = self
-        if self:
-            date_start = datetime.strptime(self.date_start, "%Y-%m-%d").date()
-            date_end = datetime.strptime(self.date_end, "%Y-%m-%d").date()
-            fiscal_daterange = self.search(
-                [
-                    ("type_id.fiscal_year", "=", True),
-                    ("date_start", "<=", date_start),
-                    ("date_end", ">=", date_end),
-                ]
-            )
-            fiscal_daterange = fiscal_daterange[0] if fiscal_daterange else self
-        return fiscal_daterange
```

### `l10n_it_central_journal/models/central_journal.py`

```diff
--- A/l10n_it_central_journal/models/central_journal.py
+++ B/l10n_it_central_journal/models/central_journal.py
@@ -1,13 +1,10 @@
-from cStringIO import StringIO
 import logging
 from odoo import api
 from odoo import models
 from odoo.tools.misc import formatLang
-from pyPdf import PdfFileReader
 _logger = logging.getLogger(__name__)
 class ReportGiornale(models.AbstractModel):
     _name = "report.l10n_it_central_journal.report_giornale"
-    _description = "Journal report"
     @api.model
     def render_html(self, docids, data=None):
         lang_code = self._context.get(
@@ -25,11 +22,8 @@
             "save_print_info": self._save_print_info,
             "env": self.env,
             "formatLang": formatLang,
-            "l10n_it_count_fiscal_page_base": data["form"][
-                "l10n_it_count_fiscal_page_base"
-            ],
+            "l10n_it_count_fiscal_page_base": data["form"]["fiscal_page_base"],
             "start_row": data["form"]["start_row"],
-            "orientation": data["form"]["orientation"],
             "year_footer": data["form"]["year_footer"],
             "date_move_line_to": data["form"]["date_move_line_to"],
             "daterange": data["form"]["daterange"],
@@ -48,48 +42,14 @@
         self, daterange_id, print_state, end_date_print, end_row, end_debit, end_credit
     ):
         res = False
-        if print_state == "def" and daterange_id:
-            daterange = (
-                self.env["date.range"]
-                .search([("id", "=", daterange_id)])
-                .get_fiscal_daterange()
-            )
-            res = daterange.write(
-                {
-                    "date_last_print": end_date_print,
-                    "progressive_line_number": end_row,
-                    "progressive_debit": end_debit,
-                    "progressive_credit": end_credit,
-                }
-            )
+        if print_state == "def":
+            datarange_obj = self.env["date.range"]
+            daterange_ids = datarange_obj.search([("id", "=", daterange_id)])
+            print_info = {
+                "date_last_print": end_date_print,
+                "progressive_line_number": end_row,
+                "progressive_debit": end_debit,
+                "progressive_credit": end_credit,
+            }
+            res = daterange_ids.write(print_info)
         return res
-class Report(models.Model):
-    _inherit = "report"
-    @api.model
-    def get_pdf(self, docids, report_name, html=None, data=None):
-        report = super(Report, self).get_pdf(docids, report_name, html, data)
-        if (
-            data
-            and "form" in data
-            and isinstance(
-                data["form"].get("l10n_it_count_fiscal_page_base"), (int, long)
-            )
-        ):
-            page = PdfFileReader(StringIO(report)).getNumPages()
-            form = data["form"]
-            if form["print_state"] == "def" and form["daterange"]:
-                form["l10n_it_count_fiscal_page_base"] += page
-                daterange = (
-                    self.env["date.range"]
-                    .search([("id", "=", form["daterange"])])
-                    .get_fiscal_daterange()
-                )
-                if daterange:
-                    daterange.write(
-                        {
-                            "progressive_page_number": form[
-                                "l10n_it_count_fiscal_page_base"
-                            ]
-                        }
-                    )
-        return report
```

### `l10n_it_central_journal/wizard/print_giornale.py`

```diff
--- A/l10n_it_central_journal/wizard/print_giornale.py
+++ B/l10n_it_central_journal/wizard/print_giornale.py
@@ -6,69 +6,27 @@
 from odoo import models
 from odoo.exceptions import Warning as UserError
 from odoo.tools.misc import flatten
-def fromisoformat(dt, sep="T", only_date=False):
-    if isinstance(dt, datetime):
-        return dt.strftime("%Y-%m-%d" if only_date else "%Y-%m-%d" + sep + "%H:%M:%S")
-    return dt.strftime("%Y-%m-%d" if only_date else "%Y-%m-%d" + sep + "00:00:00")
-def isoformat(dt, sep="T", only_date=False):
-    if len(dt) <= 10 or only_date:
-        return datetime.strptime(dt, "%Y-%m-%d").date()
-    return datetime.strptime(dt, "%Y-%m-%d" + sep + "%H:%M:%S")
 class WizardGiornale(models.TransientModel):
-    _name = "wizard.giornale"
-    _description = "Wizard journal report"
     @api.model
     def _get_journal(self):
         journal_obj = self.env["account.journal"]
-        if self.company_id:
-            journal_ids = journal_obj.search(
-                [
-                    ("central_journal_exclude", "=", False),
-                    ("company_id", "=", self.company_id.id),
-                ]
-            )
-        else:
-            journal_ids = journal_obj.search(
-                [
-                    ("central_journal_exclude", "=", False),
-                ]
-            )
-        return journal_ids
-    @api.model
-    def _get_default_daterange(self):
-        daterange_cls = self.env["date.range"]
-        def_daterange = daterange_cls.search(
-            [("type_id.fiscal_year", "=", True), ("date_last_print", "!=", False)],
-            order="date_last_print desc",
-            limit=1,
+        journal_ids = journal_obj.search(
+            [
+                ("central_journal_exclude", "=", False),
+            ]
         )
-        if not def_daterange:
-            def_daterange = daterange_cls.search(
-                [("type_id.fiscal_year", "=", True)], order="date_start", limit=1
-            )
-        elif def_daterange[0].date_last_print == def_daterange[0].date_end:
-            def_daterange = daterange_cls.search(
-                [
-                    ("type_id.fiscal_year", "=", True),
-                    ("date_start", ">", def_daterange[0].date_end),
-                ],
-                order="date_start",
-                limit=1,
-            )
-        return def_daterange[0].id if def_daterange else False
+        return journal_ids
+    _name = "wizard.giornale"
     date_move_line_from = fields.Date("From date", required=True)
     date_move_line_from_view = fields.Date("From date")
     last_def_date_print = fields.Date("Last definitive date print")
-    first_date_print = fields.Date("First date to print")
     date_move_line_to = fields.Date("To date", required=True)
-    daterange = fields.Many2one(
-        "date.range", "Date Range", required=True, default=_get_default_daterange
-    )
+    daterange = fields.Many2one("date.range", "Date Range", required=True)
     company_id = fields.Many2one(
         related="daterange.company_id", readonly=True, store=True
     )
     progressive_credit = fields.Float("Progressive Credit")
-    progressive_debit = fields.Float("Progressive debit")
+    progressive_debit2 = fields.Float("Progressive debit")
     print_state = fields.Selection(
         [("print", "Ready for printing"), ("printed", "Printed")],
         "State",
@@ -87,55 +45,43 @@
     target_move = fields.Selection(
         [("all", "All"), ("posted", "Posted"), ("draft", "Draft")],
         "Target Move",
-        default="posted",
+        default="all",
     )
     fiscal_page_base = fields.Integer("Last printed page", required=True)
     start_row = fields.Integer("Start row", required=True)
     year_footer = fields.Char(
         string="Year for Footer", help="Value printed near number of page in the footer"
     )
-    orientation = fields.Selection(
-        [("landscape", "Landscape"), ("portrait", "Portrait")],
-        "Orientation",
-        default="landscape",
-    )
     @api.onchange("daterange")
     def on_change_daterange(self):
         if self.daterange:
-            fiscal_daterange = self.daterange.get_fiscal_daterange()
-            self.load_values_from_fiscalyear(fiscal_daterange)
+            date_start = datetime.strptime(self.daterange.date_start, "%Y-%m-%d").date()
+            date_end = datetime.strptime(self.daterange.date_end, "%Y-%m-%d").date()
+            if self.daterange.date_last_print:
+                date_last_print = datetime.strptime(
+                    self.daterange.date_last_print, "%Y-%m-%d"
+                ).date()
+                self.last_def_date_print = date_last_print
+                date_start = (date_last_print + timedelta(days=1)).__str__()
+            else:
+                self.last_def_date_print = None
+            self.date_move_line_from = date_start
+            self.date_move_line_from_view = date_start
+            self.date_move_line_to = date_end
+            if self.daterange.progressive_line_number != 0:
+                self.start_row = self.daterange.progressive_line_number + 1
+            else:
+                self.start_row = self.daterange.progressive_line_number
+            self.progressive_debit2 = self.daterange.progressive_debit
+            self.progressive_credit = self.daterange.progressive_credit
+            if self.last_def_date_print == self.daterange.date_end:
+                self.date_move_line_from_view = self.last_def_date_print
     @api.onchange("date_move_line_from")
     def on_change_date_start(self):
         if self.date_move_line_from:
-            self.year_footer = str(isoformat(self.date_move_line_from).year)
-    def load_values_from_fiscalyear(self, fiscal_daterange):
-        date_start = isoformat(fiscal_daterange.date_start)
-        if fiscal_daterange.date_last_print and (
-            (isoformat(self.daterange.date_start) - timedelta(days=1))
-            <= isoformat(fiscal_daterange.date_last_print)
-            <= isoformat(self.daterange.date_end)
-        ):
-            date_last_print = isoformat(fiscal_daterange.date_last_print)
-            self.last_def_date_print = date_last_print
-            self.date_move_line_from_view = self.last_def_date_print
-            self.date_move_line_from = self.first_date_print = (
-                date_last_print + timedelta(days=1)
+            self.year_footer = str(
+                datetime.strptime(self.date_move_line_from, "%Y-%m-%d").year
             )
-            if self.daterange.date_end > fiscal_daterange.date_last_print:
-                self.date_move_line_to = self.daterange.date_end
-            else:
-                self.date_move_line_to = fiscal_daterange.date_end
-        else:
-            self.last_def_date_print = None
-            self.first_date_print = date_start
-            self.date_move_line_from = date_start
-            self.date_move_line_to = self.daterange.date_end
-        self.start_row = fiscal_daterange.progressive_line_number
-        self.progressive_debit = fiscal_daterange.progressive_debit
-        self.progressive_credit = fiscal_daterange.progressive_credit
-        self.fiscal_page_base = fiscal_daterange.progressive_page_number
-        self.year_footer = str(date_start.year)
-        self.journal_ids = self._get_journal()
     def get_line_ids(self):
         wizard = self
         if wizard.target_move == "all":
@@ -149,7 +95,8 @@
             aml.date >= %(date_from)s
             AND aml.date <= %(date_to)s
             AND am.state in %(target_type)s
-            ORDER BY am.date, am.name, am.id
+            AND aml.journal_id in %(journal_ids)s
+            ORDER BY am.date, am.name
         """
         params = {
             "date_from": wizard.date_move_line_from,
@@ -162,26 +109,19 @@
         move_line_ids = flatten(res)
         return move_line_ids
     def _prepare_datas_form(self):
+        wizard = self
         datas_form = {}
-        datas_form["date_move_line_from"] = self.date_move_line_from
-        datas_form["last_def_date_print"] = self.last_def_date_print
-        datas_form["date_move_line_to"] = self.date_move_line_to
-        datas_form["l10n_it_count_fiscal_page_base"] = self.fiscal_page_base
-        datas_form["progressive_debit"] = self.progressive_debit
-        datas_form["progressive_credit"] = self.progressive_credit
-        datas_form["start_row"] = self.start_row
-        datas_form["daterange"] = self.daterange.id
-        datas_form["year_footer"] = self.year_footer
-        datas_form["orientation"] = self.orientation
-        paperformat = self.env.ref(
-            "l10n_it_account.l10n_it_account_a4_%s" % self.orientation
-        )
-        report = self.env.ref("l10n_it_central_journal.action_report_giornale")
-        report.write({"paperformat_id": paperformat.id})
+        datas_form["date_move_line_from"] = wizard.date_move_line_from
+        datas_form["last_def_date_print"] = wizard.last_def_date_print
+        datas_form["date_move_line_to"] = wizard.date_move_line_to
+        datas_form["fiscal_page_base"] = wizard.fiscal_page_base
+        datas_form["progressive_debit"] = wizard.progressive_debit2
+        datas_form["progressive_credit"] = wizard.progressive_credit
+        datas_form["start_row"] = wizard.start_row
+        datas_form["daterange"] = wizard.daterange.id
+        datas_form["year_footer"] = wizard.year_footer
         return datas_form
-    @api.multi
     def print_giornale(self):
-        self.ensure_one()
         move_line_ids = self.get_line_ids()
         if not move_line_ids:
             raise UserError(_("No documents found in the current selection"))
@@ -190,32 +130,23 @@
         report_name = "l10n_it_central_journal.report_giornale"
         datas = {"ids": move_line_ids, "model": "account.move", "form": datas_form}
         return self.env["report"].get_action([], report_name, data=datas)
-    @api.multi
     def print_giornale_final(self):
-        self.ensure_one()
+        wizard = self
         res_company_obj = self.env["res.company"]
-        if self.target_move != "posted":
-            raise UserError(_("Only posted records"))
-        fiscal_daterange = self.daterange.get_fiscal_daterange()
-        if not fiscal_daterange.type_id.fiscal_year:
-            raise UserError(_("No fiscal date range found! Please create one"))
-        if not self.first_date_print:
-            raise UserError(_("Missing records"))
-        if self.date_move_line_from < self.first_date_print:
+        if wizard.date_move_line_from <= wizard.last_def_date_print:
             raise UserError(_("Date already printed"))
-        elif self.date_move_line_from > self.first_date_print:
-            raise UserError(_("Missing records"))
-        move_line_ids = self.get_line_ids()
-        if not move_line_ids:
-            raise UserError(_("No documents found in the current selection"))
-        datas_form = self._prepare_datas_form()
-        datas_form["print_state"] = "def"
-        report_name = "l10n_it_central_journal.report_giornale"
-        datas = {"ids": move_line_ids, "model": "account.move", "form": datas_form}
-        company = res_company_obj.search([("id", "=", self.company_id.id)])
-        if (
-            not company.period_lock_date
-            or company.period_lock_date < self.date_move_line_to
-        ):
-            company.sudo().period_lock_date = self.date_move_line_to
-        return self.env["report"].get_action([], report_name, data=datas)
+        else:
+            move_line_ids = self.get_line_ids()
+            if not move_line_ids:
+                raise UserError(_("No documents found in the current selection"))
+            datas_form = self._prepare_datas_form()
+            datas_form["print_state"] = "def"
+            report_name = "l10n_it_central_journal.report_giornale"
+            datas = {"ids": move_line_ids, "model": "account.move", "form": datas_form}
+            company = res_company_obj.search([("id", "=", self.company_id.id)])
+            if (
+                not company.period_lock_date
+                or company.period_lock_date < self.date_move_line_to
+            ):
+                company.sudo().period_lock_date = self.date_move_line_to
+            return self.env["report"].get_action([], report_name, data=datas)
```

### `l10n_it_corrispettivi/__init__.py`

```diff
--- A/l10n_it_corrispettivi/__init__.py
+++ B/l10n_it_corrispettivi/__init__.py
@@ -1 +1,2 @@
 from . import models
+from . import wizards
```

### `l10n_it_corrispettivi/__manifest__.py`

```diff
--- A/l10n_it_corrispettivi/__manifest__.py
+++ B/l10n_it_corrispettivi/__manifest__.py
@@ -1,10 +1,10 @@
 {
     "name": "Italian Localization - Corrispettivi",
-    "version": "10.0.1.1.0",
+    "version": "10.0.1.2.4",
     "category": "Accounting & Finance",
     "author": "Odoo Italian Community, Agile Business Group, "
     "Odoo Community Association (OCA)",
-    "website": "https://github.com/OCA/l10n-italy" "l10n_it_corrispettivi",
+    "website": "https://github.com/OCA/l10n-italy/tree/10.0/" "l10n_it_corrispettivi",
     "license": "LGPL-3",
     "depends": ["account"],
     "data": ["views/account_report.xml", "views/account_view.xml"],
```

### `l10n_it_corrispettivi/models/account.py`

```diff
--- A/l10n_it_corrispettivi/models/account.py
+++ B/l10n_it_corrispettivi/models/account.py
@@ -7,26 +7,26 @@
     _inherit = "account.invoice"
     @api.model
     def _default_partner_id(self):
-        if not self._context.get("default_corrispettivi", False):
+        if not self.env.context.get("default_corrispettivi", False):
             return False
         return self.env.ref("base.public_user").partner_id.id
+    @api.model
+    def _default_journal(self):
+        if not self.env.context.get("default_corrispettivi", False):
+            return super(AccountInvoice, self)._default_journal()
+        company_id = self.env.context.get("company_id", self.env.user.company_id)
+        return self.env["account.journal"].get_corr_journal(company_id)
     corrispettivo = fields.Boolean(
         string="Corrispettivo",
         related="journal_id.corrispettivi",
         readonly=True,
         store=True,
     )
-    account_id = fields.Many2one()
     partner_id = fields.Many2one(default=_default_partner_id)
-    @api.model
-    def _default_journal(self):
-        if not self._context.get("default_corrispettivi", False):
-            return super(AccountInvoice, self)._default_journal()
-        company_id = self._context.get("company_id", self.env.user.company_id)
-        return self.env["account.journal"].get_corr_journal(company_id)
+    journal_id = fields.Many2one(default=_default_journal)
     @api.onchange("company_id")
     def onchange_company_id_corrispettivi(self):
-        if not self._context.get("default_corrispettivi", False):
+        if not self.env.context.get("default_corrispettivi", False):
             return
         self.set_corr_journal()
     @api.onchange("partner_id")
@@ -40,6 +40,14 @@
             invoice.journal_id = self.env["account.journal"].get_corr_journal(
                 invoice.company_id
             )
+    @api.multi
+    def corrispettivo_print(self):
+        """Print the corrispettivo and mark it as sent"""
+        self.ensure_one()
+        self.sent = True
+        return self.env["report"].get_action(
+            self, "l10n_it_corrispettivi.report_corrispettivi"
+        )
 class AccountJournal(models.Model):
     _inherit = "account.journal"
     corrispettivi = fields.Boolean(string="Corrispettivi")
@@ -62,8 +70,20 @@
     @api.model
     def get_corr_fiscal_pos(self, company_id):
         corr_fiscal_pos = self.search(
-            [("corrispettivi", "=", True), ("company_id", "=", company_id.id)], limit=1
+            [
+                ("company_id", "=", company_id.id),
+                ("corrispettivi", "=", True),
+            ],
+            limit=1,
         )
+        if not corr_fiscal_pos:
+            corr_fiscal_pos = self.search(
+                [
+                    ("company_id", "=", False),
+                    ("corrispettivi", "=", True),
+                ],
+                limit=1,
+            )
         return corr_fiscal_pos
 class ResPartner(models.Model):
     _inherit = "res.partner"
```

### `l10n_it_ddt/__init__.py`

```diff
--- A/l10n_it_ddt/__init__.py
+++ B/l10n_it_ddt/__init__.py
@@ -1,3 +1,2 @@
 from . import models
 from . import wizard
-from ._check4deps_ import check_4_depending
```

### `l10n_it_ddt/__manifest__.py`

```diff
--- A/l10n_it_ddt/__manifest__.py
+++ B/l10n_it_ddt/__manifest__.py
@@ -1,52 +1,35 @@
 {
     "name": "DDT",
-    "version": "10.0.1.8.33",
+    "version": "10.0.1.9.0",
     "category": "Localization/Italy",
-    "summary": "Delivery Document Type",
-    "author": (
-        "Odoo Community Association (OCA) and other subjects,Abstract"
-        ",Agile Business Group sagl,Apulia Software s.r.l.,Open Force"
-        ",Dinamiche Aziendali,SHS-AV s.r.l."
-    ),
-    "website": "https://www.zeroincombenze.it/fatturazione-elettronica",
-    "development_status": "Alpha",
+    "summary": "Documento di Trasporto",
+    "author": "Davide Corio, Odoo Community Association (OCA),"
+    "Agile Business Group, Francesco Apruzzese, "
+    "Openforce di Camilli Alessandro",
+    "website": "https://odoo-community.org/",
     "license": "AGPL-3",
     "depends": [
-        "l10n_it_ade",
-        "l10n_it_einvoice_base",
         "sale_stock",
-        "stock",
         "stock_account",
-        "delivery",
         "stock_picking_package_preparation_line",
-        "account_invoice_pricelist",
-        "account_invoice_partner_carrier",
     ],
-    "version_depends": ["stock_picking_package_preparation_line>=10.0.1.0.5"],
     "data": [
         "security/ir.model.access.csv",
         "security/security.xml",
         "data/ddt_data.xml",
         "views/stock_picking_package_preparation.xml",
-        "views/ddt_data.xml",
         "views/stock_picking.xml",
-        "views/partner_view.xml",
+        "views/partner.xml",
         "views/product.xml",
         "views/account.xml",
         "views/sale.xml",
         "views/stock_location.xml",
-        "views/delivery_carrier_view.xml",
-        "views/config_view.xml",
         "wizard/add_picking_to_ddt.xml",
         "wizard/ddt_from_picking.xml",
         "wizard/ddt_create_invoice.xml",
-        "wizard/ddt_line_create_invoice.xml",
         "wizard/ddt_invoicing.xml",
-        "wizard/create_ddt.xml",
         "views/report_ddt.xml",
         "data/mail_template_data.xml",
     ],
-    "maintainer": "Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>",
     "installable": True,
-    "pre_init_hook": "check_4_depending",
 }
```

### `l10n_it_ddt/models/__init__.py`

```diff
--- A/l10n_it_ddt/models/__init__.py
+++ B/l10n_it_ddt/models/__init__.py
@@ -1,10 +1,7 @@
 from . import account
-from . import delivery_carrier
-from . import ir_sequence
 from . import partner
 from . import product
-from . import res_company
-from . import sale_order
+from . import sale
+from . import stock
 from . import stock_location
-from . import stock_picking
 from . import stock_picking_package_preparation
```

### `l10n_it_ddt/models/account.py`

```diff
--- A/l10n_it_ddt/models/account.py
+++ B/l10n_it_ddt/models/account.py
@@ -1,9 +1,6 @@
-from odoo import _
 from odoo import api
 from odoo import fields
 from odoo import models
-import odoo.addons.decimal_precision as dp
-from odoo.exceptions import UserError
 class AccountInvoice(models.Model):
     _inherit = "account.invoice"
     carriage_condition_id = fields.Many2one(
@@ -18,22 +15,13 @@
     transportation_method_id = fields.Many2one(
         "stock.picking.transportation_method", string="Method of Transportation"
     )
-    carrier_id = fields.Many2one(
-        "delivery.carrier",
-        string="Delivery Method",
-        help="Fill this field if you plan to invoice the shipping based on picking.",
-    )
-    delivery_price = fields.Float(
-        string="Estimated Delivery Price", compute="_compute_delivery_price", store=True
-    )
+    carrier_id = fields.Many2one("res.partner", string="Carrier")
     parcels = fields.Integer("Parcels")
-    weight = fields.Float(string="Weight", digits=dp.get_precision("Stock Weight"))
-    gross_weight = fields.Float(
-        string="Gross Weight", digits=dp.get_precision("Stock Weight")
-    )
+    weight = fields.Float(string="Weight")
+    gross_weight = fields.Float(string="Gross Weight")
     volume = fields.Float("Volume")
     ddt_ids = fields.One2many(
-        "stock.picking.package.preparation", "invoice_id", string="DDT", copy=False
+        "stock.picking.package.preparation", "invoice_id", string="DDT"
     )
     @api.onchange("partner_id", "company_id")
     def _onchange_partner_id(self):
@@ -44,94 +32,6 @@
             self.transportation_reason_id = self.partner_id.transportation_reason_id.id
             self.transportation_method_id = self.partner_id.transportation_method_id.id
         return res
-    @api.depends("carrier_id", "invoice_line_ids")
-    def _compute_delivery_price(self):
-        for inv in self:
-            if inv.state != "draft" or not inv.invoice_line_ids:
-                continue
-            if inv.company_id.delivery_price_policy == "delivery":
-                delivery_price = 0.0
-                for line in inv.invoice_line_ids:
-                    if line.is_delivery:
-                        delivery_price += line.price_subtotal
-                inv.delivery_price = delivery_price
-    @api.multi
-    def _delivery_unset(self):
-        self.env["account.invoice.line"].search(
-            [("invoice_id", "in", self.ids), ("is_delivery", "=", True)]
-        ).unlink()
-    @api.multi
-    def delivery_set(self):
-        self._delivery_unset()
-        for inv in self:
-            if inv.state not in ("draft", "sent"):
-                raise UserError(
-                    _("The invoice state have to be draft to add delivery lines.")
-                )
-            if inv.company_id.delivery_price_policy == "delivery":
-                carriers = {}
-                delivery_price = 0.0
-                for line in inv.invoice_line_ids:
-                    if line.ddt_line_id:
-                        ddt = line.ddt_line_id.package_preparation_id
-                        if ddt not in carriers:
-                            carriers[ddt] = {}
-                            if ddt.carrier_id:
-                                carriers[ddt]["carrier"] = ddt.carrier_id
-                            elif (
-                                line.sale_line_id
-                                and line.sale_line_id.order_id
-                                and line.sale_line_id.order_id.carrier_id
-                            ):
-                                carriers[ddt][
-                                    "carrier"
-                                ] = line.sale_line_id.order_id.carrier_id
-                            carriers[ddt]["delivery_price"] = ddt.delivery_price
-                            delivery_price += ddt.delivery_price
-                for ddt in carriers.keys():
-                    inv._create_delivery_line(
-                        carriers[ddt]["carrier"], carriers[ddt]["delivery_price"]
-                    )
-                inv.delivery_price = delivery_price
-        return True
-    def _create_delivery_line(self, carrier, price_unit):
-        AccountInvoiceLine = self.env["account.invoice.line"]
-        if self.partner_id:
-            carrier = carrier.with_context(lang=self.partner_id.lang)
-        taxes = carrier.product_id.taxes_id.filtered(
-            lambda t: t.company_id.id == self.company_id.id
-        )
-        taxes_ids = taxes.ids
-        if self.partner_id and self.fiscal_position_id:
-            taxes_ids = self.fiscal_position_id.map_tax(
-                taxes, carrier.product_id, self.partner_id
-            ).ids
-        account_id = AccountInvoiceLine.get_invoice_line_account(
-            "out_invoice", carrier.product_id, self.fiscal_position_id, self.company_id
-        )
-        carrier_with_partner_lang = carrier.with_context(lang=self.partner_id.lang)
-        if carrier_with_partner_lang.product_id.description_sale:
-            inv_description = "%s: %s" % (
-                carrier_with_partner_lang.name,
-                carrier_with_partner_lang.product_id.description_sale,
-            )
-        else:
-            inv_description = carrier_with_partner_lang.name
-        values = {
-            "account_id": account_id.id,
-            "invoice_id": self.id,
-            "name": inv_description,
-            "quantity": 1,
-            "uom_id": carrier.product_id.uom_id.id,
-            "product_id": carrier.product_id.id,
-            "price_unit": price_unit,
-            "invoice_line_tax_ids": [(6, 0, taxes_ids)],
-            "is_delivery": True,
-        }
-        if self.invoice_line_ids:
-            values["sequence"] = self.invoice_line_ids[-1].sequence + 1
-        invl = AccountInvoiceLine.sudo().create(values)
-        return invl
 class AccountInvoiceLine(models.Model):
     _inherit = "account.invoice.line"
     ddt_id = fields.Many2one(
@@ -139,39 +39,10 @@
         string="Ddt",
         related="ddt_line_id.package_preparation_id",
         store=True,
-        copy=False,
     )
     ddt_line_id = fields.Many2one(
-        "stock.picking.package.preparation.line", string="Ddt line", copy=False
+        "stock.picking.package.preparation.line", string="Ddt line"
     )
     ddt_sequence = fields.Integer(
-        string="Ddt sequence", related="ddt_line_id.sequence", store=True, copy=False
+        string="Ddt sequence", related="ddt_line_id.sequence", store=True
     )
-    weight = fields.Float(string="Line Weight", digits=dp.get_precision("Stock Weight"))
-    sale_line_id = fields.Many2one(
-        "sale.order.line", string="Sale order line", store=True, readonly=True
-    )
-    sale_line_ids = fields.Many2many(
-        "sale.order.line", string="Sale order lines", store=True, readonly=True
-    )
-    is_delivery = fields.Boolean(string="Is a Delivery", default=False)
-    @api.model
-    def weight_in_range(self, weight, prod_weight):
-        return prod_weight * 0.7 <= weight <= prod_weight * 1.5
-    @api.onchange("product_id", "quantity")
-    def _compute_weight(self):
-        if self.product_id:
-            prod_weight = (
-                self.product_id.weight or self.product_id.product_tmpl_id.weight
-            )
-            line_weight = prod_weight * self.quantity
-            if line_weight and not self.weight_in_range(self.weight, line_weight):
-                self.weight = line_weight
-    @api.multi
-    def unlink(self):
-        ddt_line_model = self.env["stock.picking.package.preparation.line"]
-        for line_inv in self:
-            ddt_lines = ddt_line_model.search([("invoice_line_id", "=", line_inv.id)])
-            for ddt in ddt_lines:
-                ddt.package_preparation_id.write({"invoice_id": False})
-        super(AccountInvoiceLine, self).unlink()
```

### `l10n_it_ddt/models/partner.py`

```diff
--- A/l10n_it_ddt/models/partner.py
+++ B/l10n_it_ddt/models/partner.py
@@ -19,7 +19,6 @@
             ("nothing", "One DDT - One Invoice"),
             ("billing_partner", "Billing Partner"),
             ("shipping_partner", "Shipping Partner"),
-            ("sale_order", "By Sale Order"),
             ("code_group", "Code group"),
         ],
         "DDT invoicing group",
@@ -27,10 +26,8 @@
     )
     ddt_code_group = fields.Char(string="Code group")
     ddt_show_price = fields.Boolean(
-        string="DDT show prices",
-        default=False,
-        help="Show prices and \
-        discounts in ddt report",
+        string="DDT show prices", default=False, help="Show prices and \
+        discounts in ddt report"
     )
     ddt_invoice_exclude = fields.Boolean(
         string="Do not invoice services from DDT",
@@ -38,4 +35,3 @@
         "invoiced from DDT. If set on the partner, this parameter will"
         "be automatically applied to Sale Orders.",
     )
-    delivery_carrier_note = fields.Text(string="Delivery Carrier Note")
```

### `l10n_it_ddt/models/product.py`

```diff
--- A/l10n_it_ddt/models/product.py
+++ B/l10n_it_ddt/models/product.py
@@ -1,4 +1,3 @@
-from odoo import api
 from odoo import fields
 from odoo import models
 class ProductTemplate(models.Model):
@@ -8,34 +7,3 @@
         default=True,
         help="If flagged this service will not be automatically " "invoiced from DDT.",
     )
-    is_delivery = fields.Boolean(string="Is a Delivery", default=False)
-    @api.multi
-    def write(self, vals):
-        res = super(ProductTemplate, self).write(vals)
-        for template in self:
-            if not template.is_delivery and self.env["delivery.carrier"].search(
-                [("product_id", "in", template.product_variant_ids.ids)]
-            ):
-                template.is_delivery = True
-        return res
-    @api.model
-    def create(self, vals):
-        template = super(ProductTemplate, self).create(vals)
-        if self.env["delivery.carrier"].search(
-            [("product_id", "in", template.product_variant_ids.ids)]
-        ):
-            if not template.is_delivery and self.env["delivery.carrier"].search(
-                [("product_id", "in", template.product_variant_ids.ids)]
-            ):
-                template.is_delivery = True
-        return template
-class ProductProduct(models.Model):
-    _inherit = "product.product"
-    ddt_invoice_exclude = fields.Boolean(
-        related="product_tmpl_id.ddt_invoice_exclude",
-        string="Exclude from DDT invoicing",
-        help="If flagged this service will not be automatically " "invoiced from DDT.",
-    )
-    is_delivery = fields.Boolean(
-        related="product_tmpl_id.is_delivery", string="Is a Delivery"
-    )
```

### `l10n_it_ddt/models/stock_picking_package_preparation.py`

```diff
--- A/l10n_it_ddt/models/stock_picking_package_preparation.py
+++ B/l10n_it_ddt/models/stock_picking_package_preparation.py
@@ -6,6 +6,7 @@
 import odoo.addons.decimal_precision as dp
 from odoo.exceptions import Warning as UserError
 from odoo.tools import DEFAULT_SERVER_DATE_FORMAT
+from odoo.tools import float_is_zero
 from odoo.tools.misc import formatLang
 class StockPickingCarriageCondition(models.Model):
     _name = "stock.picking.carriage_condition"
@@ -57,53 +58,9 @@
 class StockPickingPackagePreparation(models.Model):
     _inherit = "stock.picking.package.preparation"
     _rec_name = "display_name"
-    _order = "ddt_number desc, date desc"
-    _sql_constraints = [
-        ("ddt_number", "unique(ddt_number)", "DdT number already exists!")
-    ]
-    FIELD_MAP = {
-        "res.partner": {
-            "partner_id": "id",
-            "carrier_id": "property_delivery_carrier_id",
-            "show_price": "ddt_show_price",
-            "pricelist_id": "property_product_pricelist",
-            "note": "delivery_carrier_note",
-        },
-        "stock.ddt.type": {
-            "ddt_type_id": "id",
-            "goods_description_id": "default_goods_description_id",
-            "carriage_condition_id": "default_carriage_condition_id",
-            "transportation_reason_id": "default_transportation_reason_id",
-            "transportation_method_id": "default_transportation_method_id",
-        },
-        "delivery.carrier": {
-            "carrier_id": "id",
-        },
-        "sale.order": {},
-        "stock.picking": {
-            "ddt_type_id": "ddt_type",
-            "gross_weight": "shipping_weight",
-        },
-        "stock.picking.package.preparation": {
-            "weight": "weight_manual",
-        },
-    }
-    def fieldname_of_model(self, model, fieldname):
-        fieldname = self.FIELD_MAP[model].get(fieldname, fieldname)
-        if fieldname not in self.env[model]:
-            fieldname = False
-        return fieldname
-    def reverse_fieldname_of_model(self, model, fieldname):
-        for name, pp_name in self.FIELD_MAP[model].items():
-            if pp_name and fieldname == pp_name:
-                fieldname = name
-                break
-        if fieldname not in self.env[model]:
-            fieldname = False
-        return fieldname
+    _order = "ddt_number, date desc"
     @api.multi
     @api.depends("transportation_reason_id.to_be_invoiced")
-    @api.depends("transportation_reason_id.to_be_invoiced")
     def _compute_to_be_invoiced(self):
         for ddt in self:
             ddt.to_be_invoiced = (
@@ -112,77 +69,7 @@
                 or False
             )
     def _default_ddt_type(self):
-        signature = self.env.user.signature
-        if signature:
-            a = signature.find(">")
-            b = signature.find("<", a)
-            signature = signature[a + 1 : b]
-            res = self.env["stock.ddt.type"].search(
-                [("name", "ilike", signature)], limit=1
-            )
-            if res:
-                return res.id
-        ids = self.env["stock.ddt.type"].search([], limit=1)
-        if not ids:
-            return False
-        return ids[0].id
-    def _default_pricelist(self):
-        for line in self.line_ids:
-            if line.sale_id:
-                return line.sale_line_id.order_id.pricelist_id.id
-        return (
-            self.partner_id.property_product_pricelist
-            and self.partner_id.property_product_pricelist.id
-            or False
-        )
-    def _set_parcel_qty(self):
-        if self.parcels == 0:
-            return 1
-        return self.parcels
-    @api.depends("line_ids.price_total", "delivery_price")
-    def _amount_all(self):
-        """
-        Compute the total amounts of the DdT.
-        """
-        for ddt in self:
-            amount_untaxed = amount_tax = tax_rate = 0.0
-            for line in ddt.line_ids:
-                tax_rate = max(
-                    [tax_rate]
-                    + [x.amount for x in line.tax_ids if x.amount_type == "percent"]
-                )
-                amount_untaxed += line.price_subtotal
-                if ddt.company_id.tax_calculation_rounding_method == "round_globally":
-                    price = line.price_unit * (1 - (line.discount or 0.0) / 100.0)
-                    taxes = line.tax_ids.compute_all(
-                        price,
-                        line.currency_id,
-                        line.product_uom_qty,
-                        product=line.product_id,
-                        partner=ddt.partner_shipping_id,
-                    )
-                    amount_tax += sum(
-                        t.get("amount", 0.0) for t in taxes.get("taxes", [])
-                    )
-                else:
-                    amount_tax += line.price_tax
-            if ddt.delivery_price:
-                amount_untaxed += ddt.delivery_price
-                amount_tax += ddt.delivery_price * tax_rate / 100
-            ddt.update(
-                {
-                    "amount_untaxed": ddt.currency_id.round(amount_untaxed),
-                    "amount_tax": ddt.currency_id.round(amount_tax),
-                    "amount_total": amount_untaxed + amount_tax,
-                }
-            )
-    @api.depends("carrier_id", "line_ids")
-    def _compute_delivery_price(self):
-        for ddt in self:
-            if ddt.state == "cancel" or not ddt.carrier_id or not ddt.line_ids:
-                continue
-            else:
-                ddt.delivery_set()
+        return self.env["stock.ddt.type"].search([], limit=1)
     ddt_type_id = fields.Many2one(
         "stock.ddt.type", string="DdT Type", default=_default_ddt_type
     )
@@ -200,36 +87,13 @@
     transportation_method_id = fields.Many2one(
         "stock.picking.transportation_method", string="Method of Transportation"
     )
-    pricelist_id = fields.Many2one(
-        "product.pricelist",
-        string="Pricelist",
-        default=_default_pricelist,
-        readonly=True,
-        states={"draft": [("readonly", False)]},
-        help="Pricelist for current sales order.",
-    )
-    carrier_id = fields.Many2one(
-        "delivery.carrier",
-        string="Delivery Method",
-        help="Fill this field if you plan to invoice the shipping based on picking.",
-    )
-    delivery_price = fields.Float(
-        string="Estimated Delivery Price", compute="_compute_delivery_price", store=True
-    )
-    partner_carrier_id = fields.Many2one(
-        "res.partner",
-        string="Carrier",
-        oldname="carrier_id",
-    )
-    parcels = fields.Integer("Parcels", default=_set_parcel_qty)
+    carrier_id = fields.Many2one("res.partner", string="Carrier")
+    parcels = fields.Integer("Parcels")
     display_name = fields.Char(string="Name", compute="_compute_clean_display_name")
     volume = fields.Float("Volume")
     invoice_id = fields.Many2one(
         "account.invoice", string="Invoice", readonly=True, copy=False
     )
-    invoice_ids = fields.Many2many(
-        "account.invoice", string="Invoices", readonly=True, copy=False
-    )
     to_be_invoiced = fields.Boolean(
         string="To be Invoiced",
         store=True,
@@ -247,34 +111,6 @@
     check_if_picking_done = fields.Boolean(
         compute="_compute_check_if_picking_done",
     )
-    currency_id = fields.Many2one(
-        related="company_id.currency_id", string="Currency", store=True, readonly=True
-    )
-    amount_untaxed = fields.Monetary(
-        string="Untaxed Amount",
-        store=True,
-        readonly=True,
-        compute="_amount_all",
-        track_visibility="always",
-    )
-    amount_tax = fields.Monetary(
-        string="Taxes",
-        store=True,
-        readonly=True,
-        compute="_amount_all",
-        track_visibility="always",
-    )
-    amount_total = fields.Monetary(
-        string="Total",
-        store=True,
-        readonly=True,
-        compute="_amount_all",
-        track_visibility="always",
-    )
-    @api.multi
-    def button_dummy(self):
-        self._amount_all()
-        return True
     @api.multi
     @api.depends("picking_ids", "picking_ids.state")
     def _compute_check_if_picking_done(self):
@@ -309,11 +145,6 @@
                 else self.ddt_type_id.default_transportation_method_id
             )
             self.show_price = self.partner_id.ddt_show_price
-    @api.multi
-    @api.onchange("carrier_id")
-    def onchange_carrier_id(self):
-        if self.state != "cancel":
-            self.delivery_set()
     @api.model
     def check_linked_picking(self, picking):
         ddt = self.search([("picking_ids", "=", picking.id)])
@@ -321,395 +152,44 @@
             raise UserError(
                 _("Selected Picking is already linked to DDT: %s") % ddt.display_name
             )
-    @api.model
-    def get_delivery_value(
-        self,
-        vals,
-        source,
-        fieldname,
-        defaults=None,
-        target=None,
-        partner=None,
-        order=None,
-        carrier=None,
-        ddt_type=None,
-    ):
-        """Return specific conditions in the document (mainly DdT).
-        Inherit fallback condition:
-        current (picking) > sale order > delivery method > ddt type > customer
-        Workflow (rp=res.partner, dt=stock.ddt.type dc=delivery.carrier,
-                  so=sale.order, sp=stock.picking,
-                  pp=stock.picking.package.preparation/DdT):
-        Standard field name      | rp | dt | dc | so | sp | pp
-        -------------------------|----|----|----|----|----|---
-        ddt_type_id              | X  | ID | X  | Ok | 3. | Ok
-        (delivery_)carrier_id    | 1. | X  | ID | Ok | Ok | Ok
-        goods_description_id     | Ok | 2. | Ok | Ok | X  | Ok
-        carriage_condition_id    | Ok | 2. | Ok | Ok | X  | Ok
-        transportation_reason_id | Ok | 2. | Ok | Ok | X  | Ok
-        transportation_method_id | Ok | 2. | Ok | Ok | X  | Ok
-        partner_carrier_id       | 7. | X  | Ok | Ok | X  | Ok
-        show_price               | 5. | X  | X  | X  | X  | Ok
-        pricelist_id             | Ok | X  | X  | X  | X  | Ok
-        note                     | X  | Ok | Ok | Ok | X  | Ok
-        parcels (*)              |    |    |    | Ok | 4. | Ok
-        weight (*)               |    |    |    | Ok | Ok | Ok
-        gross_weight (*)         |    |    |    | Ok | 6. | Ok
-        where:
-            Ok: field in the model
-            X:  field not in model
-            ID: field is key of model
-        1.  field name is "property_delivery_carrier_id"
-        2.  field name is prefixed by "default_"
-        3.  field name is ddt_type
-        4.  field name is "number_of packages"
-        5.  field name is "ddt_show_price"
-        6.  field name is "shipping_weight"
-        7.  field name is delivery_carrier_note and it is merged on the top
-        (*) field evaluated by sum, searched only in <sp> and <so>
-        Field names of pp/DdT are used as Rosetta Stone
-        Args:
-            vals (dict): values dictionary of target model to upgrade
-            source (obj): source record of sale.order (may be None) or stock.picking
-            fieldname (str): name of field to upgrade (name refers to pp/DdT model)
-            defaults (dict): default values
-            target (str): target model: may be pp/Ddt or sale.order
-                          (default stock.picking.package.preparation/DdT)
-            partner (obj): customer record
-            order (obj): sale order record
-            carrier (obj): delivery carrier record
-            ddt_type (obj): ddt type record
-        return:
-            vals (dict)
-        """
-        def store_value(vals, tgt_fieldname, src_fieldname, src_obj):
-            if src_fieldname and src_obj and src_fieldname in src_obj:
-                if src_fieldname == "id":
-                    vals[tgt_fieldname] = src_obj.id
-                elif src_obj[src_fieldname]:
-                    if hasattr(src_obj[src_fieldname], "id"):
-                        vals[tgt_fieldname] = src_obj[src_fieldname].id
-                    else:
-                        vals[tgt_fieldname] = src_obj[src_fieldname]
-            return vals
-        def get_ref_obj(
-            vals,
-            fieldname,
-            ref_fieldname,
-            obj_name,
-            source,
-            source_name,
-            obj,
-        ):
-            obj_fieldname = self.fieldname_of_model(obj_name, fieldname)
-            if not obj and obj_fieldname:
-                tgt_ref_name = self.fieldname_of_model(target, ref_fieldname)
-                src_ref_name = self.fieldname_of_model(source_name, ref_fieldname)
-                if vals.get(tgt_ref_name):
-                    obj = self.env[obj_name].browse(vals[tgt_ref_name])
-                elif src_ref_name and source and source[src_ref_name]:
-                    obj = source[src_ref_name]
-                elif source_name == "stock.picking":
-                    src_ref_name = self.fieldname_of_model("sale.order", ref_fieldname)
-                    obj = source.sale_id[src_ref_name]
-            if obj and obj_fieldname:
-                tgt_fieldname = self.fieldname_of_model(target, fieldname)
-                vals = store_value(vals, tgt_fieldname, obj_fieldname, obj)
-            return vals
-        if source and source._name not in ("stock.picking", "sale.order"):
-            raise UserError(_("Invalid document record type"))
-        target = target or "stock.picking.package.preparation"
-        source_name = source and source._name or target
-        if fieldname in self.env[target]:
-            tgt_fieldname = fieldname
-            pp_fieldname = self.reverse_fieldname_of_model(target, fieldname)
-        else:
-            tgt_fieldname = self.fieldname_of_model(target, fieldname)
-            pp_fieldname = fieldname
-        if vals.get(tgt_fieldname) and tgt_fieldname != "note":
-            return vals
-        if source_name == "stock.picking":
-            so_fieldname = self.fieldname_of_model("sale.order", pp_fieldname)
-        elif source_name == "sale.order":
-            so_fieldname = self.reverse_fieldname_of_model(source_name, pp_fieldname)
-        if source_name != "sale.order" and so_fieldname:
-            if not order:
-                if (
-                    source_name == "stock.picking"
-                    and source.sale_id
-                    and source.sale_id[so_fieldname]
-                ):
-                    order = source.sale_id
-            vals = store_value(vals, tgt_fieldname, so_fieldname, order)
-        if not vals.get(tgt_fieldname):
-            vals = get_ref_obj(
-                vals,
-                pp_fieldname,
-                "carrier_id",
-                "delivery.carrier",
-                source,
-                source_name,
-                carrier,
-            )
-        if not vals.get(tgt_fieldname):
-            vals = get_ref_obj(
-                vals,
-                pp_fieldname,
-                "ddt_type_id",
-                "stock.ddt.type",
-                source,
-                source_name,
-                ddt_type,
-            )
-        note_by_partner = False
-        if not vals.get(tgt_fieldname):
-            vals = get_ref_obj(
-                vals,
-                pp_fieldname,
-                "partner_id",
-                "res.partner",
-                source,
-                source_name,
-                partner,
-            )
-            note_by_partner = True
-        if not vals.get(tgt_fieldname):
-            if defaults and fieldname in defaults:
-                vals[tgt_fieldname] = defaults[fieldname]
-            elif defaults and tgt_fieldname in defaults:
-                vals[tgt_fieldname] = defaults[tgt_fieldname]
-        if tgt_fieldname == "note" and partner and not note_by_partner:
-            vals[tgt_fieldname] = (
-                (partner.delivery_carrier_note or "")
-                + ("\n" if partner.delivery_carrier_note else "")
-                + vals.get(tgt_fieldname, "")
-            )
-            if not vals[tgt_fieldname]:
-                del vals[tgt_fieldname]
-        return vals
-    @api.model
-    def sum_delivery_value(self, vals, picking, fieldname):
-        ddt_model = self.env["stock.picking.package.preparation"]
-        pp_fieldname = ddt_model.fieldname_of_model(
-            "stock.picking.package.preparation", fieldname
-        )
-        so_fieldname = ddt_model.fieldname_of_model("sale.order", fieldname)
-        sp_fieldname = ddt_model.fieldname_of_model("stock.picking", fieldname)
-        if not vals.get(pp_fieldname):
-            vals[pp_fieldname] = 0
-        if sp_fieldname and picking[sp_fieldname]:
-            vals[pp_fieldname] += picking[sp_fieldname]
-        elif so_fieldname and picking.sale_id:
-            vals[pp_fieldname] += picking.sale_id[so_fieldname]
-        return vals
-    @api.model
-    def preparare_ddt_data(self, pickings=None, defaults=None):
-        pickings = pickings or self.env["stock.picking"]
-        all_pickings = self.picking_ids + pickings
-        vals = {"partner_id": False, "partner_shipping_id": False}
-        if len(all_pickings.mapped("location_dest_id")) > 1:
-            raise UserError(_("Selected pickings have different destinations"))
-        partner_invoice_id = False
-        for picking in all_pickings:
-            if picking not in self.picking_ids:
-                self.check_linked_picking(picking)
-            shipping_partner = picking.get_ddt_shipping_partner()
-            if not vals["partner_shipping_id"]:
-                vals["partner_shipping_id"] = shipping_partner.id
-            elif vals["partner_shipping_id"] != shipping_partner.id:
-                raise UserError(_("Selected Pickings have different Shipping Partner"))
-            partner = shipping_partner.commercial_partner_id
-            if partner.type != "contact" and partner.parent_id:
-                partner = partner.parent_id
-            order = picking.sale_id
-            if order:
-                if not vals["partner_id"]:
-                    vals["partner_id"] = order.partner_id.id
-                elif vals["partner_id"] != order.partner_id.id:
-                    raise UserError(_("Selected Pickings have different Partner"))
-                if vals["partner_shipping_id"] != order.partner_shipping_id.id:
-                    raise UserError(
-                        _("Selected Pickings have different Shipping Partner")
-                    )
-                if not partner_invoice_id:
-                    partner_invoice_id = order.partner_invoice_id
-                if partner_invoice_id != order.partner_invoice_id:
-                    if vals["partner_shipping_id"] != order.partner_shipping_id:
-                        raise UserError(
-                            _("Selected Pickings have different Invoice Partner")
-                        )
-                for fieldname, condition_help in (
-                    ("carrier_id", _("delivery method")),
-                    ("carriage_condition_id", _("carriage condition")),
-                    ("transportation_reason_id", _("transportation reason")),
-                    ("transportation_method_id", _("transportation method")),
-                    ("partner_carrier_id", _("carrier")),
-                ):
-                    if (
-                        order[fieldname]
-                        and picking.sale_id[fieldname]
-                        and order[fieldname] != picking.sale_id[fieldname]
-                    ):
-                        raise UserError(
-                            _("Selected Sale Orders %s has different %s")
-                            % condition_help
-                        )
-            if not vals["partner_id"]:
-                vals["partner_id"] = partner.id
-        for picking in all_pickings:
-            vals = self.get_delivery_value(
-                vals, picking, "ddt_type_id", defaults=defaults
-            )
-        ddt_type = None
-        if not vals.get("ddt_type_id"):
-            ddt_type = self.env["stock.ddt.type"].search([], limit=1)
-            if ddt_type:
-                vals["ddt_type_id"] = ddt_type[0].id
-        for picking in all_pickings:
-            for field, _field_help in (
-                ("carrier_id", _("delivery method")),
-                ("partner_carrier_id", _("carrier")),
-                ("show_price", _("show price")),
-                ("note", _("note")),
-                ("carriage_condition_id", _("carriage condition")),
-                ("goods_description_id", _("goods description")),
-                ("transportation_reason_id", _("transportation reason")),
-                ("transportation_method_id", _("transportation method")),
-                ("pricelist_id", _("pricelist")),
-            ):
-                vals = self.get_delivery_value(
-                    vals,
-                    picking,
-                    field,
-                    defaults=defaults,
-                    partner=partner,
-                    order=order,
-                    ddt_type=ddt_type,
-                )
-            vals = self.sum_delivery_value(vals, picking, "parcels")
-            vals = self.sum_delivery_value(vals, picking, "weight")
-            vals = self.sum_delivery_value(vals, picking, "gross_weight")
-            vals = self.sum_delivery_value(vals, picking, "volume")
-        if not vals.get("parcels"):
-            vals["parcels"] = 1
-        vals.update({"picking_ids": [(6, 0, [p.id for p in all_pickings])]})
-        return vals
     @api.multi
-    def action_put_in_pack(self, raise_any_done=None):
-        raise_any_done = True if raise_any_done is None else raise_any_done
-        if raise_any_done and any([x for x in self.picking_ids if x.state == "done"]):
-            raise UserError(
-                _("Impossible to put in pack a picking whose state is 'done'")
-            )
-        packages = self.env["stock.picking.package.preparation"]
+    def action_put_in_pack(self):
+        for record_picking in self.picking_ids:
+            if record_picking.state == "done":
+                raise UserError(
+                    _("Impossible to put in pack a picking whose state " "is 'done'")
+                )
         for package in self:
-            if package.state == "done":
-                continue
             if not package.line_ids:
                 raise UserError(
                     _("Impossible to put in pack a package without details")
                 )
             if package.ddt_type_id and not package.ddt_number:
                 package.ddt_number = package.ddt_type_id.sequence_id.next_by_id()
-            packages += package
-        return super(StockPickingPackagePreparation, packages).action_put_in_pack()
-    @api.multi
-    def action_cancel(self):
-        for ddt in self:
-            if ddt.company_id.keep_pick_state_from_ddt:
-                for picking in ddt.picking_ids:
-                    if not picking.backorder_id and picking.state == "done":
-                        picking.action_cancel()
-                try:
-                    self.mapped("line_ids").mapped("sale_line_id").mapped(
-                        "procurement_ids"
-                    ).filtered(
-                        lambda picking: picking.state not in ("cancel", "draft", "done")
-                    ).cancel()
-                except BaseException:
-                    pass
-        return super(StockPickingPackagePreparation, self).action_cancel()
-    @api.multi
-    def set_draft(self):
-        """Action from done to draft
-        Warning: it is differento from action_draft which acts from cancel to draft"""
-        invoiced = bool(self.invoice_id)
-        picking_ids = []
-        for line in self.line_ids:
-            if line.invoice_line_id:
-                invoiced = True
-                break
-            if line.move_id.picking_id not in picking_ids:
-                picking_ids.append(line.move_id.picking_id)
-        if invoiced:
-            raise UserError(_("Impossible to set draft document when invoiced!"))
-        self.write({"state": "draft", "date_done": False})
-        return True
+        return super(StockPickingPackagePreparation, self).action_put_in_pack()
     @api.multi
     def set_done(self):
-        for ddt in self:
-            for field in (
-                "carriage_condition_id",
-                "goods_description_id",
-                "transportation_reason_id",
-                "transportation_method_id",
-            ):
-                if not ddt[field]:
-                    raise UserError(
-                        _("Required value for %s")
-                        % _(self.fields_get()[field]["string"])
-                    )
-            for picking in ddt.picking_ids:
-                if picking.state == "done":
-                    continue
-                if picking.state in (
-                    "draft",
-                    "waiting",
-                    "partially_available",
-                    "confirmed",
-                ):
-                    picking.action_assign()
-                if picking.state != "assigned":
-                    raise UserError(
-                        _(
-                            "Could not reserve all requested products. "
-                            "Please use the 'Mark as Todo' button "
-                            "to handle the reservation manually."
-                        )
-                    )
-                for pack in picking.pack_operation_ids:
-                    if pack.product_qty > 0:
-                        pack.write({"qty_done": pack.product_qty})
-                    else:
-                        pack.unlink()
-            for picking in ddt.picking_ids:
-                if picking.state != "done":
-                    picking.do_new_transfer()
-            if any([x for x in ddt.picking_ids if x.state != "done"]):
+        for picking in self.picking_ids:
+            if picking.state != "done":
                 raise UserError(_("Not every picking is in done status"))
-            for package in ddt:
-                if not package.ddt_number:
-                    package.ddt_number = package.ddt_type_id.sequence_id.next_by_id()
-            ddt.write({"state": "done", "date_done": fields.Datetime.now()})
+        for package in self:
+            if not package.ddt_number:
+                package.ddt_number = package.ddt_type_id.sequence_id.next_by_id()
+        self.write({"state": "done", "date_done": fields.Datetime.now()})
         return True
     @api.multi
     @api.depends("name", "ddt_number", "partner_id.name", "date")
     def _compute_clean_display_name(self):
         for prep in self:
-            if prep.ddt_number:
-                if prep.name:
-                    name = "[%s] %s" % (prep.name, prep.ddt_number)
-                else:
-                    name = prep.ddt_number
-            elif prep.partner_id:
-                if prep.name:
-                    name = "%s - %s" % (prep.partner_id.name, prep.name)
-                else:
-                    name = "%s" % prep.partner_id.name
-            elif prep.name:
+            name = ""
+            if prep.name:
                 name = prep.name
-            else:
-                name = "%d" % prep.id
+            if prep.ddt_number and prep.name:
+                name = "[%s] %s" % (prep.name, prep.ddt_number)
+            if prep.ddt_number and not prep.name:
+                name = prep.ddt_number
+            if not name:
+                name = "%s - %s" % (prep.partner_id.name, prep.date)
             prep.display_name = name
     @api.multi
     @api.depends(
@@ -733,7 +213,7 @@
                         for quant in line.quant_ids:
                             if quant.qty >= 0:
                                 quants |= quant
-                weight = sum(ln.product_id.weight * ln.qty for ln in quants)
+                weight = sum(l.product_id.weight * l.qty for l in quants)
                 prep.net_weight = weight
                 prep.weight = weight
     def _get_sale_order_ref(self):
@@ -741,10 +221,11 @@
         It returns the first sale order of the ddt.
         """
         sale_order = False
-        for line in self.line_ids:
-            if line.sale_line_id:
-                sale_order = line.sale_line_id.order_id
-                break
+        for picking in self.picking_ids:
+            for sm in picking.move_lines:
+                if sm.procurement_id and sm.procurement_id.sale_line_id:
+                    sale_order = sm.procurement_id.sale_line_id.order_id
+                    return sale_order
         return sale_order
     @api.multi
     def _prepare_invoice_description(self):
@@ -770,15 +251,15 @@
         Prepare the dict of values to create the new invoice for a sales order.
         This method may be
         overridden to implement custom invoice generation (making sure to call
-        super(StockPickingPackagePreparation, self) to establish
+        super() to establish
         a clean extension chain).
         """
         self.ensure_one()
         order = self._get_sale_order_ref()
         if order:
-            invoice_vals = order._prepare_invoice()
+            res = order._prepare_invoice()
         else:
-            invoice_vals = {
+            res = {
                 "type": "out_invoice",
                 "partner_shipping_id": self.partner_id.address_get(["delivery"])[
                     "delivery"
@@ -818,80 +299,77 @@
             and order.fiscal_position_id.id
             or invoice_partner.property_account_position_id.id
         )
-        invoice_vals.update(
+        res.update(
             {
                 "name": invoice_description or "",
-                "date_invoice": self._context.get("invoice_date", False),
                 "origin": self.ddt_number,
-                "type": "out_invoice",
+                "date_invoice": self._context.get("invoice_date", False),
                 "account_id": (invoice_partner.property_account_receivable_id.id),
                 "partner_id": invoice_partner_id,
-                "partner_shipping_id": self.partner_id.id,
                 "journal_id": journal_id,
                 "currency_id": currency_id,
-                "payment_term_id": payment_term_id,
                 "fiscal_position_id": fiscal_position_id,
+                "payment_term_id": payment_term_id,
+            }
+        )
+        res.update(
+            {
                 "carriage_condition_id": self.carriage_condition_id.id,
                 "goods_description_id": self.goods_description_id.id,
                 "transportation_reason_id": self.transportation_reason_id.id,
                 "transportation_method_id": self.transportation_method_id.id,
-                "partner_carrier_id": self.partner_carrier_id.id,
                 "carrier_id": self.carrier_id.id,
-                "pricelist_id": (
-                    self.pricelist_id
-                    and self.pricelist_id.id
-                    or self._default_pricelist()
-                ),
                 "parcels": self.parcels,
                 "weight": self.weight,
                 "gross_weight": self.gross_weight,
                 "volume": self.volume,
-                "fiscal_document_type_id": self.env.ref(
-                    "l10n_it_ade.fatturapa_TD24"
-                ).id,
             }
         )
-        return invoice_vals
+        return res
+    @api.multi
+    def other_operations_on_ddt(self, invoice):
+        """Once invoices are created with stockable products, we add them
+        all the invoiceable services available in the SO related to the
+        DDTs linked to the invoice.
+        Override this method in order to execute other additional operation on
+        the invoices created from DDT.
+        """
+        precision = self.env["decimal.precision"].precision_get(
+            "Product Unit of Measure"
+        )
+        for ddt in self:
+            order_ids = ddt.line_ids.mapped("sale_line_id.order_id").filtered(
+                lambda o: not o.ddt_invoice_exclude
+            )
+            line_ids = order_ids.mapped("order_line").filtered(
+                lambda l: not float_is_zero(
+                    l.qty_to_invoice, precision_digits=precision
+                )
+                and l.product_id.type == "service"
+                and not l.product_id.ddt_invoice_exclude
+            )
+            for line in line_ids:
+                qty = line.qty_to_invoice
+                line.invoice_line_create(invoice.id, qty)
     @api.multi
     def action_invoice_create(self):
         """
         Create the invoice associated to the DDT.
         :returns: list of created invoices
         """
-        inv_model = self.env["account.invoice"]
+        inv_obj = self.env["account.invoice"]
         invoices = {}
         references = {}
-        seq_offset = 0
         for ddt in self:
-            if ddt.state != "done" and (
-                ddt.state != "in_pack"
-                or ddt.company_id.delivery_price_policy == "delivery"
-            ):
-                raise UserError(_("Delivery note %s is not done" % ddt.ddt_number))
-            elif ddt.invoice_id:
-                raise UserError(
-                    _("Delivery note %s is already invoiced" % ddt.ddt_number)
-                )
-            elif not ddt.to_be_invoiced:
-                raise UserError(
-                    _("Delivery note %s is not invoiceable" % ddt.ddt_number)
-                )
+            if not ddt.to_be_invoiced or ddt.invoice_id:
+                continue
             order = ddt._get_sale_order_ref()
-            invoiced_order_lines = []
-            orders = []
             if order:
                 group_method = order and order.ddt_invoicing_group or "shipping_partner"
                 group_partner_invoice_id = order.partner_invoice_id.id
                 group_currency_id = order.currency_id.id
             else:
-                if ddt.partner_shipping_id:
-                    group_method = (
-                        ddt.partner_shipping_id.commercial_partner_id.ddt_invoicing_group
-                    )
-                else:
-                    group_method = (
-                        ddt.partner_id.commercial_partner_id.ddt_invoicing_group
-                    )
+                group_method = ddt.partner_shipping_id.ddt_invoicing_group
                 group_partner_invoice_id = ddt.partner_id.id
                 group_currency_id = ddt.partner_id.currency_id.id
             if group_method == "billing_partner":
@@ -905,82 +383,30 @@
                 )
             else:
                 group_key = ddt.id
-            ddt_invoiced = True
-            prior_group_key = order
-            max_ddt_seq = 0
-            invoice = False
             for line in ddt.line_ids:
-                if not line.allow_invoice_line():
-                    ddt_invoiced = False
-                    continue
-                if group_method == "sale_order":
-                    if line.sale_line_id:
-                        group_key = line.sale_line_id.order_id
-                        prior_group_key = group_key
-                    else:
-                        group_key = prior_group_key
-                if line.sale_line_id:
-                    if line.sale_line_id.order_id not in orders:
-                        orders.append(line.sale_line_id.order_id)
-                    if line.sale_line_id not in invoiced_order_lines:
-                        invoiced_order_lines.append(line.sale_line_id)
                 if group_key not in invoices:
                     inv_data = ddt._prepare_invoice()
-                    invoice = inv_model.create(inv_data)
+                    invoice = inv_obj.create(inv_data)
                     references[invoice] = ddt
                     invoices[group_key] = invoice
-                    ddt.invoice_ids = [(4, invoice.id)]
+                    ddt.invoice_id = invoice.id
                 elif group_key in invoices:
                     vals = {}
                     origin = invoices[group_key].origin
-                    if (
-                        origin
-                        and ddt.ddt_number
-                        and ddt.ddt_number not in origin.split(", ")
-                    ):
+                    if origin and ddt.ddt_number not in origin.split(", "):
                         vals["origin"] = (
                             invoices[group_key].origin + ", " + ddt.ddt_number
                         )
                     invoices[group_key].write(vals)
                     ddt.invoice_id = invoices[group_key].id
-                    invoice = invoices[group_key]
-                line.invoice_line_create(
-                    invoices[group_key].id, line.product_uom_qty, offset=seq_offset
-                )
-                max_ddt_seq = max(max_ddt_seq, line.sequence)
-            if (
-                invoice
-                and invoice.company_id.delivery_price_policy == "delivery"
-                and ddt.delivery_price
-                and ddt.carrier_id
-            ):
-                invoice._create_delivery_line(ddt.carrier_id, ddt.delivery_price)
-            seq_offset += max_ddt_seq
-            if ddt_invoiced and invoice:
-                ddt.invoice_id = invoice.id
+                if line.allow_invoice_line():
+                    line.invoice_line_create(
+                        invoices[group_key].id, line.product_uom_qty
+                    )
             if references.get(invoices.get(group_key)):
                 if ddt not in references[invoices[group_key]]:
                     references[invoice] = references[invoice] | ddt
-            for order in orders:
-                for line in order.order_line:
-                    if line not in invoiced_order_lines and (
-                        not line.product_id
-                        or line.product_id.type == "service"
-                        and (
-                            not line.is_delivery
-                            or order.company_id.delivery_price_policy != "delivery"
-                        )
-                    ):
-                        line.invoice_line_create(
-                            invoices[group_key].id,
-                            line.qty_to_invoice,
-                        )
-                    elif (
-                        line not in invoiced_order_lines
-                        and line.is_delivery
-                        and line.qty_invoiced != line.product_uom_qty
-                    ):
-                        line.qty_invoiced = line.product_uom_qty
+            ddt.other_operations_on_ddt(invoice)
         if not invoices:
             raise UserError(_("There is no invoicable line."))
         for invoice in invoices.values():
@@ -1039,81 +465,12 @@
     def unlink(self):
         for ddt in self:
             if ddt.invoice_id:
-                raise UserError(_("Document %s has invoice linked" % ddt.ddt_number))
-            if ddt.state != "cancel":
                 raise UserError(
-                    _(
-                        "You can not delete document %s! "
-                        "Try to cancel it before." % ddt.ddt_number
-                    )
+                    _("Document {d} has invoice linked".format(d=ddt.ddt_number))
                 )
-            if ddt.ddt_number:
-                ddt.ddt_type_id.sequence_id.unnext_by_id(ddt.ddt_number)
         return super(StockPickingPackagePreparation, self).unlink()
-    @api.multi
-    def delivery_set(self):
-        for ddt in self:
-            if ddt.company_id.delivery_price_policy == "delivery":
-                if not ddt.pricelist_id:
-                    ddt.pricelist_id = self._default_pricelist()
-                carrier = ddt.carrier_id
-                if carrier:
-                    if ddt.state == "cancel":
-                        raise UserError(
-                            _(
-                                "The delivery note state cannot be cancel "
-                                "to update delivery price."
-                            )
-                        )
-                    if carrier.delivery_type in ["fixed", "base_on_rule"]:
-                        price_unit = ddt.get_price_from_picking()
-                        if (
-                            ddt.company_id.currency_id.id
-                            != ddt.pricelist_id.currency_id.id
-                        ):
-                            price_unit = ddt.company_id.currency_id.with_context(
-                                date=ddt.date
-                            ).compute(price_unit, ddt.pricelist_id.currency_id)
-                    ddt.delivery_price = price_unit * (
-                        1.0 + (float(self.carrier_id.margin) / 100.0)
-                    )
-                else:
-                    raise UserError(_("No carrier set for this delivery note."))
-        return True
-    def get_price_from_picking(self):
-        return self.carrier_id.get_price_from_picking(
-            self.amount_untaxed, self.weight_manual, self.volume, self.parcels
-        )
 class StockPickingPackagePreparationLine(models.Model):
     _inherit = "stock.picking.package.preparation.line"
-    _order = "partner_id, package_preparation_id, sequence, id"
-    @api.depends("product_uom_qty", "discount", "price_unit", "tax_ids")
-    def _compute_amount(self):
-        """
-        Compute the amounts of the line.
-        """
-        for line in self:
-            price = line.price_unit * (1 - (line.discount or 0.0) / 100.0)
-            taxes = line.tax_ids.compute_all(
-                price,
-                line.currency_id,
-                line.product_uom_qty,
-                product=line.product_id,
-                partner=line.sale_id.partner_shipping_id,
-            )
-            line.update(
-                {
-                    "price_tax": taxes["total_included"] - taxes["total_excluded"],
-                    "price_total": taxes["total_included"],
-                    "price_subtotal": taxes["total_excluded"],
-                }
-            )
-    sale_id = fields.Many2one(
-        related="move_id.procurement_id.sale_line_id.order_id",
-        string="Sale order",
-        store=True,
-        readonly=True,
-    )
     sale_line_id = fields.Many2one(
         related="move_id.procurement_id.sale_line_id",
         string="Sale order line",
@@ -1127,49 +484,6 @@
     discount = fields.Float(
         string="Discount (%)", digits=dp.get_precision("Discount"), default=0.0
     )
-    ddt_id = fields.Many2one("stock.picking.package.preparation", string="Deprecated")
-    ddt_number = fields.Char(
-        related="package_preparation_id.ddt_number",
-        string="Ddt number",
-        store=True,
-        readonly=True,
-    )
-    currency_id = fields.Many2one(
-        related="move_id.procurement_id.sale_line_id.order_id.currency_id",
-        string="Currency",
-        store=True,
-        readonly=True,
-    )
-    price_subtotal = fields.Monetary(
-        compute="_compute_amount", string="Subtotal", readonly=True, store=True
-    )
-    price_tax = fields.Monetary(
-        compute="_compute_amount", string="Taxes", readonly=True, store=True
-    )
-    price_total = fields.Monetary(
-        compute="_compute_amount", string="Total", readonly=True, store=True
-    )
-    weight = fields.Float(string="Line Weight")
-    invoice_line_id = fields.Many2one(
-        "account.invoice.line", string="Invoice line", readonly=True, copy=False
-    )
-    invoice_number = fields.Char(
-        related="invoice_line_id.invoice_id.number",
-        string="Invoice",
-        readonly=True,
-        copy=False,
-    )
-    partner_id = fields.Many2one(
-        "res.partner",
-        string="Partner",
-        related="package_preparation_id.partner_id",
-        store=True,
-        readonly=True,
-        related_sudo=False,
-    )
-    date = fields.Datetime(
-        related="package_preparation_id.date", string="Date", store=True, readonly=True
-    )
     @api.onchange("product_id")
     def _onchange_product_id(self):
         super(StockPickingPackagePreparationLine, self)._onchange_product_id()
@@ -1240,7 +554,6 @@
             sale_line = False
             if line["move_id"]:
                 move = self.env["stock.move"].browse(line["move_id"])
-                line["weight"] = move.weight
                 sale_line = move.procurement_id.sale_line_id or False
             if sale_line:
                 line["price_unit"] = sale_line.price_unit or 0
@@ -1248,7 +561,7 @@
                 line["tax_ids"] = [(6, 0, [x.id]) for x in sale_line.tax_id]
         return lines
     @api.multi
-    def _prepare_invoice_line(self, qty, invoice_id=None, offset=None):
+    def _prepare_invoice_line(self, qty, invoice_id=None):
         """
         Prepare the dict of values to create the new invoice line for a
         ddt line.
@@ -1256,7 +569,6 @@
         :param invoice_id: possible existing invoice
         """
         self.ensure_one()
-        offset = offset or 0
         res = {}
         if (
             self.sale_line_id.product_id.property_account_income_id
@@ -1303,7 +615,7 @@
             {
                 "ddt_line_id": self.id,
                 "name": self.name,
-                "sequence": self.sequence + offset,
+                "sequence": self.sequence,
                 "origin": self.package_preparation_id.name or "",
                 "price_unit": self.price_unit,
                 "quantity": qty,
@@ -1311,36 +623,27 @@
                 "uom_id": self.product_uom_id.id,
                 "product_id": self.product_id.id or False,
                 "invoice_line_tax_ids": [(6, 0, self.tax_ids.ids)],
-                "weight": self.weight,
-                "is_delivery": (
-                    self.sale_line_id.is_delivery if self.sale_line_id else False
-                ),
             }
         )
         return res
     @api.multi
-    def invoice_line_create(self, invoice_id, qty, offset=None):
+    def invoice_line_create(self, invoice_id, qty):
         """
         :param invoice_id: integer
         :param qty: float quantity to invoice
         """
-        offset = offset or 0
+        precision = self.env["decimal.precision"].precision_get(
+            "Product Unit of Measure"
+        )
         for line in self:
-            vals = line._prepare_invoice_line(qty=qty, invoice_id=invoice_id)
-            vals.update(
-                {
-                    "invoice_id": invoice_id,
-                    "sequence": vals.get("sequence", 16) + offset,
-                }
-            )
-            if line.sale_line_id:
-                vals.update({"sale_line_ids": [(6, 0, [line.sale_line_id.id])]})
-            line_inv = (
-                self.env["account.invoice.line"]
-                .with_context(skip_update_line_ids=True)
-                .create(vals)
-            )
-            line.invoice_line_id = line_inv.id
+            if not float_is_zero(qty, precision_digits=precision):
+                vals = line._prepare_invoice_line(qty=qty, invoice_id=invoice_id)
+                vals.update({"invoice_id": invoice_id})
+                if line.sale_line_id:
+                    vals.update({"sale_line_ids": [(6, 0, [line.sale_line_id.id])]})
+                self.env["account.invoice.line"].with_context(
+                    skip_update_line_ids=True
+                ).create(vals)
     def quantity_by_lot(self):
         res = {}
         for quant in self.move_id.quant_ids:
@@ -1362,58 +665,4 @@
         It can be inherited for different purposes, e.g. for proper invoicing
         of kit."""
         self.ensure_one()
-        return not self.invoice_line_id
-    @api.multi
-    def action_line_invoice_create(self):
-        """
-        Create the invoice selected by end-user.
-        :returns: list of created invoices
-        """
-        inv_model = self.env["account.invoice"]
-        invoice = False
-        ddt_line_list = []
-        ddt_list = []
-        partner_id = False
-        reference = False
-        for line in self:
-            if not line.allow_invoice_line():
-                continue
-            if not partner_id:
-                partner_id = line.package_preparation_id.partner_id
-            if line.package_preparation_id.partner_id != partner_id:
-                raise UserError(_("Too many partners."))
-            if not invoice:
-                inv_data = line.package_preparation_id._prepare_invoice()
-                invoice = inv_model.create(inv_data)
-            line.invoice_line_create(invoice.id, line.product_uom_qty)
-            if line.package_preparation_id not in ddt_list:
-                ddt_list.append(line.package_preparation_id)
-            ddt_line_list.append(line.id)
-        for ddt in ddt_list:
-            ddt_invoiced = True
-            reference = ddt
-            for line in ddt.line_ids:
-                if line.id not in ddt_line_list and not line.invoice_line_id:
-                    ddt_invoiced = False
-                    break
-            if ddt_invoiced:
-                ddt.invoice_id = invoice.id
-        if not invoice:
-            raise UserError(_("There is no invoicable line."))
-        if not invoice.name:
-            invoice.write({"name": invoice.origin})
-        if not invoice.invoice_line_ids:
-            raise UserError(_("There is no invoicable line."))
-        if invoice.amount_untaxed < 0:
-            invoice.type = "out_refund"
-            for line in invoice.invoice_line_ids:
-                line.quantity = -line.quantity
-        for line in invoice.invoice_line_ids:
-            line._set_additional_fields(invoice)
-        invoice.compute_taxes()
-        invoice.message_post_with_view(
-            "mail.message_origin_link",
-            values={"self": invoice, "origin": reference},
-            subtype_id=self.env.ref("mail.mt_note").id,
-        )
-        return [invoice.id]
+        return self.product_uom_qty > 0
```

### `l10n_it_ddt/tests/test_ddt.py`

```diff
--- A/l10n_it_ddt/tests/test_ddt.py
+++ B/l10n_it_ddt/tests/test_ddt.py
@@ -1,726 +1,487 @@
-from .testenv import MainTest as SingleTransactionCase
-from datetime import datetime
-import logging
-import os
-from time import sleep
-_logger = logging.getLogger(__name__)
-TEST_ACCOUNT_ACCOUNT = {
-    "external.1601": {
-        "code": "1601",
-        "reconcile": False,
-        "user_type_id": "account.data_account_type_current_assets",
-        "name": "IVA n/credito",
-    },
-    "external.2601": {
-        "code": "2601",
-        "reconcile": False,
-        "user_type_id": "account.data_account_type_current_liabilities",
-        "name": "IVA n/debito",
-    },
-    "external.3112": {
-        "code": "3112",
-        "name": "Ricavi da merci e servizi",
-        "user_type_id": "account.data_account_type_revenue",
-        "reconcile": False,
-    },
-    "external.4101": {
-        "code": "4101",
-        "name": "Acq. Merce",
-        "user_type_id": "account.data_account_type_direct_costs",
-        "reconcile": False,
-    },
-}
-TEST_ACCOUNT_TAX = {
-    "external.22v": {
-        "amount_type": "percent",
-        "account_id": "external.2601",
-        "name": "IVA 22% su vendite",
-        "refund_account_id": "external.2601",
-        "amount": 22,
-        "type_tax_use": "sale",
-        "price_include": False,
-        "description": "22v",
-    },
-}
-TEST_DELIVERY_CARRIER = {
-    "delivery.delivery_carrier": {
-        "name": "Consegna addebitata",
-        "goods_description_id": "l10n_it_ddt.goods_description_CAR",
-        "fixed_price": 4.9,
-        "free_if_more_than": True,
-        "amount": 50.0,
-    }
-}
-TEST_PRODUCT_TEMPLATE = {
-    "z0bug.product_template_1": {
-        "property_account_income_id": "external.3112",
-        "name": "Prodotto Alpha",
-        "weight": 0.1,
-        "type": "consu",
-        "standard_price": 0.42,
-        "uom_id": "product.product_uom_unit",
-        "lst_price": 0.84,
-        "default_code": "AA",
-        "property_account_expense_id": "external.4101",
-        "uom_po_id": "product.product_uom_unit",
-        "taxes_id": "external.22v",
-    },
-    "z0bug.product_template_2": {
-        "property_account_income_id": "external.3112",
-        "name": "Prodotto Beta",
-        "weight": 0.2,
-        "type": "consu",
-        "standard_price": 1.69,
-        "uom_id": "product.product_uom_unit",
-        "lst_price": 3.38,
-        "default_code": "BB",
-        "property_account_expense_id": "external.4101",
-        "uom_po_id": "product.product_uom_unit",
-        "taxes_id": "external.22v",
-    },
-    "z0bug.product_template_18": {
-        "property_account_income_id": "external.3112",
-        "name": "Prodotto Rho",
-        "weight": 0.06,
-        "type": "product",
-        "standard_price": 0.59,
-        "uom_id": "product.product_uom_unit",
-        "lst_price": 1.19,
-        "default_code": "WW",
-        "property_account_expense_id": "external.4101",
-        "uom_po_id": "product.product_uom_unit",
-        "taxes_id": "external.22v",
-    },
-}
-TEST_RES_PARTNER = {
-    "z0bug.res_partner_2": {
-        "street": "Via Dueville, 2",
-        "city": "S. Secondo Pinerolo",
-        "zip": "10060",
-        "country_id": "base.it",
-        "supplier": False,
-        "email": "agrolait2@libero.it",
-        "vat": "IT02345670018",
-        "website": "http://www.agrolait2.it/",
-        "transportation_method_id": "l10n_it_ddt.transportation_method_COR",
-        "phone": "+39 0121555123",
-        "customer": True,
-        "name": "Latte Beta Due s.n.c.",
-        "is_company": True,
-        "carriage_condition_id": "l10n_it_ddt.carriage_condition_PAF",
-        "state_id": "base.state_it_to",
-        "goods_description_id": "l10n_it_ddt.goods_description_SFU",
-    },
-    "z0bug.res_partner_13": {
-        "street": "Christophstraße 13",
-        "city": "Määnz",
-        "zip": "55113",
-        "country_id": "base.de",
-        "supplier": False,
-        "vat": "DE812526315",
-        "lang": "en_US",
-        "transportation_method_id": "l10n_it_ddt.transportation_method_COR",
-        "customer": True,
-        "name": "Axilor GmbH",
-        "is_company": True,
-        "carriage_condition_id": "l10n_it_ddt.carriage_condition_PAF",
-        "goods_description_id": "l10n_it_ddt.goods_description_CAR",
-        "delivery_carrier_note": "Ma-Ve 09:00-13:00 14:30-18:30",
-    },
-}
-TEST_STOCK_DDT_TYPE = {
-    "l10n_it_ddt.ddt_type_ddt": {
-        "default_transportation_reason_id": "l10n_it_ddt.transportation_reason_VEN"
-    }
-}
-TEST_SALE_ORDER = {
-    "z0bug.sale_order_Z0_2": {
-        "origin": "Test2",
-        "client_order_ref": "220123",
-        "date_order": "####-##-<#",
-        "partner_id": "z0bug.res_partner_2",
-        "ddt_type_id": "l10n_it_ddt.ddt_type_ddt",
-        "carrier_id": "delivery.delivery_carrier",
-    },
-    "z0bug.sale_order_Z0_4": {
-        "origin": "Test4",
-        "client_order_ref": "IT/23/004",
-        "date_order": "####-##-##",
-        "partner_id": "z0bug.res_partner_2",
-        "ddt_type_id": "l10n_it_ddt.ddt_type_ddt",
-        "carrier_id": "delivery.normal_delivery_carrier",
-    },
-    "z0bug.sale_order_Z0_5": {
-        "origin": "Test5",
-        "client_order_ref": "XX/25/004",
-        "date_order": "####-##-##",
-        "partner_id": "z0bug.res_partner_13",
-        "ddt_type_id": "l10n_it_ddt.ddt_type_ddt",
-        "carrier_id": "delivery.normal_delivery_carrier",
-        "note": "Shipping by train",
-    },
-}
-TEST_SALE_ORDER_LINE = {
-    "z0bug.sale_order_Z0_2_1": {
-        "sequence": 1,
-        "product_id": "z0bug.product_product_1",
-        "weight": 9.9,
-        "order_id": "z0bug.sale_order_Z0_2",
-        "price_unit": 0.42,
-        "product_uom_qty": 100,
-        "product_uom": "product.product_uom_unit",
-        "tax_id": "external.22v",
-        "name": "Prodotto Alpha",
-    },
-    "z0bug.sale_order_Z0_2_2": {
-        "sequence": 2,
-        "product_id": "z0bug.product_product_2",
-        "weight": 2,
-        "order_id": "z0bug.sale_order_Z0_2",
-        "price_unit": 1.69,
-        "product_uom_qty": 10,
-        "product_uom": "product.product_uom_unit",
-        "tax_id": "external.22v",
-        "name": "Prodotto Beta",
-    },
-    "z0bug.sale_order_Z0_4_1": {
-        "sequence": 1,
-        "product_id": "z0bug.product_product_18",
-        "order_id": "z0bug.sale_order_Z0_4",
-        "price_unit": 1.09,
-        "product_uom_qty": 250,
-        "tax_id": "external.22v",
-        "name": "Prodotto Rho",
-    },
-    "z0bug.sale_order_Z0_5_1": {
-        "sequence": 1,
-        "product_id": "z0bug.product_product_2",
-        "weight": 2,
-        "order_id": "z0bug.sale_order_Z0_5",
-        "price_unit": 1.69,
-        "product_uom_qty": 100,
-        "product_uom": "product.product_uom_unit",
-        "tax_id": "external.22v",
-        "name": "Prodotto Beta",
-    },
-}
-TEST_STOCK_INVENTORY = {
-    "z0bug.inventory_1": {
-        "date": "####-##-<#",
-        "name": "Test Inventory",
-        "filter": "none",
-        "location_id": "stock.stock_location_stock",
-    }
-}
-TEST_STOCK_INVENTORY_LINE = {
-    "z0bug.inventory_1_WW": {
-        "inventory_id": "z0bug.inventory_18",
-        "location_id": "stock.stock_location_stock",
-        "product_id": "z0bug.product_product_18",
-        "product_qty": 250.0,
-        "product_uom_id": "product.product_uom_unit",
-    }
-}
-TEST_SETUP_LIST = [
-    "account.account",
-    "account.tax",
-    "delivery.carrier",
-    "product.template",
-    "stock.ddt.type",
-    "res.partner",
-]
-class TestDdt(SingleTransactionCase):
-    def setUp(self):
-        super(TestDdt, self).setUp()
-        self.debug_level = 0
-        data = {"TEST_SETUP_LIST": TEST_SETUP_LIST}
-        for resource in TEST_SETUP_LIST:
-            item = "TEST_%s" % resource.upper().replace(".", "_")
-            data[item] = globals()[item]
-        self.declare_all_data(data)
-        data = {
-            "TEST_SETUP_LIST": ["sale.order", "sale.order.line"],
-            "TEST_SALE_ORDER": TEST_SALE_ORDER,
-            "TEST_SALE_ORDER_LINE": TEST_SALE_ORDER_LINE,
+from odoo.exceptions import Warning as UserError
+from odoo.tests.common import TransactionCase
+class TestDdt(TransactionCase):
+    def _get_picking_vals(self):
+        return {
+            "partner_id": self.partner.id,
+            "picking_type_id": self.env.ref("stock.picking_type_out").id,
+            "location_id": self.src_location.id,
+            "location_dest_id": self.dest_location.id,
         }
-        self.declare_all_data(data, group="order")
-        self.setup_env()
-        self.resource_make(
-            "product.template",
-            "delivery.delivery_carrier_product_template",
+    def _create_picking(self):
+        return self.env["stock.picking"].create(self._get_picking_vals())
+    def _create_move(self, picking, product, quantity=1.0):
+        return self.env["stock.move"].create(
             {
-                "property_account_income_id": "external.3112",
-                "taxes_id": "external.22v",
-            },
-        )
-        self.setup_inventory()
-    def tearDown(self):
-        super(TestDdt, self).tearDown()
-        if os.environ.get("ODOO_COMMIT_TEST", ""):
-            self.env.cr.commit()
-            _logger.info("✨ Test data committed")
-    def setup_inventory(self):
-        inventory_model = self.env["stock.inventory"]
-        inventory_line_model = self.env["stock.inventory.line"]
-        location = self.env.ref("stock.stock_location_stock")
-        vals = {
-            "date": datetime.today().strftime("%Y-%m-%d"),
-            "name": "Test Inventory",
-            "filter": "none",
-            "location_id": location.id,
-        }
-        inventory = inventory_model.create(vals)
-        for xref in TEST_PRODUCT_TEMPLATE:
-            xref = xref.replace("template", "product")
-            product = self.env.ref(xref)
-            if product.type != "product":
-                continue
-            vals = {
-                "inventory_id": inventory.id,
-                "location_id": location.id,
+                "name": "/",
+                "picking_id": picking.id,
                 "product_id": product.id,
-                "product_qty": 250.0,
-                "product_uom_id": product.uom_id.id,
+                "product_uom_qty": quantity,
+                "product_uom": product.uom_id.id,
+                "location_id": self.src_location.id,
+                "location_dest_id": self.dest_location.id,
+                "partner_id": self.partner.id,
             }
-            inventory_line_model.create(vals)
-        inventory.action_done()
-        self.default_company().keep_pick_state_from_ddt = True
-        self.default_company().delivery_price_policy = "order"
-    def _create_sale_order(self, xref):
-        model = "sale.order"
-        _logger.info("🎺 Testing %s[%s]" % (model, xref))
-        order = self.resource_make(model, xref, group="order")
-        for line in order.order_line:
-            line._compute_weight()
-        saved_partner = order.partner_id
-        if order.origin == "Test2":
-            self.assertEqual(
-                order.carrier_id,
-                self.env.ref("delivery.delivery_carrier"),
-                msg="Invalid order delivery carrier %s!" % order.carrier_id,
-            )
-            self.assertEqual(
-                order.transportation_method_id,
-                self.env.ref("l10n_it_ddt.transportation_method_COR"),
-                msg="Invalid order transportation method %s!"
-                % order.transportation_method_id,
-            )
-            self.assertEqual(
-                order.carriage_condition_id,
-                self.env.ref("l10n_it_ddt.carriage_condition_PAF"),
-                msg="Invalid order carriage condition %s!"
-                % order.carriage_condition_id,
-            )
-            self.assertEqual(
-                order.goods_description_id,
-                self.env.ref("l10n_it_ddt.goods_description_CAR"),
-                msg="Invalid order goods description %s!" % order.goods_description_id,
-            )
-        else:
-            self.assertEqual(
-                order.carrier_id,
-                self.env.ref("delivery.normal_delivery_carrier"),
-                msg="Invalid order delivery carrier %s!" % order.carrier_id,
-            )
-            self.assertEqual(
-                order.transportation_method_id,
-                self.env.ref("l10n_it_ddt.transportation_method_COR"),
-                msg="Invalid order transportation method %s!"
-                % order.transportation_method_id,
-            )
-            self.assertEqual(
-                order.carriage_condition_id,
-                self.env.ref("l10n_it_ddt.carriage_condition_PAF"),
-                msg="Invalid order carriage condition %s!"
-                % order.carriage_condition_id,
-            )
-            if order.origin == "Test5":
-                self.assertEqual(
-                    order.goods_description_id,
-                    self.env.ref("l10n_it_ddt.goods_description_CAR"),
-                    msg="Invalid order goods description %s!"
-                    % order.goods_description_id,
-                )
-            else:
-                self.assertEqual(
-                    order.goods_description_id,
-                    self.env.ref("l10n_it_ddt.goods_description_SFU"),
-                    msg="Invalid order goods description %s!"
-                    % order.goods_description_id,
-                )
-        self.resource_edit(
-            order,
-            web_changes=[
-                ("partner_id", self.resource_browse("z0bug.res_partner_13").id),
-                ("partner_id", saved_partner.id),
-                ("carrier_id", self.env.ref("delivery.normal_delivery_carrier").id),
-            ],
-            actions=["delivery_set", "action_confirm"],
-        )
-        self.assertEqual(
-            order.state, "sale", msg="Invalid order state %s!" % order.state
-        )
-        self.assertEqual(order.delivery_price, 10.0, msg="Wrong delivery price")
-        found = False
-        for line in order.order_line:
-            if line.is_delivery:
-                self.assertEqual(
-                    line.price_subtotal, 10.0, msg="Wrong delivery price in line"
-                )
-                found = True
-        self.assertTrue(found, msg="No delivery line found")
-        return order
-    def _remove_invoice(self, invoice, ddts, orders):
-        invoice.action_invoice_cancel()
-        invoice.unlink()
-        sleep(0.5)
-        ddts = ddts if isinstance(ddts, (list, tuple)) else [ddts]
-        for ddt in ddts:
-            self.assertFalse(ddt.invoice_id, msg="DdT still set to invoiced!")
-            self.assertFalse(ddt.invoice_ids, msg="DdT still set to invoiced!")
-        for order in orders:
-            self.assertEqual(
-                order.invoice_status,
-                "to invoice",
-                msg="Sale order %s still set to invoiced!" % order.name,
-            )
-    def _remove_ddt(self, ddts, orders):
-        ddts = ddts if isinstance(ddts, (list, tuple)) else [ddts]
-        ddt_ids = []
-        for ddt in ddts:
-            ddt.set_draft()
-            ddt.action_cancel()
-            ddt_ids.append(ddt.id)
-        for order in orders:
-            order.action_cancel()
-        sleep(0.5)
-        self.assertFalse(
-            self.env["stock.picking.package.preparation"].search(
-                [("id", "in", ddt_ids)]
-            )
-        )
-        for order in orders:
-            self.assertFalse(
-                order.ddt_ids,
-                msg="Delivery Note still linked to Sale Order %s!" % order.name,
-            )
-            order.action_draft()
-            order.action_confirm()
-    def _set_ddt_done(self, ddts):
-        ddts = ddts if isinstance(ddts, (list, tuple)) else [ddts]
-        for ddt in ddts:
-            ddt.button_dummy()
-            ddt.set_done()
-            self.assertEqual(ddt.state, "done", msg="Invalid DdT state %s!" % ddt.state)
-            for picking in ddt.picking_ids:
-                self.assertEqual(
-                    picking.state,
-                    "done",
-                    msg="Invalid picking state %s!" % picking.state,
-                )
-    def _create_ddt_from_1_order(self, order, goods_description=None):
-        _logger.info("🎺 Creating DdT from order %s" % (order.name))
-        act_windows = self.resource_edit(
-            resource=[order],
-            actions="l10n_it_ddt.action_create_ddt",
-        )
-        self.wizard(
-            act_windows=act_windows,
-            records=order,
-            button_name="create_ddt",
-        )
-        self.assertTrue(order.ddt_ids, msg="No Delivery Note found!")
-        ddt = order.ddt_ids[0]
-        self.assertEqual(ddt.state, "draft", msg="Invalid DdT state %s!" % ddt.state)
-        self.assertEqual(
-            order.picking_ids,
-            ddt.picking_ids,
-            msg="Order picking different from DdT picking",
-        )
-        goods_description = goods_description or self.env.ref(
-            "l10n_it_ddt.goods_description_CAR"
-        )
-        self.assertEqual(
-            ddt.goods_description_id,
-            goods_description,
-            msg="Invalid order goods description %s!" % ddt.goods_description_id,
-        )
-        self.assertEqual(
-            order.carrier_id,
-            ddt.carrier_id,
-            msg="Order delivery method different from DdT picking",
-        )
-        self.assertEqual(
-            order.ddt_type_id,
-            ddt.ddt_type_id,
-            msg="Order DdT type different from DdT picking",
-        )
-        self.assertEqual(
-            ddt.delivery_price,
-            10.0,
-            msg="Wrong delivery price",
-        )
-        if order.note:
-            notes = order.note + "\n" + (order.partner_id.delivery_carrier_note or "")
-        else:
-            notes = order.partner_id.delivery_carrier_note or ""
-        if not notes:
-            notes = False
-        self.assertEqual(
-            notes,
-            ddt.note,
-            msg="Wrong note on DdT",
-        )
-        self.resource_edit(order, actions="action_view_ddt")
-        return ddt
-    def _add_picking_to_ddt(self, ddt, order):
-        _logger.info("🎺 Adding picking to DdT")
-        picking = order.picking_ids[0]
-        picking.add_to_ddt(ddt)
-        self.assertEqual(
-            len(ddt.picking_ids), 2, msg="Ddt %s is not linked to 2 picking!" % ddt.name
         )
-    def _create_ddt_from_more_orders(self, orders, old_ddt_number):
-        _logger.info("🎺 Creating ddt from more orders")
-        orders.action_create_ddt()
-        for order in orders:
-            self.assertTrue(order.ddt_ids, msg="No Delivery Note found!")
-        ddt = orders[0].ddt_ids[0]
-        self.assertEqual(
-            ddt.transportation_reason_id.id,
-            self.env.ref("l10n_it_ddt.transportation_reason_VEN").id,
-            msg="Invalid DdT transportation reason %s!" % ddt.transportation_reason_id,
+    def _create_line(self, preparation, product=None, quantity=0):
+        return self.env["stock.picking.package.preparation.line"].create(
+            {
+                "name": "test",
+                "product_id": product and product.id or False,
+                "product_uom_qty": quantity,
+                "product_uom": product and product.uom_id.id or False,
+                "package_preparation_id": preparation.id,
+            }
         )
-        self.assertEqual(
-            ddt.delivery_price,
-            10.0,
-            msg="Wrong delivery price",
+    def _create_ddt(self, pickings=None):
+        values = {
+            "partner_id": self.partner.id,
+            "partner_shipping_id": self.partner.id,
+            "ddt_type_id": self.env.ref("l10n_it_ddt.ddt_type_ddt").id,
+            "carriage_condition_id": self.carriage_condition_PF.id,
+            "goods_description_id": self.goods_description_CAR.id,
+            "transportation_reason_id": self.transportation_reason_VEN.id,
+            "transportation_method_id": self.transportation_method_DES.id,
+        }
+        if pickings:
+            values.update(
+                {
+                    "picking_ids": [(6, 0, pickings.ids)],
+                }
+            )
+        return self.ddt_model.create(values)
+    def _create_sale_order(self):
+        order = self.env["sale.order"].create(
+            {
+                "partner_id": self.partner.id,
+            }
         )
-        self._set_ddt_done(ddt)
-        self.assertEqual(
-            ddt.ddt_number, old_ddt_number, msg="Invalid DdT number change!"
+        order.onchange_partner_id()
+        order._convert_to_write(order._cache)
+        order.write(
+            {
+                "carriage_condition_id": self.carriage_condition_PF.id,
+                "goods_description_id": self.goods_description_CAR.id,
+                "transportation_reason_id": self.transportation_reason_VEN.id,
+                "transportation_method_id": self.transportation_method_DES.id,
+            }
         )
-        return ddt
-    def _check_for_invoice(self, invoice, count_delivery=1, policy="order"):
-        self.assertEqual("TD24", invoice.fiscal_document_type_id.code)
-        if policy == "order":
-            self.assertEqual(
-                invoice.delivery_price,
-                0.0,
-                msg="Wrong delivery price",
-            )
-        delivery_line_ctr = 0
-        for line in invoice.invoice_line_ids:
-            if line.is_delivery:
-                delivery_line_ctr += 1
-        self.assertEqual(
-            count_delivery, delivery_line_ctr, msg="Wrong # of delivery lines!"
+        return order
+    def _create_sale_order_line(self, order, product, quantity=1.0):
+        line = self.env["sale.order.line"].create(
+            {
+                "order_id": order.id,
+                "product_id": product.id,
+                "product_uom_qty": quantity,
+                "price_unit": 100,
+            }
         )
-    def _create_invoice_from_1_ddt(self, ddt, orders, count_delivery=1, policy="order"):
-        invoice_ids = ddt.action_invoice_create()
-        self.assertTrue(invoice_ids, msg="Cannot create invoice!")
-        self.assertTrue(ddt.invoice_id, msg="DdT not set to invoiced!")
-        for order in orders:
-            self.assertEqual(
-                order.invoice_status,
-                "invoiced",
-                msg="Sale order %s not set to invoiced!" % order.name,
-            )
-        invoice = self.env["account.invoice"].browse(invoice_ids[0])
-        self._check_for_invoice(invoice, count_delivery=count_delivery, policy=policy)
-        return invoice
-    def _create_invoice_from_ddts(self, ddts, orders, count_delivery=1, policy="order"):
-        invoice_ids = ddts.action_invoice_create()
-        self.assertTrue(invoice_ids, msg="Cannot create invoice!")
-        for ddt in ddts:
-            self.assertTrue(ddt.invoice_id, msg="DdT not set to invoiced!")
-        for order in orders:
-            self.assertEqual(
-                order.invoice_status,
-                "invoiced",
-                msg="Sale order %s not set to invoiced!" % order.name,
-            )
+        line.product_id_change()
+        line._convert_to_write(line._cache)
+        return line
+    def setUp(self):
+        super(TestDdt, self).setUp()
+        self.carriage_condition_PF = self.env.ref("l10n_it_ddt.carriage_condition_PF")
+        self.carriage_condition_PA = self.env.ref("l10n_it_ddt.carriage_condition_PA")
+        self.goods_description_CAR = self.env.ref("l10n_it_ddt.goods_description_CAR")
+        self.goods_description_BAN = self.env.ref("l10n_it_ddt.goods_description_BAN")
+        self.transportation_reason_VEN = self.env.ref(
+            "l10n_it_ddt.transportation_reason_VEN"
+        )
+        self.transportation_reason_VEN.to_be_invoiced = True
+        self.transportation_reason_VIS = self.env.ref(
+            "l10n_it_ddt.transportation_reason_VIS"
+        )
+        self.transportation_method_DES = self.env.ref(
+            "l10n_it_ddt.transportation_method_DES"
+        )
+        self.transportation_method_MIT = self.env.ref(
+            "l10n_it_ddt.transportation_method_MIT"
+        )
+        self.src_location = self.env.ref("stock.stock_location_stock")
+        self.dest_location = self.env.ref("stock.stock_location_customers")
+        self.partner = self.env.ref("base.res_partner_2")
+        self.partner2 = self.env.ref("base.res_partner_3")
+        self.product1 = self.env.ref("product.product_product_25")
+        self.product2 = self.env.ref("product.product_product_27")
+        self.product3 = self.env.ref("product.product_product_1")
+        self.ddt_model = self.env["stock.picking.package.preparation"]
+        self.picking = self._create_picking()
+        self.move = self._create_move(self.picking, self.product1)
+        self.ddt = self._create_ddt()
+    def test_create_ddt_from_picking(self):
+        self.picking1 = self._create_picking()
+        self._create_move(self.picking1, self.product1, quantity=2)
+        self.picking2 = self._create_picking()
+        self._create_move(self.picking2, self.product2, quantity=3)
+        wizard = (
+            self.env["ddt.from.pickings"]
+            .with_context({"active_ids": [self.picking1.id, self.picking2.id]})
+            .create({})
+        )
+        self.picking2.move_lines[0].partner_id = self.partner2.id
+        with self.assertRaises(UserError):
+            wizard.create_ddt()
+        self.picking2.move_lines[0].partner_id = self.partner.id
+        res = wizard.create_ddt()
+        ddt = self.ddt_model.browse(res["res_id"])
+        self.assertEqual(len(ddt.picking_ids), 2)
+        self.assertEqual(len(ddt.line_ids), 2)
+        self.assertTrue(self.picking1 | self.picking2 == ddt.picking_ids)
+        for line in ddt.line_ids:
+            if line.product_id == self.product1:
+                self.assertEqual(line.product_uom_qty, 2)
+            if line.product_id == self.product2:
+                self.assertEqual(line.product_uom_qty, 3)
+        self.picking3 = self._create_picking()
+        self._create_move(self.picking3, self.product1, quantity=1)
+        self._create_move(self.picking3, self.product2, quantity=2)
+        self.picking3.move_lines[0].partner_id = self.partner2.id
+        self.assertEqual(self.picking3.get_ddt_shipping_partner(), self.partner)
+        self.picking3.move_lines[1].partner_id = self.partner2.id
+        self.assertEqual(self.picking3.get_ddt_shipping_partner(), self.partner2)
+        with self.assertRaises(UserError):
+            wizard = (
+                self.env["add.pickings.to.ddt"]
+                .with_context({"active_ids": [self.picking3.id]})
+                .create({"ddt_id": ddt.id})
+            )
+            wizard.add_to_ddt()
+        self.picking3.move_lines[0].partner_id = self.partner.id
+        self.picking3.move_lines[1].partner_id = self.partner.id
+        wizard = (
+            self.env["add.pickings.to.ddt"]
+            .with_context({"active_ids": [self.picking3.id]})
+            .create({"ddt_id": ddt.id})
+        )
+        wizard.add_to_ddt()
+        with self.assertRaises(UserError):
+            wizard = (
+                self.env["add.pickings.to.ddt"]
+                .with_context({"active_ids": [self.picking3.id]})
+                .create({"ddt_id": ddt.id})
+            )
+            wizard.add_to_ddt()
+        self.assertEqual(len(ddt.picking_ids), 3)
+        self.assertEqual(len(ddt.line_ids), 4)
+        self.assertTrue(
+            self.picking1 | self.picking2 | self.picking3 == ddt.picking_ids
+        )
+        for line in ddt.line_ids:
+            if line.product_id == self.product1:
+                self.assertTrue(line.product_uom_qty in [1, 2])
+            if line.product_id == self.product2:
+                self.assertTrue(line.product_uom_qty in [2, 3])
+        ddt.on_change_partner()
+        self.assertFalse(ddt.carriage_condition_id)
+        self.picking3.unlink()
+        self.assertEqual(len(ddt.line_ids), 2)
+        invoice_wizard = (
+            self.env["ddt.create.invoice"]
+            .with_context({"active_ids": [ddt.id]})
+            .create({})
+        )
+        self.assertFalse(ddt.to_be_invoiced)
+        with self.assertRaises(UserError):
+            invoice_wizard.create_invoice()
+        ddt.transportation_reason_id = self.transportation_reason_VEN.id
+        self.assertTrue(ddt.to_be_invoiced)
+        action = invoice_wizard.create_invoice()
+        invoice_ids = action["domain"][0][2]
+        self.assertEqual(len(invoice_ids), 1)
         invoice = self.env["account.invoice"].browse(invoice_ids[0])
-        self._check_for_invoice(invoice, count_delivery=count_delivery, policy=policy)
-        return invoice
-    def _edit_ddt(self, ddt, actions=None):
-        ddt.set_draft()
-        saved_partner = ddt.partner_id
-        self.resource_edit(
-            ddt,
-            web_changes=[
-                ("partner_id", self.resource_browse("z0bug.res_partner_13").id),
-                ("partner_id", saved_partner.id),
-            ],
-            actions=actions,
-        )
-        self._set_ddt_done(ddt)
-    def _test_add_picking_to_ddt(self, orders, purge=None, policy="order"):
-        _logger.info("🎺 Creating DdT and then add picking to it")
-        count_delivery = 2 if policy != "delivery" else 1
-        ddt = old_ddt_number = None
-        for order in orders:
-            if not ddt:
-                ddt = self._create_ddt_from_1_order(order)
-            else:
-                self._add_picking_to_ddt(ddt, order)
-                self._set_ddt_done(ddt)
-                old_ddt_number = ddt.ddt_number
-        invoice = self._create_invoice_from_1_ddt(
-            ddt, orders, count_delivery=count_delivery, policy=policy
-        )
-        if purge:
-            self._remove_invoice(invoice, ddt, orders)
-            self._remove_ddt(ddt, orders)
-            invoice = None
-        return invoice, old_ddt_number
-    def _test_1_ddt_from_2_orders(
-        self, orders, old_ddt_number, purge=None, policy="order"
-    ):
-        _logger.info("🎺 Creating DdT from 2 orders")
-        ddt = self._create_ddt_from_more_orders(orders, old_ddt_number)
-        invoice = self._create_invoice_from_1_ddt(
-            ddt, orders, count_delivery=2 if policy == "order" else 1, policy=policy
-        )
-        if purge:
-            self._remove_invoice(invoice, ddt, orders)
-            self._remove_ddt(ddt, orders)
-            invoice = None
-        return invoice
-    def _test_2_ddts_1_invoice(self, orders, purge=None, policy="order"):
-        _logger.info("🎺 Creating invoice from 2 DdTs")
-        ddt1 = self._create_ddt_from_1_order(orders[0])
-        ddt2 = self._create_ddt_from_1_order(
-            orders[1],
-            goods_description=self.env.ref("l10n_it_ddt.goods_description_SFU"),
+        self.assertEqual(invoice.partner_id.id, self.partner.id)
+        self.assertEqual(len(invoice.invoice_line_ids), 2)
+        self.assertTrue(
+            self.product1.id
+            in [p.id for p in invoice.invoice_line_ids.mapped("product_id")]
+        )
+    def test_action_put_in_pack(self):
+        self.picking.action_confirm()
+        self.picking.action_assign()
+        self.assertTrue("Agrolait" in self.ddt.display_name)
+        self.ddt.picking_ids = [
+            (
+                6,
+                0,
+                [
+                    self.picking.id,
+                ],
+            )
+        ]
+        self.ddt.line_ids[0].name = "Changed for test"
+        self.ddt.action_put_in_pack()
+        self.assertEqual(self.ddt.line_ids[0].name, "Changed for test")
+        with self.assertRaises(UserError):
+            self.ddt.set_done()
+        for picking in self.ddt.picking_ids:
+            picking.do_transfer()
+        self.ddt.set_done()
+        self.assertTrue("DDT" in self.ddt.display_name)
+    def test_action_put_in_pack_done_pickings_error(self):
+        self.picking.action_confirm()
+        self.picking.action_assign()
+        self.ddt.picking_ids = [
+            (
+                6,
+                0,
+                [
+                    self.picking.id,
+                ],
+            )
+        ]
+        self.picking.action_done()
+        self.assertTrue(self.ddt.check_if_picking_done)
+        with self.assertRaises(UserError):
+            self.ddt.action_put_in_pack()
+    def test_action_put_in_pack_error(self):
+        self.picking.action_confirm()
+        self.picking.action_assign()
+        self.ddt.picking_ids = [
+            (
+                6,
+                0,
+                [
+                    self.picking.id,
+                ],
+            )
+        ]
+        self.ddt.line_ids.unlink()
+        with self.assertRaises(UserError):
+            self.ddt.action_put_in_pack()
+    def test_sale_order(self):
+        order1 = self._create_sale_order()
+        self._create_sale_order_line(order1, self.product1)
+        order1.parcels = 1
+        order1.action_confirm()
+        order2 = self._create_sale_order()
+        self._create_sale_order_line(order2, self.product1)
+        order2.parcels = 2
+        order2.action_confirm()
+        pickings = order1.picking_ids | order2.picking_ids
+        wizard = (
+            self.env["ddt.from.pickings"]
+            .with_context({"active_ids": [p.id for p in pickings]})
+            .create({})
+        )
+        with self.assertRaises(UserError):
+            wizard.create_ddt()
+        order2.parcels = 1
+        order2.carriage_condition_id = self.carriage_condition_PA.id
+        with self.assertRaises(UserError):
+            wizard.create_ddt()
+        order2.carriage_condition_id = self.carriage_condition_PF.id
+        order2.goods_description_id = self.goods_description_BAN.id
+        with self.assertRaises(UserError):
+            wizard.create_ddt()
+        order2.goods_description_id = self.goods_description_CAR.id
+        order2.transportation_reason_id = self.transportation_reason_VIS.id
+        with self.assertRaises(UserError):
+            wizard.create_ddt()
+        order2.transportation_reason_id = self.transportation_reason_VEN.id
+        order2.transportation_method_id = self.transportation_method_MIT.id
+        with self.assertRaises(UserError):
+            wizard.create_ddt()
+        order2.transportation_method_id = self.transportation_method_DES.id
+        res = wizard.create_ddt()
+        self.assertEqual(len(order1.ddt_ids), 1)
+        ddt = self.ddt_model.browse(res["res_id"])
+        action = order1.action_view_ddt()
+        self.assertFalse(action["domain"])
+        self.assertTrue(action["res_id"])
+        order3 = self._create_sale_order()
+        self._create_sale_order_line(order3, self.product1)
+        order3.action_confirm()
+        order3.carriage_condition_id = self.carriage_condition_PA.id
+        with self.assertRaises(UserError):
+            wizard = (
+                self.env["add.pickings.to.ddt"]
+                .with_context({"active_ids": [order3.picking_ids[0].id]})
+                .create({"ddt_id": ddt.id})
+            )
+            wizard.add_to_ddt()
+        order3.carriage_condition_id = self.carriage_condition_PF.id
+        order3.weight = 2
+        order3.gross_weight = 3
+        order3.goods_description_id = self.goods_description_BAN.id
+        with self.assertRaises(UserError):
+            wizard = (
+                self.env["add.pickings.to.ddt"]
+                .with_context({"active_ids": [order3.picking_ids[0].id]})
+                .create({"ddt_id": ddt.id})
+            )
+            wizard.add_to_ddt()
+        order3.goods_description_id = self.goods_description_CAR.id
+        order3.transportation_reason_id = self.transportation_reason_VIS.id
+        with self.assertRaises(UserError):
+            wizard = (
+                self.env["add.pickings.to.ddt"]
+                .with_context({"active_ids": [order3.picking_ids[0].id]})
+                .create({"ddt_id": ddt.id})
+            )
+            wizard.add_to_ddt()
+        order3.transportation_reason_id = self.transportation_reason_VEN.id
+        order3.transportation_method_id = self.transportation_method_MIT.id
+        with self.assertRaises(UserError):
+            wizard = (
+                self.env["add.pickings.to.ddt"]
+                .with_context({"active_ids": [order3.picking_ids[0].id]})
+                .create({"ddt_id": ddt.id})
+            )
+            wizard.add_to_ddt()
+        order3.transportation_method_id = self.transportation_method_DES.id
+        order3.picking_ids.action_confirm()
+        order3.picking_ids.action_assign()
+        for picking in order3.picking_ids:
+            picking.do_transfer()
+        wizard = (
+            self.env["sale.advance.payment.inv"]
+            .with_context({"active_ids": [order3.id]})
+            .create({})
+        )
+        wizard.create_invoices()
+        invoice = order3.invoice_ids[0]
+        self.assertEqual(
+            order3.carriage_condition_id.id, invoice.carriage_condition_id.id
+        )
+        self.assertEqual(order3.gross_weight, invoice.gross_weight)
+        self.assertEqual(order3.weight, invoice.weight)
+        invoice._onchange_partner_id()
+        self.assertFalse(invoice.carriage_condition_id)
+        order4 = self._create_sale_order()
+        self._create_sale_order_line(order4, self.product1)
+        order4.create_ddt = True
+        order4.action_confirm()
+        self.assertEqual(len(order4.ddt_ids), 1)
+        self.assertEqual(len(order4.ddt_ids.line_ids), 1)
+        order4.picking_ids[0].write(
+            {
+                "move_lines": [
+                    (
+                        0,
+                        0,
+                        {
+                            "name": "/",
+                            "product_id": self.product1.id,
+                            "product_uom_qty": 2,
+                            "product_uom": self.product1.uom_id.id,
+                            "location_id": self.src_location.id,
+                            "location_dest_id": self.dest_location.id,
+                        },
+                    )
+                ]
+            }
         )
-        self._edit_ddt(ddt1, actions="delivery_set")
-        self.assertEqual(
-            ddt1.delivery_price,
-            10.0,
-            msg="Wrong delivery price",
+        self.assertEqual(len(order4.ddt_ids.line_ids), 2)
+        vals = self._get_picking_vals()
+        vals["ddt_ids"] = [(4, ddt.id)]
+        vals["move_lines"] = [
+            (
+                0,
+                0,
+                {
+                    "name": "/",
+                    "product_id": self.product1.id,
+                    "product_uom_qty": 3,
+                    "product_uom": self.product1.uom_id.id,
+                    "location_id": self.src_location.id,
+                    "location_dest_id": self.dest_location.id,
+                },
+            )
+        ]
+        self.env["stock.picking"].create(vals)
+        self.assertEqual(len(order1.ddt_ids.line_ids), 3)
+        order5 = self._create_sale_order()
+        self._create_sale_order_line(order5, self.product1)
+        order5.create_ddt = True
+        order5.action_confirm()
+        ddt4 = order4.ddt_ids[0]
+        ddt5 = order5.ddt_ids[0]
+        ddt4.transportation_reason_id = self.transportation_reason_VEN.id
+        ddt5.transportation_reason_id = self.transportation_reason_VEN.id
+        self.assertTrue(ddt4.to_be_invoiced)
+        self.assertTrue(ddt5.to_be_invoiced)
+        invoice_wizard = (
+            self.env["ddt.create.invoice"]
+            .with_context({"active_ids": [ddt4.id, ddt5.id]})
+            .create({})
         )
-        self.assertEqual(
-            ddt2.delivery_price,
-            10.0,
-            msg="Wrong delivery price",
+        action = invoice_wizard.create_invoice()
+        invoice_ids = action["domain"][0][2]
+        invoice = self.env["account.invoice"].browse(invoice_ids[0])
+        self.assertEqual(len(order4.order_line.invoice_lines), 1)
+        self.assertEqual(len(order5.order_line.invoice_lines), 1)
+        self.assertEqual(order4.order_line.qty_invoiced, 1.0)
+        self.assertEqual(order5.order_line.qty_invoiced, 1.0)
+        self.assertEqual(len(invoice.invoice_line_ids), 3)
+        with self.assertRaises(UserError):
+            invoice_wizard.create_invoice()
+    def test_set_done(self):
+        picking1 = self._create_picking()
+        self._create_move(picking1, self.product1, quantity=2)
+        ddt = self._create_ddt(picking1)
+        picking1.do_transfer()
+        ddt.set_done()
+        self.assertTrue("DDT" in ddt.display_name)
+        self.assertEqual(ddt.weight, 0)
+        ddt.weight_manual = 10
+        self.assertEqual(ddt.weight, 10)
+    def test_partial_pick(self):
+        order1 = self._create_sale_order()
+        self._create_sale_order_line(order1, self.product1, quantity=2)
+        order1.action_confirm()
+        order1.picking_ids[0].action_assign()
+        order1.picking_ids[0].pack_operation_product_ids[0].qty_done = 1
+        wiz_id = order1.picking_ids[0].do_new_transfer()["res_id"]
+        wizard = self.env["stock.backorder.confirmation"].browse(wiz_id)
+        wizard.process()
+        self.assertEqual(len(order1.picking_ids), 2)
+        wizard = (
+            self.env["ddt.from.pickings"]
+            .with_context({"active_ids": [order1.picking_ids[0].id]})
+            .create({})
+        )
+        wizard.create_ddt()
+        wizard = (
+            self.env["ddt.from.pickings"]
+            .with_context({"active_ids": [order1.picking_ids[1].id]})
+            .create({})
+        )
+        wizard.create_ddt()
+        action = order1.action_view_ddt()
+        self.assertTrue(action["domain"])
+        self.assertFalse(action["res_id"])
+    def test_order_with_service(self):
+        order1 = self._create_sale_order()
+        self.product3.ddt_invoice_exclude = False
+        self.product3.invoice_policy = "order"
+        self._create_sale_order_line(order1, self.product1)
+        self._create_sale_order_line(order1, self.product3)
+        order1.create_ddt = True
+        order1.action_confirm()
+        ddt1 = order1.ddt_ids[0]
+        invoice_wizard = (
+            self.env["ddt.create.invoice"]
+            .with_context({"active_ids": [ddt1.id]})
+            .create({})
         )
-        self._set_ddt_done([ddt1, ddt2])
-        self.assertEqual(
-            ddt1.delivery_price,
-            10.0,
-            msg="Wrong delivery price",
+        action = invoice_wizard.create_invoice()
+        invoice_ids = action["domain"][0][2]
+        invoice = self.env["account.invoice"].browse(invoice_ids[0])
+        self.assertEqual(len(invoice.invoice_line_ids), 2)
+        order2 = self._create_sale_order()
+        self.product3.ddt_invoice_exclude = True
+        self._create_sale_order_line(order2, self.product1)
+        self._create_sale_order_line(order2, self.product3)
+        order2.create_ddt = True
+        order2.action_confirm()
+        ddt2 = order2.ddt_ids[0]
+        invoice_wizard = (
+            self.env["ddt.create.invoice"]
+            .with_context({"active_ids": [ddt2.id]})
+            .create({})
         )
-        self.assertEqual(
-            ddt2.delivery_price,
-            10.0,
-            msg="Wrong delivery price",
-        )
-        ddts = self.env["stock.picking.package.preparation"]
-        ddts += ddt1
-        ddts += ddt2
-        invoice = self._create_invoice_from_ddts(
-            ddts, orders, count_delivery=2, policy=policy
-        )
-        self.assertTrue(invoice, msg="Cannot create invoice!")
-        self.assertTrue(ddt1.invoice_id, msg="DdT not set to invoiced!")
-        self.assertTrue(ddt2.invoice_id, msg="DdT not set to invoiced!")
-        if policy == "delivery":
-            self.resource_edit(invoice, actions=["delivery_set", "save"])
-            self.assertTrue(invoice.delivery_price, msg="Wrong delivery price")
-        for order in orders:
-            self.assertEqual(
-                order.invoice_status,
-                "invoiced",
-                msg="Sale order %s not set to invoiced!" % order.name,
-            )
-        self._check_for_invoice(invoice, count_delivery=2, policy=policy)
-        if purge:
-            self._remove_invoice(invoice, [ddt1, ddt2], orders)
-            self._remove_ddt([ddt1, ddt2], orders)
-            invoice = None
-        return invoice
-    def _test_wizard_1_ddt_from_2_orders(self, orders, purge=None, policy="order"):
-        _logger.info("🎺 Wizard: creating DdT from 2 orders")
-        act_windows = self.wizard(
-            module="l10n_it_ddt",
-            action_name="action_create_ddt",
-            records=orders,
-            button_name="create_ddt",
-        )
-        self.assertTrue("domain" in act_windows)
-        ddts = self.env["stock.picking.package.preparation"].search(
-            act_windows["domain"]
-        )
-        self._set_ddt_done(ddts)
-        act_windows = self.wizard(
-            module="l10n_it_ddt",
-            action_name="action_ddt_create_invoice",
-            records=ddts,
-            button_name="create_invoice",
-        )
-        self.assertTrue("domain" in act_windows)
-        invoice = self.env["account.invoice"].search(act_windows["domain"])[0]
-        self._check_for_invoice(
-            invoice, count_delivery=2 if policy == "order" else 1, policy=policy
-        )
-        if purge:
-            self._remove_invoice(invoice, ddts, orders)
-            self._remove_ddt(ddts, orders)
-    def _test_wizard_1_ddt_from_pickings(self, orders, purge=None, policy="order"):
-        _logger.info("🎺 Wizard: creating DdT from pickings")
-        picking_ids = []
-        for order in orders:
-            for picking in order.picking_ids:
-                picking_ids.append(picking.id)
-        act_windows = self.wizard(
-            module="l10n_it_ddt",
-            action_name="action_ddt_from_pickings",
-            ctx={
-                "active_ids": picking_ids,
-            },
-            button_name="create_ddt",
-        )
-        self.assertTrue("res_id" in act_windows)
-        ddt = self.env["stock.picking.package.preparation"].browse(
-            act_windows["res_id"]
-        )
-        self._set_ddt_done(ddt)
-        act_windows = self.wizard(
-            module="l10n_it_ddt",
-            action_name="action_ddt_create_invoice",
-            records=ddt,
-            button_name="create_invoice",
-        )
-        self.assertTrue("domain" in act_windows)
-        invoice = self.env["account.invoice"].search(act_windows["domain"])[0]
-        self._check_for_invoice(
-            invoice, count_delivery=2 if policy == "order" else 1, policy=policy
-        )
-        if purge:
-            self._remove_invoice(invoice, ddt, orders)
-            self._remove_ddt(ddt, orders)
-    def test_ddt(self):
-        orders = self.env["sale.order"]
-        for xref in TEST_SALE_ORDER.keys():
-            order = self._create_sale_order(xref)
-            if order.origin != "Test5":
-                orders += order
-            else:
-                order5 = order
-        invoice, old_ddt_number = self._test_add_picking_to_ddt(orders, purge=True)
-        self._test_1_ddt_from_2_orders(orders, old_ddt_number, purge=True)
-        self._test_2_ddts_1_invoice(orders, purge=True)
-        self._test_wizard_1_ddt_from_2_orders(orders, purge=True)
-        self._test_wizard_1_ddt_from_pickings(orders, purge=True)
-        self.default_company().delivery_price_policy = "delivery"
-        invoice, old_ddt_number = self._test_add_picking_to_ddt(
-            orders, purge=True, policy="delivery"
-        )
-        self._test_1_ddt_from_2_orders(
-            orders, old_ddt_number, purge=True, policy="delivery"
-        )
-        self._test_2_ddts_1_invoice(orders, purge=True, policy="delivery")
-        self._test_wizard_1_ddt_from_2_orders(orders, purge=True, policy="delivery")
-        self._test_wizard_1_ddt_from_pickings(orders, purge=None, policy="delivery")
-        self._test_wizard_1_ddt_from_pickings(order5, purge=False, policy="delivery")
+        action = invoice_wizard.create_invoice()
+        invoice_ids = action["domain"][0][2]
+        invoice = self.env["account.invoice"].browse(invoice_ids[0])
+        self.assertEqual(len(invoice.invoice_line_ids), 1)
```

### `l10n_it_ddt/wizard/__init__.py`

```diff
--- A/l10n_it_ddt/wizard/__init__.py
+++ B/l10n_it_ddt/wizard/__init__.py
@@ -1,6 +1,4 @@
 from . import add_picking_to_ddt
-from . import create_ddt
 from . import ddt_create_invoice
 from . import ddt_from_picking
 from . import ddt_invoicing
-from . import ddt_line_create_invoice
```

### `l10n_it_ddt/wizard/add_picking_to_ddt.py`

```diff
--- A/l10n_it_ddt/wizard/add_picking_to_ddt.py
+++ B/l10n_it_ddt/wizard/add_picking_to_ddt.py
@@ -6,33 +6,6 @@
 class AddPickingToDdt(models.TransientModel):
     _name = "add.pickings.to.ddt"
     ddt_id = fields.Many2one("stock.picking.package.preparation")
-    @api.model
-    def check_4_delivery_value(self, picking, fieldname, condition_help):
-        """Check if current delivery condition is equal to DdT condition.
-        See file "ddt_from_picking" to furthermo information."""
-        ddt_model = self.env["stock.picking.package.preparation"]
-        pp_fieldname = ddt_model.fieldname_of_model(
-            "stock.picking.package.preparation", fieldname
-        )
-        sp_fieldname = ddt_model.fieldname_of_model("stock.picking", fieldname)
-        so_fieldname = ddt_model.fieldname_of_model("sale.order", fieldname)
-        if sp_fieldname and picking[sp_fieldname]:
-            if picking[sp_fieldname] != self.ddt_id[pp_fieldname]:
-                raise UserError(
-                    _("Selected Pickings have different %s" % condition_help)
-                )
-        elif (
-            so_fieldname
-            and picking.sale_id
-            and picking.sale_id[so_fieldname]
-            and picking.sale_id[so_fieldname] != self.ddt_id[pp_fieldname]
-        ):
-            raise UserError(
-                _(
-                    "Selected Picking %s has different %s"
-                    % (picking.name, condition_help)
-                )
-            )
     @api.multi
     def add_to_ddt(self):
         pickings = self.env["stock.picking"].browse(self.env.context["active_ids"])
@@ -46,14 +19,34 @@
                     _("Selected Picking %s have" " different Partner") % picking.name
                 )
             if picking.sale_id:
-                for fieldname, condition_help in (
-                    ("carriage_condition_id", _("carriage condition")),
-                    ("goods_description_id", _("goods description")),
-                    ("transportation_reason_id", _("transportation reason")),
-                    ("transportation_method_id", _("transportation method")),
-                    ("partner_carrier_id", _("carrier")),
+                if picking.sale_id.carriage_condition_id != (
+                    self.ddt_id.carriage_condition_id
+                ):
+                    raise UserError(
+                        _("Selected Picking %s have" " different carriage condition")
+                        % picking.name
+                    )
+                elif picking.sale_id.goods_description_id != (
+                    self.ddt_id.goods_description_id
+                ):
+                    raise UserError(
+                        _("Selected Picking %s have " "different goods description")
+                        % picking.name
+                    )
+                elif picking.sale_id.transportation_reason_id != (
+                    self.ddt_id.transportation_reason_id
+                ):
+                    raise UserError(
+                        _("Selected Picking %s have" " different transportation reason")
+                        % picking.name
+                    )
+                elif picking.sale_id.transportation_method_id != (
+                    self.ddt_id.transportation_method_id
                 ):
-                    self.check_4_delivery_value(picking, fieldname, condition_help)
+                    raise UserError(
+                        _("Selected Picking %s have" " different transportation method")
+                        % picking.name
+                    )
             self.ddt_id.picking_ids = [(4, picking.id)]
         ir_model_data = self.env["ir.model.data"]
         form_res = ir_model_data.get_object_reference(
```

### `l10n_it_ddt/wizard/ddt_create_invoice.py`

```diff
--- A/l10n_it_ddt/wizard/ddt_create_invoice.py
+++ B/l10n_it_ddt/wizard/ddt_create_invoice.py
@@ -8,27 +8,11 @@
         return self.env["stock.picking.package.preparation"].browse(
             self.env.context["active_ids"]
         )
-    @api.model
-    def _default_journal(self):
-        return self.env["account.journal"].search(
-            [("type", "=", "sale")], order="id", limit=1
-        )
-    journal_id = fields.Many2one(
-        "account.journal",
-        string="Journal",
-        default=_default_journal,
-        domain=[("type", "=", "sale")],
-    )
-    date_invoice = fields.Date(string="Invoice Date")
     ddt_ids = fields.Many2many(
         "stock.picking.package.preparation", default=_get_ddt_ids
     )
     @api.multi
     def create_invoice(self):
-        self = self.with_context(
-            invoice_date=self.date_invoice,
-            invoice_journal_id=self.journal_id.id,
-        )
         if self.ddt_ids:
             invoice_ids = self.ddt_ids.action_invoice_create()
             if invoice_ids:
```

### `l10n_it_ddt/wizard/ddt_from_picking.py`

```diff
--- A/l10n_it_ddt/wizard/ddt_from_picking.py
+++ B/l10n_it_ddt/wizard/ddt_from_picking.py
@@ -1,6 +1,8 @@
+from odoo import _
 from odoo import api
 from odoo import fields
 from odoo import models
+from odoo.exceptions import Warning as UserError
 class DdTFromPickings(models.TransientModel):
     _name = "ddt.from.pickings"
     def _get_picking_ids(self):
@@ -8,8 +10,133 @@
     picking_ids = fields.Many2many("stock.picking", default=_get_picking_ids)
     @api.multi
     def create_ddt(self):
-        ddt_model = self.env["stock.picking.package.preparation"]
-        ddt = ddt_model.create(ddt_model.preparare_ddt_data(pickings=self.picking_ids))
+        values = {
+            "partner_id": False,
+            "parcels": 0,
+            "carriage_condition_id": False,
+            "goods_description_id": False,
+            "transportation_reason_id": False,
+            "transportation_method_id": False,
+            "carrier_id": False,
+        }
+        type_list = []
+        partner = False
+        for picking in self.picking_ids:
+            self.env["stock.picking.package.preparation"].check_linked_picking(picking)
+            current_ddt_shipping_partner = picking.get_ddt_shipping_partner()
+            if partner and partner != current_ddt_shipping_partner:
+                raise UserError(_("Selected Pickings have different Partner"))
+            partner = current_ddt_shipping_partner
+            sale_order = picking.sale_id
+            if sale_order:
+                values["partner_id"] = sale_order.partner_id.id
+            else:
+                values["partner_id"] = partner.commercial_partner_id.id
+            if not picking.picking_type_code == "internal":
+                values["partner_shipping_id"] = partner.id
+            else:
+                values["partner_shipping_id"] = picking.location_dest_id.partner_id.id
+            if picking.ddt_type:
+                type_list.append(picking.ddt_type.id)
+        if len(self.picking_ids.mapped("location_dest_id")) > 1:
+            raise UserError(_("Selected pickings have different destinations"))
+        if len(type_list) > 0:
+            values.update({"ddt_type_id": type_list[0]})
+        parcels = 0
+        for picking in self.picking_ids:
+            if picking.sale_id and picking.sale_id.parcels:
+                if parcels and parcels != picking.sale_id.parcels:
+                    raise UserError(_("Selected Pickings have different parcels"))
+                parcels = picking.sale_id.parcels
+                values["parcels"] = parcels
+        carriage_condition_id = False
+        for picking in self.picking_ids:
+            if picking.sale_id and picking.sale_id.carriage_condition_id:
+                if carriage_condition_id and (
+                    carriage_condition_id != (picking.sale_id.carriage_condition_id)
+                ):
+                    raise UserError(
+                        _("Selected Pickings have" " different carriage condition")
+                    )
+                carriage_condition_id = picking.sale_id.carriage_condition_id
+                values["carriage_condition_id"] = carriage_condition_id.id
+            elif picking.partner_id and picking.partner_id.carriage_condition_id:
+                carriage_condition_id = picking.partner_id.carriage_condition_id
+                values["carriage_condition_id"] = carriage_condition_id.id
+            elif picking.ddt_type and picking.ddt_type.default_carriage_condition_id:
+                carriage_condition_id = picking.ddt_type.default_carriage_condition_id
+                values["carriage_condition_id"] = carriage_condition_id.id
+        goods_description_id = False
+        for picking in self.picking_ids:
+            if picking.sale_id and picking.sale_id.goods_description_id:
+                if goods_description_id and (
+                    goods_description_id != (picking.sale_id.goods_description_id)
+                ):
+                    raise UserError(
+                        _("Selected Pickings have " "different goods description")
+                    )
+                goods_description_id = picking.sale_id.goods_description_id
+                values["goods_description_id"] = goods_description_id.id
+            elif picking.partner_id and picking.partner_id.goods_description_id:
+                goods_description_id = picking.partner_id.goods_description_id
+                values["goods_description_id"] = goods_description_id.id
+            elif picking.ddt_type and picking.ddt_type.default_goods_description_id:
+                goods_description_id = picking.ddt_type.default_goods_description_id
+                values["goods_description_id"] = goods_description_id.id
+        transportation_reason_id = False
+        for picking in self.picking_ids:
+            if picking.sale_id and (picking.sale_id.transportation_reason_id):
+                if transportation_reason_id and (
+                    transportation_reason_id
+                    != (picking.sale_id.transportation_reason_id)
+                ):
+                    raise UserError(
+                        _("Selected Pickings have" " different transportation reason")
+                    )
+                transportation_reason_id = picking.sale_id.transportation_reason_id
+                values["transportation_reason_id"] = transportation_reason_id.id
+            elif picking.partner_id and picking.partner_id.transportation_reason_id:
+                transportation_reason_id = picking.partner_id.transportation_reason_id
+                values["transportation_reason_id"] = transportation_reason_id.id
+            elif picking.ddt_type and picking.ddt_type.default_transportation_reason_id:
+                transportation_reason_id = (
+                    picking.ddt_type.default_transportation_reason_id
+                )
+                values["transportation_reason_id"] = transportation_reason_id.id
+        transportation_method_id = False
+        for picking in self.picking_ids:
+            if picking.sale_id and (picking.sale_id.transportation_method_id):
+                if transportation_method_id and (
+                    transportation_method_id
+                    != (picking.sale_id.transportation_method_id)
+                ):
+                    raise UserError(
+                        _("Selected Pickings have" " different transportation method")
+                    )
+                transportation_method_id = picking.sale_id.transportation_method_id
+                values["transportation_method_id"] = transportation_method_id.id
+            elif picking.partner_id and picking.partner_id.transportation_method_id:
+                transportation_method_id = picking.partner_id.transportation_method_id
+                values["transportation_method_id"] = transportation_method_id.id
+            elif picking.ddt_type and picking.ddt_type.default_transportation_method_id:
+                transportation_method_id = (
+                    picking.ddt_type.default_transportation_method_id
+                )
+                values["transportation_method_id"] = transportation_method_id.id
+        carrier_id = False
+        for picking in self.picking_ids:
+            if picking.sale_id and picking.sale_id.ddt_carrier_id:
+                if carrier_id and (carrier_id != (picking.sale_id.ddt_carrier_id)):
+                    raise UserError(_("Selected Pickings have " "different carrier"))
+                carrier_id = picking.sale_id.ddt_carrier_id
+                values["carrier_id"] = carrier_id.id
+        if len(self.picking_ids) == 1 and self.picking_ids[0].sale_id:
+            values["weight_manual"] = self.picking_ids[0].sale_id.weight
+            values["gross_weight"] = self.picking_ids[0].sale_id.gross_weight
+            values["volume"] = self.picking_ids[0].sale_id.volume
+        picking_ids = [p.id for p in self.picking_ids]
+        values.update({"picking_ids": [(6, 0, picking_ids)]})
+        ddt = self.env["stock.picking.package.preparation"].create(values)
         ir_model_data = self.env["ir.model.data"]
         form_res = ir_model_data.get_object_reference(
             "stock_picking_package_preparation",
@@ -31,8 +158,3 @@
             "views": [(form_id, "form"), (tree_id, "tree")],
             "type": "ir.actions.act_window",
         }
-class StockPicking(models.Model):
-    _inherit = "stock.picking"
-    ddt_type = fields.Many2one(
-        "stock.ddt.type", related="picking_type_id.default_location_src_id.type_ddt_id"
-    )
```

### `l10n_it_fiscal_payment_term/__init__.py`

```diff
--- A/l10n_it_fiscal_payment_term/__init__.py
+++ B/l10n_it_fiscal_payment_term/__init__.py
@@ -1 +1,16 @@
 from . import models
+def pre_init_hook(cr):
+    cr.execute(
+        "SELECT state from ir_module_module where name = "
+        "'l10n_it_fatturapa' and state in ('installed', 'to upgrade')"
+    )
+    l10n_it_fatturapa_is_installed = cr.fetchone()
+    if l10n_it_fatturapa_is_installed:
+        cr.execute(
+            "UPDATE ir_model_data SET module = 'l10n_it_fiscal_payment_term' "
+            "WHERE model = 'fatturapa.payment_term'"
+        )
+        cr.execute(
+            "UPDATE ir_model_data SET module = 'l10n_it_fiscal_payment_term' "
+            "WHERE model = 'fatturapa.payment_method'"
+        )
```

### `l10n_it_fiscal_payment_term/__manifest__.py`

```diff
--- A/l10n_it_fiscal_payment_term/__manifest__.py
+++ B/l10n_it_fiscal_payment_term/__manifest__.py
@@ -1,20 +1,20 @@
 {
-    "name": "Fiscal payment term",
-    "summary": "Electronic & Fiscal invoices payment",
-    "version": "10.0.1.0.1",
+    "name": "Italian Localization - Fiscal payment term",
+    "version": "10.0.2.0.0",
     "category": "Localization/Italy",
-    "author": "Odoo Italia Associazione," "Odoo Community Association (OCA)",
-    "website": "https://github.com/OCA/l10n-italy",
+    "summary": "Electronic invoices payment",
+    "author": "Davide Corio, Agile Business Group, Innoviu, "
+    "Odoo Italia Network, Odoo Community Association (OCA)",
+    "website": "https://odoo-community.org",
     "license": "LGPL-3",
     "depends": [
         "account",
-        "l10n_it_ade",
     ],
     "data": [
         "security/ir.model.access.csv",
-        "views/payment_term_view.xml",
-        "views/payment_method_view.xml",
         "data/fatturapa_data.xml",
+        "views/account_view.xml",
     ],
     "installable": True,
+    "pre_init_hook": "pre_init_hook",
 }
```

### `l10n_it_fiscalcode/__init__.py`

```diff
--- A/l10n_it_fiscalcode/__init__.py
+++ B/l10n_it_fiscalcode/__init__.py
@@ -1,2 +1,2 @@
-from . import models
+from . import model
 from . import wizard
```

### `l10n_it_fiscalcode/__manifest__.py`

```diff
--- A/l10n_it_fiscalcode/__manifest__.py
+++ B/l10n_it_fiscalcode/__manifest__.py
@@ -1,24 +1,20 @@
 {
     "name": "Italian Localisation - Fiscal Code",
-    "version": "10.0.1.0.5",
+    "version": "10.0.1.3.0",
     "category": "Localisation/Italy",
-    "summary": "Italian Localisation - Fiscal Code",
-    "author": (
-        "Odoo Italia Network,Odoo Community Association (OCA)"
-        ",Agile Business Group sagl,Abstract,Apulia Software s.r.l."
-        ",SHS-AV s.r.l."
-    ),
-    "website": "https://www.zeroincombenze.it/fatturazione-elettronica",
-    "development_status": "Production/Stable",
+    "author": "Odoo Italia Network, Odoo Community Association (OCA)",
+    "website": "https://odoo-community.org/",
     "license": "AGPL-3",
     "depends": ["base_vat"],
-    "external_dependencies": {"python": ["codicefiscale"]},
+    "external_dependencies": {
+        "python": ["codicefiscale"],
+    },
     "data": [
-        "views/fiscalcode_view.xml",
+        "view/fiscalcode_view.xml",
         "wizard/compute_fc_view.xml",
         "data/res.city.it.code.csv",
         "security/ir.model.access.csv",
+        "view/company_view.xml",
     ],
-    "maintainer": "Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>",
     "installable": True,
 }
```

### `l10n_it_fiscalcode_invoice/__manifest__.py`

```diff
--- A/l10n_it_fiscalcode_invoice/__manifest__.py
+++ B/l10n_it_fiscalcode_invoice/__manifest__.py
@@ -10,4 +10,5 @@
     "installable": True,
     "depends": ["l10n_it_fiscalcode", "account"],
     "data": ["views/report_invoice.xml"],
+    "auto_install": True,
 }
```

### `l10n_it_partially_deductible_vat/__manifest__.py`

```diff
--- A/l10n_it_partially_deductible_vat/__manifest__.py
+++ B/l10n_it_partially_deductible_vat/__manifest__.py
@@ -9,7 +9,7 @@
     """,
     "license": "AGPL-3",
     "category": "Localisation/Italy",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "http://www.openerp-italia.org/",
     "init_xml": [],
     "update_xml": [],
     "demo_xml": [],
```

### `l10n_it_partially_deductible_vat/account.py`

```diff
--- A/l10n_it_partially_deductible_vat/account.py
+++ B/l10n_it_partially_deductible_vat/account.py
@@ -1,4 +1,5 @@
 from decimal import *
+import decimal_precision as dp
 from odoo.tools.translate import _
 from osv import fields
 from osv import osv
@@ -75,9 +76,10 @@
         if len(tax_list) == 2:
             for tax in tax_list:
                 if tax.get("balance", False):
+                    deductible_base = totalex
                     ind_tax = tax_list[abs(tax_list.index(tax) - 1)]
                     ind_tax_obj = self.browse(cr, uid, ind_tax["id"])
-                    self.browse(cr, uid, tax["id"])
+                    ded_tax_obj = self.browse(cr, uid, tax["id"])
                     base_ind = float(
                         Decimal(str(totalex * ind_tax_obj.amount)).quantize(
                             Decimal("1." + precision * "0"), rounding=ROUND_HALF_UP
```

### `l10n_it_pec/__manifest__.py`

```diff
--- A/l10n_it_pec/__manifest__.py
+++ B/l10n_it_pec/__manifest__.py
@@ -1,8 +1,7 @@
 {
-    "name": "Italian Localization - Email PEC",
+    "name": "Pec Mail",
     "version": "10.0.1.0.0",
     "category": "Localization/Italy",
-    "summary": "Aggiunge il campo email PEC al partner",
     "author": "Odoo Italia Network,Odoo Community Association (OCA)",
     "website": "https://odoo-community.org/",
     "license": "AGPL-3",
```

### `l10n_it_prima_nota_cassa/__manifest__.py`

```diff
--- A/l10n_it_prima_nota_cassa/__manifest__.py
+++ B/l10n_it_prima_nota_cassa/__manifest__.py
@@ -4,7 +4,7 @@
     "category": "Localisation/Italy",
     "description": """Accounting reports - Prima Nota Cassa - Webkit""",
     "author": "OpenERP Italian Community,Odoo Community Association (OCA)",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "http://www.openerp-italia.org",
     "license": "AGPL-3",
     "depends": ["account", "report_webkit"],
     "init_xml": [],
```

### `l10n_it_prima_nota_cassa/report/prima_nota_cassa.py`

```diff
--- A/l10n_it_prima_nota_cassa/report/prima_nota_cassa.py
+++ B/l10n_it_prima_nota_cassa/report/prima_nota_cassa.py
@@ -1,6 +1,7 @@
 from account.report.common_report_header import common_report_header
 from report import report_sxw
 import time
+from tools.translate import _
 class print_prima_nota_cassa(report_sxw.rml_parse, common_report_header):
     _name = "report.account.prima_nota_cassa"
     def set_context(self, objects, data, ids, report_type=None):
@@ -10,7 +11,7 @@
         self.query = obj_move._query_get(
             self.cr, self.uid, obj="l", context=data["form"].get("used_context", {})
         )
-        data["form"].get("used_context", {}).copy()
+        ctx2 = data["form"].get("used_context", {}).copy()
         self.init_balance = data["form"]["initial_balance"]
         self.display_account = data["form"]["display_account"]
         self.target_move = data["form"].get("target_move", "all")
@@ -79,7 +80,7 @@
     def get_children_accounts(self, account):
         """Return all the accounts that are children of the chosen main one
         and are set as default for the selected cash and bank accounts"""
-        self.pool.get("res.currency")
+        currency_obj = self.pool.get("res.currency")
         journal_obj = self.pool.get("account.journal")
         cash_bank_journals = journal_obj.search(
             self.cr, self.uid, [("type", "in", ("bank", "cash"))]
@@ -98,7 +99,11 @@
             )
             if acc in cash_bank_accounts
         ]
-        account.currency_id and account.currency_id or account.company_id.currency_id
+        currency = (
+            account.currency_id
+            and account.currency_id
+            or account.company_id.currency_id
+        )
         return ids_acc
     def lines(self, main_account):
         """Return all the account_move_line of account with their account code counterparts"""
@@ -143,11 +148,7 @@
                 AND m.state IN %s
                 AND l.account_id in %%s
             ORDER by %s
-        """ % (
-            self.query,
-            tuple(move_state),
-            sql_sort,
-        )
+        """ % (self.query, tuple(move_state), sql_sort)
         self.cr.execute(sql, (tuple(account_ids),))
         res = self.cr.dictfetchall()
         for l in res:
@@ -163,29 +164,23 @@
         return res
     def _sum_total_debit(self, account):
         move_state = ["draft", "posted"]
-        self.get_children_accounts(main_account)
+        account_ids = self.get_children_accounts(main_account)
         if self.target_move == "posted":
             move_state = ["posted", ""]
-        self.cr.execute(
-            "SELECT sum(debit) \
+        self.cr.execute("SELECT sum(debit) \
                 FROM account_move_line l \
                 JOIN account_move am ON (am.id = l.move_id) \
                 WHERE (l.account_id = %s) \
                 AND (am.state IN %s) \
-                AND " + self.query + " ",
-            (account.id, tuple(move_state)),
-        )
+                AND " + self.query + " ", (account.id, tuple(move_state)))
         sum_debit = self.cr.fetchone()[0] or 0.0
         if self.init_balance:
-            self.cr.execute(
-                "SELECT sum(debit) \
+            self.cr.execute("SELECT sum(debit) \
                     FROM account_move_line l \
                     JOIN account_move am ON (am.id = l.move_id) \
                     WHERE (l.account_id = %s) \
                     AND (am.state IN %s) \
-                    AND " + self.init_query + " ",
-                (account.id, tuple(move_state)),
-            )
+                    AND " + self.init_query + " ", (account.id, tuple(move_state)))
             sum_debit += self.cr.fetchone()[0] or 0.0
         return sum_debit
     def _sum_debit_account(self, account):
@@ -194,26 +189,20 @@
         move_state = ["draft", "posted"]
         if self.target_move == "posted":
             move_state = ["posted", ""]
-        self.cr.execute(
-            "SELECT sum(debit) \
+        self.cr.execute("SELECT sum(debit) \
                 FROM account_move_line l \
                 JOIN account_move am ON (am.id = l.move_id) \
                 WHERE (l.account_id = %s) \
                 AND (am.state IN %s) \
-                AND " + self.query + " ",
-            (account.id, tuple(move_state)),
-        )
+                AND " + self.query + " ", (account.id, tuple(move_state)))
         sum_debit = self.cr.fetchone()[0] or 0.0
         if self.init_balance:
-            self.cr.execute(
-                "SELECT sum(debit) \
+            self.cr.execute("SELECT sum(debit) \
                     FROM account_move_line l \
                     JOIN account_move am ON (am.id = l.move_id) \
                     WHERE (l.account_id = %s) \
                     AND (am.state IN %s) \
-                    AND " + self.init_query + " ",
-                (account.id, tuple(move_state)),
-            )
+                    AND " + self.init_query + " ", (account.id, tuple(move_state)))
             sum_debit += self.cr.fetchone()[0] or 0.0
         return sum_debit
     def _sum_credit_account(self, account):
@@ -222,26 +211,20 @@
         move_state = ["draft", "posted"]
         if self.target_move == "posted":
             move_state = ["posted", ""]
-        self.cr.execute(
-            "SELECT sum(credit) \
+        self.cr.execute("SELECT sum(credit) \
                 FROM account_move_line l \
                 JOIN account_move am ON (am.id = l.move_id) \
                 WHERE (l.account_id = %s) \
                 AND (am.state IN %s) \
-                AND " + self.query + " ",
-            (account.id, tuple(move_state)),
-        )
+                AND " + self.query + " ", (account.id, tuple(move_state)))
         sum_credit = self.cr.fetchone()[0] or 0.0
         if self.init_balance:
-            self.cr.execute(
-                "SELECT sum(credit) \
+            self.cr.execute("SELECT sum(credit) \
                     FROM account_move_line l \
                     JOIN account_move am ON (am.id = l.move_id) \
                     WHERE (l.account_id = %s) \
                     AND (am.state IN %s) \
-                    AND " + self.init_query + " ",
-                (account.id, tuple(move_state)),
-            )
+                    AND " + self.init_query + " ", (account.id, tuple(move_state)))
             sum_credit += self.cr.fetchone()[0] or 0.0
         return sum_credit
     def _sum_balance_account(self, account):
@@ -250,26 +233,20 @@
         move_state = ["draft", "posted"]
         if self.target_move == "posted":
             move_state = ["posted", ""]
-        self.cr.execute(
-            "SELECT (sum(debit) - sum(credit)) as tot_balance \
+        self.cr.execute("SELECT (sum(debit) - sum(credit)) as tot_balance \
                 FROM account_move_line l \
                 JOIN account_move am ON (am.id = l.move_id) \
                 WHERE (l.account_id = %s) \
                 AND (am.state IN %s) \
-                AND " + self.query + " ",
-            (account.id, tuple(move_state)),
-        )
+                AND " + self.query + " ", (account.id, tuple(move_state)))
         sum_balance = self.cr.fetchone()[0] or 0.0
         if self.init_balance:
-            self.cr.execute(
-                "SELECT (sum(debit) - sum(credit)) as tot_balance \
+            self.cr.execute("SELECT (sum(debit) - sum(credit)) as tot_balance \
                     FROM account_move_line l \
                     JOIN account_move am ON (am.id = l.move_id) \
                     WHERE (l.account_id = %s) \
                     AND (am.state IN %s) \
-                    AND " + self.init_query + " ",
-                (account.id, tuple(move_state)),
-            )
+                    AND " + self.init_query + " ", (account.id, tuple(move_state)))
             sum_balance += self.cr.fetchone()[0] or 0.0
         return sum_balance
     def _get_account(self, data):
```

### `l10n_it_rea/__manifest__.py`

```diff
--- A/l10n_it_rea/__manifest__.py
+++ B/l10n_it_rea/__manifest__.py
@@ -1,11 +1,11 @@
 {
     "name": "Italian Localization - Registro REA",
-    "version": "10.0.1.1.2",
+    "version": "10.0.1.1.3",
     "category": "Localisation/Italy",
     "summary": "Gestisce i campi del Repertorio Economico Amministrativo",
     "author": "Agile Business Group, Odoo Italia Network,"
     "Odoo Community Association (OCA)",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "https://github.com/OCA/l10n-italy/tree/10.0/l10n_it_rea",
     "license": "AGPL-3",
     "depends": ["account"],
     "data": [
```

### `l10n_it_rea/models/res_partner.py`

```diff
--- A/l10n_it_rea/models/res_partner.py
+++ B/l10n_it_rea/models/res_partner.py
@@ -1,5 +1,8 @@
+from odoo import _
+from odoo import api
 from odoo import fields
 from odoo import models
+from odoo.exceptions import ValidationError
 class ResPartner(models.Model):
     _inherit = "res.partner"
     rea_office = fields.Many2one("res.country.state", string="Office Province")
@@ -11,10 +14,29 @@
     rea_liquidation_state = fields.Selection(
         [("LS", "In liquidation"), ("LN", "Not in liquidation")], "Liquidation State"
     )
-    _sql_constraints = [
-        (
-            "rea_code_uniq",
-            "unique (rea_office, rea_code, company_id)",
-            "The rea code code must be unique per company !",
-        ),
-    ]
+    @api.constrains("rea_office", "rea_code", "company_id")
+    def constrain_rea_code(self):
+        for partner in self:
+            if not partner.rea_office or not partner.rea_code:
+                continue
+            rea_domain = [
+                ("rea_office", "=", partner.rea_office.id),
+                ("rea_code", "=", partner.rea_code),
+                ("company_id", "=", partner.company_id.id),
+                ("id", "!=", partner.id),
+            ]
+            other_rea_partners = self.search(rea_domain)
+            if other_rea_partners:
+                raise ValidationError(
+                    _(
+                        "The REA Code and Office Province must "
+                        "be unique per company.\n"
+                        "Please edit '{this_partner}' "
+                        "or '{other_partners}' and try again."
+                    ).format(
+                        this_partner=partner.display_name,
+                        other_partners=", ".join(
+                            other_rea_partners.mapped("display_name")
+                        ),
+                    )
+                )
```

### `l10n_it_reverse_charge/__init__.py`

```diff
--- A/l10n_it_reverse_charge/__init__.py
+++ B/l10n_it_reverse_charge/__init__.py
@@ -1,2 +1 @@
 from . import models
-from ._check4deps_ import check_4_depending
```

### `l10n_it_reverse_charge/__manifest__.py`

```diff
--- A/l10n_it_reverse_charge/__manifest__.py
+++ B/l10n_it_reverse_charge/__manifest__.py
@@ -1,21 +1,14 @@
 {
-    "name": "Reverse Charge Tax",
-    "version": "10.0.1.14",
+    "name": "Reverse Charge IVA",
+    "version": "10.0.1.3.0",
     "category": "Localization/Italy",
-    "summary": "Manage Reverse Charge Tax for Italy",
-    "author": "Odoo Italia Network,Odoo Community Association (OCA),SHS-AV s.r.l.",
-    "website": "https://www.zeroincombenze.it/fatturazione-elettronica",
-    "development_status": "Beta",
-    "license": "AGPL-3",
+    "summary": "Reverse Charge for Italy",
+    "author": "Odoo Italia Network,Odoo Community Association (OCA)",
+    "license": "LGPL-3",
+    "website": "https://www.odoo-italia.net",
     "depends": [
         "account_accountant",
         "account_cancel",
-        "l10n_it_ade",
-        "l10n_it_account",
-    ],
-    "version_depends": [
-        "l10n_it_ade>=10.0.0.3.10",
-        "l10n_it_account>=10.0.1.2.13",
     ],
     "data": [
         "security/ir.model.access.csv",
@@ -24,10 +17,7 @@
         "views/account_invoice_view.xml",
         "views/account_fiscal_position_view.xml",
         "views/account_rc_type_view.xml",
-        "views/account_tax_view.xml",
         "security/reverse_charge_security.xml",
     ],
-    "maintainer": "Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>",
     "installable": True,
-    "pre_init_hook": "check_4_depending",
 }
```

### `l10n_it_reverse_charge/models/__init__.py`

```diff
--- A/l10n_it_reverse_charge/models/__init__.py
+++ B/l10n_it_reverse_charge/models/__init__.py
@@ -1,4 +1,3 @@
 from . import account_fiscal_position
 from . import account_invoice
 from . import account_rc_type
-from . import account_tax
```

### `l10n_it_reverse_charge/models/account_fiscal_position.py`

```diff
--- A/l10n_it_reverse_charge/models/account_fiscal_position.py
+++ B/l10n_it_reverse_charge/models/account_fiscal_position.py
@@ -2,33 +2,4 @@
 from odoo import models
 class AccountFiscalPosition(models.Model):
     _inherit = "account.fiscal.position"
-    rc_type_id = fields.Many2one("account.rc.type", "RC Type (Deprecated)")
-    rc_type = fields.Selection(
-        selection=[
-            ("", "No RC"),
-            ("self", "RC with self.invoice"),
-        ],
-        string="Reverse Charge Policy",
-        default="",
-    )
-    partner_type = fields.Selection(
-        selection=[("supplier", "Supplier"), ("other", "Company")],
-        string="Self-Invoice Partner Type",
-        default="",
-    )
-    self_journal_id = fields.Many2one(
-        "account.journal",
-        string="Self-Invoice Journal",
-        domain=[("type", "=", "sale")],
-        default="",
-    )
-    payment_journal_id = fields.Many2one(
-        "account.journal",
-        string="Self Invoice Payment Journal",
-        help="Journal used to pay RC self invoices.",
-    )
-    transient_account_id = fields.Many2one(
-        "account.account",
-        string="Self Invoice Transitory Account",
-        help="Transitory account used on self invoices.",
-    )
+    rc_type_id = fields.Many2one("account.rc.type", "RC Type")
```

### `l10n_it_reverse_charge/models/account_invoice.py`

```diff
--- A/l10n_it_reverse_charge/models/account_invoice.py
+++ B/l10n_it_reverse_charge/models/account_invoice.py
@@ -1,9 +1,24 @@
 from odoo import api
 from odoo import fields
 from odoo import models
-import odoo.addons.decimal_precision as dp
 from odoo.exceptions import Warning as UserError
 from odoo.tools.translate import _
+class AccountInvoiceLine(models.Model):
+    _inherit = "account.invoice.line"
+    @api.multi
+    def _set_rc_flag(self, invoice):
+        self.ensure_one()
+        if invoice.type in ["in_invoice", "in_refund"]:
+            fposition = invoice.fiscal_position_id
+            self.rc = bool(fposition.rc_type_id)
+    @api.onchange("invoice_line_tax_ids")
+    def onchange_invoice_line_tax_id(self):
+        self._set_rc_flag(self.invoice_id)
+    rc = fields.Boolean("RC")
+    def _set_additional_fields(self, invoice):
+        res = super(AccountInvoiceLine, self)._set_additional_fields(invoice)
+        self._set_rc_flag(invoice)
+        return res
 class AccountInvoice(models.Model):
     _inherit = "account.invoice"
     rc_self_invoice_id = fields.Many2one(
@@ -24,31 +39,28 @@
         copy=False,
         readonly=True,
     )
-    amount_rc = fields.Float(
-        string="RC Tax Amount",
-        digits=dp.get_precision("Account"),
-        store=True,
-        readonly=True,
-        copy=False,
-        compute="_compute_amount",
-    )
-    rc = fields.Boolean(
-        string="RC Type",
-        compute="_compute_amount",
-    )
     @api.onchange("fiscal_position_id")
-    def _onchange_fiscal_position_id(self):
-        res = super(AccountInvoice, self)._onchange_fiscal_position_id()
+    def onchange_rc_fiscal_position_id(self):
         for line in self.invoice_line_ids:
-            res = line._onchange_invoice_line_tax_ids()
-            if res:
-                return res
-        return res
+            line._set_rc_flag(self)
     @api.onchange("partner_id", "company_id")
     def _onchange_partner_id(self):
         res = super(AccountInvoice, self)._onchange_partner_id()
-        self._onchange_fiscal_position_id()
+        self.onchange_rc_fiscal_position_id()
         return res
+    @api.multi
+    def _get_original_suppliers(self):
+        rc_purchase_invoices = self.mapped("rc_purchase_invoice_id")
+        supplier_invoices = self.env["account.invoice"]
+        for rc_purchase_invoice in rc_purchase_invoices:
+            current_supplier_invoices = self.search(
+                [("rc_self_purchase_invoice_id", "=", rc_purchase_invoice.id)]
+            )
+            if current_supplier_invoices:
+                supplier_invoices |= current_supplier_invoices
+            else:
+                supplier_invoices |= rc_purchase_invoice
+        return supplier_invoices.mapped("partner_id")
     def rc_inv_line_vals(self, line):
         return {
             "product_id": line.product_id.id,
@@ -59,35 +71,37 @@
             "discount": line.discount,
         }
     def rc_inv_vals(self, partner, account, rc_type, lines, currency):
+        if self.type == "in_invoice":
+            type = "out_invoice"
+        else:
+            type = "out_refund"
+        supplier = self.partner_id
+        original_invoice = self.search(
+            [("rc_self_purchase_invoice_id", "=", self.id)], limit=1
+        )
+        if original_invoice:
+            supplier = original_invoice.partner_id
         comment = _(
             "Reverse charge self invoice.\n"
             "Supplier: %s\n"
             "Reference: %s\n"
             "Date: %s\n"
             "Internal reference: %s"
-        ) % (
-            self.partner_id.display_name,
-            self.reference or "",
-            self.date_invoice,
-            self.number,
-        )
+        ) % (supplier.display_name, self.reference or "", self.date, self.number)
         return {
             "partner_id": partner.id,
+            "type": type,
             "account_id": account.id,
-            "journal_id": rc_type.self_journal_id.id,
-            "type": {
-                "in_refund": "out_refund",
-            }.get(self.type, "out_invoice"),
-            "date_due": self.date_invoice,
+            "journal_id": rc_type.journal_id.id,
+            "invoice_line_ids": lines,
             "date_invoice": self.date,
+            "date": self.date,
             "origin": self.number,
             "rc_purchase_invoice_id": self.id,
-            "name": _("Reverse charge self invoice"),
+            "name": rc_type.self_invoice_text,
             "currency_id": currency.id,
-            "fiscal_position_id": self.fiscal_position_id.id,
+            "fiscal_position_id": False,
             "payment_term_id": False,
-            "invoice_line_ids": lines,
-            "date": self.date,
             "comment": comment,
         }
     def get_inv_line_to_reconcile(self):
@@ -112,7 +126,7 @@
     def compute_rc_amount_tax(self):
         rc_amount_tax = 0.0
         round_curr = self.currency_id.round
-        rc_lines = self.invoice_line_ids.filtered(lambda ln: ln.rc)
+        rc_lines = self.invoice_line_ids.filtered(lambda l: l.rc)
         for rc_line in rc_lines:
             price_unit = rc_line.price_unit * (1 - (rc_line.discount or 0.0) / 100.0)
             taxes = rc_line.invoice_line_tax_ids.compute_all(
@@ -129,21 +143,6 @@
             round_curr = main_currency.round
             rc_amount_tax = invoice_currency.compute(rc_amount_tax, main_currency)
         return round_curr(rc_amount_tax)
-    @api.depends(
-        "invoice_line_ids.price_subtotal",
-        "tax_line_ids.amount",
-        "currency_id",
-        "company_id",
-        "date_invoice",
-    )
-    def _compute_amount(self):
-        super(AccountInvoice, self)._compute_amount()
-        for invoice in self:
-            invoice.amount_rc = -invoice.compute_rc_amount_tax()
-            invoice.rc = (
-                True if invoice.invoice_line_ids.filtered(lambda ln: ln.rc) else False
-            )
-            invoice._compute_net_pay()
     def rc_credit_line_vals(self, journal):
         credit = debit = 0.0
         amount_rc_tax = self.compute_rc_amount_tax()
@@ -156,7 +155,6 @@
             "credit": credit,
             "debit": debit,
             "account_id": journal.default_credit_account_id.id,
-            "company_id": self.company_id.id,
         }
     def rc_debit_line_vals(self, amount=None):
         credit = debit = 0.0
@@ -176,7 +174,6 @@
             "credit": credit,
             "account_id": self.get_inv_line_to_reconcile().account_id.id,
             "partner_id": self.partner_id.id,
-            "company_id": self.company_id.id,
         }
     def rc_invoice_payment_vals(self, rc_type):
         return {
@@ -195,7 +192,6 @@
             "debit": debit,
             "account_id": self.get_rc_inv_line_to_reconcile(invoice).account_id.id,
             "partner_id": invoice.partner_id.id,
-            "company_id": self.company_id.id,
         }
     def rc_payment_debit_line_vals(self, invoice, journal):
         credit = debit = 0.0
@@ -208,7 +204,6 @@
             "debit": debit,
             "credit": credit,
             "account_id": journal.default_credit_account_id.id,
-            "company_id": self.company_id.id,
         }
     def reconcile_supplier_invoice(self):
         rc_type = self.fiscal_position_id.rc_type_id
@@ -217,7 +212,9 @@
         rc_payment_data = self.rc_payment_vals(rc_type)
         rc_invoice = self.rc_self_invoice_id
         payment_credit_line_data = self.rc_payment_credit_line_vals(rc_invoice)
-        payment_debit_line_data = self.rc_debit_line_vals(self.amount_total)
+        payment_debit_line_data = self.rc_debit_line_vals(
+            payment_credit_line_data["credit"]
+        )
         rc_payment_data["line_ids"] = [
             (0, 0, payment_debit_line_data),
             (0, 0, payment_credit_line_data),
@@ -237,43 +234,40 @@
             [self.get_rc_inv_line_to_reconcile(rc_invoice).id, payment_credit_line.id]
         )
         rc_lines_to_rec.reconcile()
-    def prepare_reconcile_supplier_invoice(self):
-        rc_type = self.get_rc_type()
-        move_model = self.env["account.move"]
-        rc_payment_data = self.rc_payment_vals(rc_type)
-        rc_payment = move_model.create(rc_payment_data)
-        payment_credit_line_data = self.rc_credit_line_vals(rc_type.payment_journal_id)
-        payment_debit_line_data = self.rc_debit_line_vals()
-        rc_payment.line_ids = [
-            (0, 0, payment_debit_line_data),
-            (0, 0, payment_credit_line_data),
-        ]
-        return rc_payment
     def partially_reconcile_supplier_invoice(self, rc_payment):
         move_line_model = self.env["account.move.line"]
         payment_debit_line = None
         for move_line in rc_payment.line_ids:
-            if move_line.account_id.internal_type == "payable":
-                if (self.type == "in_invoice" and move_line.debit) or (
-                    self.type == "in_refund" and move_line.credit
-                ):
-                    payment_debit_line = move_line
-        inv_lines_to_rec = move_line_model.browse(
-            [self.get_inv_line_to_reconcile().id, payment_debit_line.id]
-        )
-        inv_lines_to_rec.reconcile()
-    def reconcile_rc_invoice(self, rc_payment):
-        rc_type = self.get_rc_type()
-        move_line_model = self.env["account.move.line"]
+            if move_line.account_id.internal_type == "payable" and (
+                move_line.debit or move_line.credit
+            ):
+                payment_debit_line = move_line
+                break
+        if payment_debit_line:
+            inv_lines_to_rec = move_line_model.browse(
+                [self.get_inv_line_to_reconcile().id, payment_debit_line.id]
+            )
+            inv_lines_to_rec.reconcile()
+    def reconcile_rc_invoice(self):
+        rc_type = self.fiscal_position_id.rc_type_id
+        move_model = self.env["account.move"]
+        rc_payment_data = self.rc_payment_vals(rc_type)
+        payment_credit_line_data = self.rc_credit_line_vals(rc_type.payment_journal_id)
+        payment_debit_line_data = self.rc_debit_line_vals()
         rc_invoice = self.rc_self_invoice_id
         rc_payment_credit_line_data = self.rc_payment_credit_line_vals(rc_invoice)
         rc_payment_debit_line_data = self.rc_payment_debit_line_vals(
             rc_invoice, rc_type.payment_journal_id
         )
-        rc_payment.line_ids = [
+        rc_payment_data["line_ids"] = [
+            (0, 0, payment_debit_line_data),
+            (0, 0, payment_credit_line_data),
             (0, 0, rc_payment_debit_line_data),
             (0, 0, rc_payment_credit_line_data),
         ]
+        rc_payment = move_model.create(rc_payment_data)
+        move_line_model = self.env["account.move.line"]
+        rc_payment.post()
         inv_line_to_reconcile = self.get_rc_inv_line_to_reconcile(rc_invoice)
         for move_line in rc_payment.line_ids:
             if move_line.account_id.id == inv_line_to_reconcile.account_id.id:
@@ -282,62 +276,39 @@
             [inv_line_to_reconcile.id, rc_payment_line_to_reconcile.id]
         )
         rc_lines_to_rec.reconcile()
+        return rc_payment
     def generate_self_invoice(self):
-        rc_type = self.get_rc_type()
-        if (
-            not rc_type
-            or not rc_type.payment_journal_id
-            or not rc_type.payment_journal_id.default_credit_account_id
-        ):
+        rc_type = self.fiscal_position_id.rc_type_id
+        if not rc_type.payment_journal_id.default_credit_account_id:
             raise UserError(
-                _(
-                    "There is no journal neither default credit account on journal '%s'"
-                    % (
-                        rc_type
-                        and rc_type.payment_journal_id
-                        and rc_type.payment_journal_id.name
-                    )
-                )
+                _("There is no default credit account defined \n" 'on journal "%s".')
+                % rc_type.payment_journal_id.name
             )
         if rc_type.partner_type == "other":
-            rc_partner = self.company_id.partner_id
+            rc_partner = rc_type.partner_id
         else:
             rc_partner = self.partner_id
         rc_currency = self.currency_id
         rc_account = rc_partner.property_account_receivable_id
         rc_invoice_lines = []
         for line in self.invoice_line_ids:
-            if line.rc or (
-                self.fiscal_document_type_id
-                and self.fiscal_document_type_id.is_self_invoice
-            ):
+            if line.rc:
                 rc_invoice_line = self.rc_inv_line_vals(line)
                 line_tax_ids = line.invoice_line_tax_ids
                 if not line_tax_ids:
                     raise UserError(
                         _("Invoice line\n%s\nis RC but has not tax") % line.name
                     )
-                tax_ids = list()
-                transient_account = rc_type.transient_account_id
-                if not transient_account:
-                    raise UserError(
-                        _("Undeclared transient account in fiscal position")
-                    )
-                for line_tax in line_tax_ids:
-                    if line_tax.rc_sale_tax_id:
-                        tax_ids.append(line_tax.rc_sale_tax_id.id)
-                if not tax_ids and rc_type:
-                    for tax_mapping in rc_type.tax_ids:
-                        for line_tax_id in line_tax_ids:
-                            if tax_mapping.purchase_tax_id == line_tax_id:
-                                tax_ids.append(tax_mapping.sale_tax_id.id)
-                if not tax_ids:
-                    raise UserError(
-                        _("Tax code used is not a RC tax.\nCan't find tax mapping")
-                    )
-                if line_tax_ids:
-                    rc_invoice_line["invoice_line_tax_ids"] = [(6, False, tax_ids)]
-                rc_invoice_line["account_id"] = transient_account.id
+                mapped_taxes = rc_type.map_tax(
+                    line_tax_ids,
+                    "purchase_tax_id",
+                    "sale_tax_id",
+                )
+                if line_tax_ids and mapped_taxes:
+                    rc_invoice_line["invoice_line_tax_ids"] = [
+                        (6, False, mapped_taxes.ids)
+                    ]
+                rc_invoice_line["account_id"] = rc_type.transitory_account_id.id
                 rc_invoice_lines.append([0, False, rc_invoice_line])
         if rc_invoice_lines:
             inv_vals = self.rc_inv_vals(
@@ -353,19 +324,13 @@
                 rc_invoice = self.create(inv_vals)
                 self.rc_self_invoice_id = rc_invoice.id
             rc_invoice.action_invoice_open()
-            if (
-                "with_supplier_self_invoice" in rc_type._fields
-                and rc_type.with_supplier_self_invoice
-            ):
+            if rc_type.with_supplier_self_invoice:
                 self.reconcile_supplier_invoice()
             else:
-                rc_payment = self.prepare_reconcile_supplier_invoice()
-                self.reconcile_rc_invoice(rc_payment)
+                rc_payment = self.reconcile_rc_invoice()
                 self.partially_reconcile_supplier_invoice(rc_payment)
     def generate_supplier_self_invoice(self):
         rc_type = self.fiscal_position_id.rc_type_id
-        if not len(rc_type.tax_ids) == 1:
-            raise UserError(_("Can't find 1 tax mapping for %s" % rc_type.name))
         if not self.rc_self_purchase_invoice_id:
             supplier_invoice = self.copy()
         else:
@@ -374,15 +339,22 @@
             supplier_invoice.invoice_line_ids.unlink()
             supplier_invoice.write(supplier_invoice_vals[0])
         supplier_invoice.date = self.date
-        supplier_invoice.date_invoice = self.date_invoice
+        supplier_invoice.date_invoice = self.date
         supplier_invoice.date_due = self.date
         supplier_invoice.partner_id = rc_type.partner_id.id
         supplier_invoice.journal_id = rc_type.supplier_journal_id.id
         for inv_line in supplier_invoice.invoice_line_ids:
-            inv_line.invoice_line_tax_ids = [
-                (6, 0, [rc_type.tax_ids[0].purchase_tax_id.id])
-            ]
-            inv_line.account_id = rc_type.transient_account_id.id
+            line_tax_ids = inv_line.invoice_line_tax_ids
+            mapped_taxes = rc_type.map_tax(
+                line_tax_ids,
+                "original_purchase_tax_id",
+                "purchase_tax_id",
+            )
+            if line_tax_ids and mapped_taxes:
+                inv_line.invoice_line_tax_ids = [
+                    (6, False, mapped_taxes.ids),
+                ]
+            inv_line.account_id = rc_type.transitory_account_id.id
         self.rc_self_purchase_invoice_id = supplier_invoice.id
         supplier_invoice.fiscal_position_id = None
         supplier_invoice.compute_taxes()
@@ -391,38 +363,21 @@
         supplier_invoice.fiscal_position_id = self.fiscal_position_id.id
     @api.multi
     def invoice_validate(self):
-        """Invoice validation is called to validate purchase invoice and then
-        sale self-invoice
-        """
-        self.ensure_one()
         res = super(AccountInvoice, self).invoice_validate()
-        rc_type = self.get_rc_type()
-        if (
-            self.type in ("in_invoice", "in_refund")
-            and rc_type
-            and rc_type.rc_type == "self"
-            and self.amount_total
-            and (
-                "fatturapa_attachment_in_id" not in self
-                or not self.fatturapa_attachment_in_id
-            )
-        ):
-            if (
-                "with_supplier_self_invoice" not in rc_type._fields
-                or not rc_type.with_supplier_self_invoice
-            ):
-                self.generate_self_invoice()
-            else:
-                self.generate_supplier_self_invoice()
-                self.rc_self_purchase_invoice_id.generate_self_invoice()
-        elif self.type in ("in_invoice", "in_refund") and self.amount_rc:
-            self.generate_self_invoice()
+        for invoice in self:
+            fp = invoice.fiscal_position_id
+            rc_type = fp and fp.rc_type_id
+            if rc_type and rc_type.method == "selfinvoice" and invoice.amount_total:
+                if not rc_type.with_supplier_self_invoice:
+                    invoice.generate_self_invoice()
+                else:
+                    invoice.generate_supplier_self_invoice()
+                    invoice.rc_self_purchase_invoice_id.generate_self_invoice()
         return res
     def remove_rc_payment(self):
         inv = self
-        payment_move = False
-        if inv.payment_move_line_ids:
-            if len(inv.payment_move_line_ids) > 1:
+        if inv.rc_self_invoice_id.payment_move_line_ids:
+            if len(inv.rc_self_invoice_id.payment_move_line_ids) > 1:
                 raise UserError(
                     _(
                         "There are more than one payment line.\n"
@@ -430,7 +385,7 @@
                         "automatically. Please proceed manually"
                     )
                 )
-            payment_move = inv.payment_move_line_ids[0].move_id
+            payment_move = inv.rc_self_invoice_id.payment_move_line_ids[0].move_id
             move = inv.move_id
             rec_partial = (
                 move.mapped("line_ids")
@@ -447,31 +402,26 @@
                 .mapped("full_reconcile_id.reconciled_line_ids")
             )
             rec_partial_lines.remove_move_reconcile()
-        move = inv.rc_self_invoice_id.move_id
-        rec_lines = (
-            move.mapped("line_ids")
-            .filtered("full_reconcile_id")
-            .mapped("full_reconcile_id.reconciled_line_ids")
-        )
-        rec_lines.remove_move_reconcile()
-        if not payment_move:
-            payment_move = rec_lines.mapped("move_id").filtered(
-                lambda m: m.journal_id.type != "sale" and m != inv.move_id
-            )[:1]
-        self_invoice = inv.rc_self_invoice_id
-        self_invoice.action_invoice_cancel()
-        if payment_move:
+            move = inv.rc_self_invoice_id.move_id
+            rec_lines = (
+                move.mapped("line_ids")
+                .filtered("full_reconcile_id")
+                .mapped("full_reconcile_id.reconciled_line_ids")
+            )
+            rec_lines.remove_move_reconcile()
+            self_invoice = self.browse(inv.rc_self_invoice_id.id)
+            self_invoice.action_invoice_cancel()
             payment_move.button_cancel()
             payment_move.unlink()
     @api.multi
     def action_cancel(self):
         for inv in self:
             rc_type = inv.fiscal_position_id.rc_type_id
-            if rc_type and rc_type.rc_type == "self" and inv.rc_self_invoice_id:
+            if rc_type and rc_type.method == "selfinvoice" and inv.rc_self_invoice_id:
                 inv.remove_rc_payment()
             elif (
                 rc_type
-                and rc_type.rc_type == "self"
+                and rc_type.method == "selfinvoice"
                 and inv.rc_self_purchase_invoice_id
             ):
                 inv.rc_self_purchase_invoice_id.remove_rc_payment()
@@ -506,120 +456,3 @@
                 for tax in taxes:
                     res += tax["amount"]
         return res
-    def reconcile_invoice_lines(self):
-        reconcile_model = self.env["account.move.line.reconcile"]
-        ids = self.get_receivable_line_ids()
-        reconcile_model.with_context(active_ids=ids).trans_rec_reconcile_full()
-    def _build_rc_debit_line(self, rc_tax):
-        vals = {
-            "name": _("Reverse Charge Payment Write Off"),
-            "partner_id": self.partner_id.id,
-            "account_id": rc_tax.account_id.id,
-            "journal_id": self.journal_id.id,
-            "date": self.date_invoice,
-            "date_maturity": self.date_invoice,
-            "debit": abs(self.amount_rc),
-            "credit": 0,
-            "tax_line_id": rc_tax.id,
-        }
-        if self.type == "out_refund":
-            vals["debit"] = 0
-            vals["credit"] = abs(self.amount_rc)
-        return vals
-    def _build_rc_credit_line(self, rc_tax):
-        vals = {
-            "name": _("Reverse Charge Payment Write Off"),
-            "partner_id": self.partner_id.id,
-            "account_id": self.account_id.id,
-            "journal_id": self.journal_id.id,
-            "date": self.date_invoice,
-            "date_maturity": self.date_invoice,
-            "credit": abs(self.amount_rc),
-            "debit": 0,
-            "tax_line_id": rc_tax.id,
-        }
-        if self.type == "out_refund":
-            vals["credit"] = 0
-            vals["debit"] = abs(self.amount_rc)
-        return vals
-    @api.multi
-    def action_move_create(self):
-        res = super(AccountInvoice, self).action_move_create()
-        for invoice in self:
-            if (
-                invoice.type in ("in_invoice", "in_refund")
-                or invoice.amount_rc == 0
-                or invoice.rc_purchase_invoice_id
-            ):
-                continue
-            posted = False
-            if invoice.move_id.state == "posted":
-                posted = True
-                invoice.move_id.state = "draft"
-            InvoiceLine = self.env["account.move.line"]
-            rc_tax = None
-            for rc_line in invoice.invoice_line_ids.filtered(lambda ln: ln.rc):
-                for tax in rc_line.invoice_line_tax_ids:
-                    rc_tax = tax
-                    break
-                if rc_tax:
-                    break
-            write_off_line_vals = invoice._build_rc_debit_line(rc_tax)
-            write_off_line_vals["move_id"] = invoice.move_id.id
-            InvoiceLine.with_context(check_move_validity=False).create(
-                write_off_line_vals
-            )
-            write_off_line_vals = invoice._build_rc_credit_line(rc_tax)
-            write_off_line_vals["move_id"] = invoice.move_id.id
-            InvoiceLine.with_context(check_move_validity=False).create(
-                write_off_line_vals
-            )
-            if posted:
-                invoice.move_id.state = "posted"
-            self.reconcile_invoice_lines()
-        return res
-    def get_rc_type(self):
-        rc_type = False
-        if (
-            "rc_type" in self.fiscal_position_id._fields
-            and self.fiscal_position_id.rc_type == "self"
-        ):
-            rc_type = self.fiscal_position_id
-        else:
-            rc_type = self.fiscal_position_id.rc_type_id
-        return rc_type
-class AccountInvoiceLine(models.Model):
-    _inherit = "account.invoice.line"
-    rc = fields.Boolean("RC", default=False)
-    @api.multi
-    @api.depends("invoice_line_tax_ids")
-    def _set_rc_flag(self, invoice=None):
-        for line in self:
-            inv = invoice or line.invoice_id
-            if inv.type in ["in_invoice", "in_refund"]:
-                inv_with_rc = bool(inv.fiscal_position_id.rc_type_id)
-            else:
-                inv_with_rc = True
-            for tax in line.invoice_line_tax_ids:
-                line.rc = inv_with_rc and tax.rc
-    @api.onchange("invoice_line_tax_ids")
-    def _onchange_invoice_line_tax_ids(self):
-        res = super(AccountInvoiceLine, self)._onchange_invoice_line_tax_ids()
-        if self.invoice_id.type in ["in_invoice", "in_refund"]:
-            inv_with_rc = bool(self.invoice_id.fiscal_position_id.rc_type_id)
-        else:
-            inv_with_rc = True
-        for tax in self.invoice_line_tax_ids:
-            if tax.rc and not inv_with_rc:
-                return {
-                    "warning": {
-                        "title": "Invalid tax code",
-                        "message": (
-                            "Invalid tax code '%s' for fiscal position %s!\n"
-                            "You need a Reverse Charge fiscal position to do this."
-                            % (tax.name, self.invoice_id.fiscal_position_id.name)
-                        ),
-                    }
-                }
-            self._set_rc_flag()
-        return res
```

### `l10n_it_reverse_charge/models/account_rc_type.py`

```diff
--- A/l10n_it_reverse_charge/models/account_rc_type.py
+++ B/l10n_it_reverse_charge/models/account_rc_type.py
@@ -2,6 +2,7 @@
 from odoo import api
 from odoo import fields
 from odoo import models
+from odoo.exceptions import UserError
 from odoo.exceptions import ValidationError
 class AccountRCTypeTax(models.Model):
     _name = "account.rc.type.tax"
@@ -9,10 +10,13 @@
     rc_type_id = fields.Many2one(
         "account.rc.type", string="RC type", required=True, ondelete="cascade"
     )
+    original_purchase_tax_id = fields.Many2one(
+        "account.tax", string="Original Purchase Tax", required=False
+    )
     purchase_tax_id = fields.Many2one(
         "account.tax", string="Purchase Tax", required=True
     )
-    sale_tax_id = fields.Many2one("account.tax", string="Sale Tax", required=True)
+    sale_tax_id = fields.Many2one("account.tax", string="Sale Tax", required=False)
     company_id = fields.Many2one(
         "res.company", string="Company", related="rc_type_id.company_id", store=True
     )
@@ -20,28 +24,44 @@
         (
             "purchase_sale_tax_uniq",
             "unique (rc_type_id,purchase_tax_id,sale_tax_id)",
-            "Tax mappings can be defined only once per rc type.",
-        )
+            "Tax mappings from Purchase Tax to Sale Tax "
+            "can be defined only once per Reverse Charge Type.",
+        ),
+        (
+            "original_purchase_sale_tax_uniq",
+            "unique (rc_type_id,"
+            "original_purchase_tax_id,purchase_tax_id,sale_tax_id)",
+            "Tax mappings from Original Purchase Tax to Purchase Tax to Sale Tax "
+            "can be defined only once per Reverse Charge Type.",
+        ),
     ]
+    @api.constrains(
+        "original_purchase_tax_id",
+        "rc_type_id",
+    )
+    def _constrain_supplier_self_invoice_mapping(self):
+        for mapping in self:
+            rc_type = mapping.rc_type_id
+            if rc_type.with_supplier_self_invoice:
+                if not mapping.original_purchase_tax_id:
+                    raise ValidationError(
+                        _(
+                            "Original Purchase Tax is required "
+                            "for Reverse Charge Type {rc_type_name} having "
+                            "With additional supplier self invoice enabled"
+                        ).format(
+                            rc_type_name=rc_type.display_name,
+                        )
+                    )
 class AccountRCType(models.Model):
     _name = "account.rc.type"
     _description = "Reverse Charge Type"
-    def _compute_rc_type(self):
-        self.rc_type = "self" if self.method in ("selfinvoice", "integration") else ""
     name = fields.Char("Name", required=True)
     method = fields.Selection(
         (("integration", "VAT Integration"), ("selfinvoice", "Self Invoice")),
         string="Method",
         required=True,
     )
-    rc_type = fields.Selection(
-        selection=[
-            ("", "No RC"),
-            ("self", "RC with self invoice"),
-        ],
-        string="Reverse Charge Policy",
-        compute="_compute_rc_type",
-    )
     partner_type = fields.Selection(
         (("supplier", "Supplier"), ("other", "Other")),
         string="Self Invoice Partner Type",
@@ -59,11 +79,10 @@
         string="Self Invoice Partner",
         help="Partner used on RC self invoices.",
     )
-    self_journal_id = fields.Many2one(
+    journal_id = fields.Many2one(
         "account.journal",
         string="Self Invoice Journal",
         help="Journal used on RC self invoices.",
-        oldname="journal_id",
     )
     supplier_journal_id = fields.Many2one(
         "account.journal",
@@ -75,7 +94,7 @@
         string="Self Invoice Payment Journal",
         help="Journal used to pay RC self invoices.",
     )
-    transient_account_id = fields.Many2one(
+    transitory_account_id = fields.Many2one(
         "account.account",
         string="Self Invoice Transitory Account",
         help="Transitory account used on self invoices.",
@@ -95,15 +114,42 @@
         required=True,
         default=lambda self: self.env.user.company_id,
     )
-    @api.multi
-    @api.constrains("with_supplier_self_invoice", "tax_ids")
-    def _check_tax_ids(self):
-        for rctype in self:
-            if rctype.with_supplier_self_invoice and len(rctype.tax_ids) > 1:
-                raise ValidationError(
+    @api.constrains(
+        "with_supplier_self_invoice",
+        "tax_ids",
+    )
+    def _constrain_with_supplier_self_invoice(self):
+        with_supplier_types = self.filtered("with_supplier_self_invoice")
+        if with_supplier_types:
+            with_supplier_types.mapped(
+                "tax_ids"
+            )._constrain_supplier_self_invoice_mapping()
+    def map_tax(self, taxes, key_tax_field, value_tax_field):
+        """
+        Map each tax in `taxes`, based on the mapping defined by `self.tax_ids`.
+        Raise an exception if a mapping is not found for some of `taxes`.
+        :param key_tax_field: Field of the mapping lines
+            to be used as key for searching the tax
+        :param value_tax_field: Field of the mapping lines
+            to be used as value for mapping the tax
+        :param taxes: Taxes to be mapped
+        """
+        self.ensure_one()
+        mapped_taxes = self.env["account.tax"].browse()
+        for tax in taxes:
+            for tax_mapping in self.tax_ids:
+                if tax_mapping[key_tax_field] == tax:
+                    mapped_taxes |= tax_mapping[value_tax_field]
+                    break
+            else:
+                raise UserError(
                     _(
-                        'When "With additional supplier self invoice" you must set'
-                        " only one tax mapping line: only 1 tax per invoice is "
-                        "supported"
+                        "Can't find tax mapping for {tax_name} "
+                        "in Reverse Charge Type {rc_type_name}, "
+                        "please check the configuration."
+                    ).format(
+                        tax_name=tax.display_name,
+                        rc_type_name=self.display_name,
                     )
                 )
+        return mapped_taxes
```

### `l10n_it_reverse_charge/tests/__init__.py`

```diff
--- A/l10n_it_reverse_charge/tests/__init__.py
+++ B/l10n_it_reverse_charge/tests/__init__.py
@@ -1 +1,2 @@
+from . import test_account_rc_type
 from . import test_rc
```

### `l10n_it_reverse_charge/tests/test_rc.py`

```diff
--- A/l10n_it_reverse_charge/tests/test_rc.py
+++ B/l10n_it_reverse_charge/tests/test_rc.py
@@ -1,142 +1,295 @@
-from .testenv import MainTest as SingleTransactionCase
-import logging
-_logger = logging.getLogger(__name__)
-TEST_SETUP_LIST = [
-    "account.account",
-    "account.tax",
-    "account.journal",
-    "account.rc.type",
-    "account.rc.type.tax",
-    "account.fiscal.position",
-    "account.payment.term",
-    "account.payment.term.line",
-    "product.template",
-    "res.partner",
-    "account.invoice",
-    "account.invoice.line",
-]
-class TestReverseCharge(SingleTransactionCase):
+from .rc_common import ReverseChargeCommon
+import json
+from odoo.exceptions import UserError
+class TestReverseCharge(ReverseChargeCommon):
     def setUp(self):
         super(TestReverseCharge, self).setUp()
-        self.debug_level = 0
-        self.odoo_commit_test = True
-        self.setup_company(
-            self.default_company(),
-            xref="z0bug.mycompany",
-            partner_xref="z0bug.partner_mycompany",
-            recv_xref="z0bug.coa_recv",
-            values={
-                "name": "Test Company",
-                "vat": "IT05111810015",
-                "country_id": "base.it",
-            },
-        )
-        self.setup_env()
-    def tearDown(self):
-        super(TestReverseCharge, self).tearDown()
-    def _test_rc_1_purchase(self):
-        xref = "z0bug.invoice_ZI_6"
-        invoice = self.resource_browse(xref=xref)
-        self.resource_edit(resource=invoice, actions="action_invoice_open")
-        invoice = self.resource_browse(xref=xref)
+    def test_intra_EU_invoice_line_no_tax(self):
+        invoice = self.invoice_model.create(
+            {
+                "partner_id": self.supplier_intraEU.id,
+                "account_id": self.invoice_account,
+                "type": "in_invoice",
+            }
+        )
+        invoice_line = self.invoice_line_model.create(
+            {
+                "name": "Invoice for sample product",
+                "account_id": self.invoice_line_account,
+                "invoice_id": invoice.id,
+                "product_id": self.sample_product.id,
+                "price_unit": 100,
+            }
+        )
+        invoice_line.onchange_invoice_line_tax_id()
+        with self.assertRaises(UserError):
+            invoice.action_invoice_open()
+    def test_intra_EU(self):
+        self.supplier_intraEU.property_payment_term_id = self.term_15_30.id
+        invoice = self.invoice_model.create(
+            {
+                "partner_id": self.supplier_intraEU.id,
+                "account_id": self.invoice_account,
+                "type": "in_invoice",
+            }
+        )
+        invoice_line_vals = {
+            "name": "Invoice for sample product",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "product_id": self.sample_product.id,
+            "price_unit": 100,
+            "invoice_line_tax_ids": [(4, self.tax_22ai.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        invoice.compute_taxes()
+        invoice.action_invoice_open()
+        self.assertIsNot(bool(invoice.rc_self_invoice_id), False)
+        self.assertIsNot(bool(invoice.rc_self_invoice_id.payment_term_id), True)
+        self.assertEqual(invoice.rc_self_invoice_id.state, "paid")
         self.assertEqual(
-            invoice.state, "open", msg="action_invoice_open() FAILED: no state changed!"
+            invoice.rc_self_invoice_id.payment_move_line_ids.move_id.state, "posted"
         )
-        self.assertEqual(invoice.amount_tax, 32.97)
-        self.assertEqual(invoice.amount_total, 182.85)
-        self.assertEqual(invoice.amount_net_pay, 160.85)
-        self.assertEqual(invoice.residual, 160.85)
-        self.assertEqual(invoice.amount_rc, -22.0)
-        self_invoice = invoice.rc_self_invoice_id
-        self.assertTrue(self_invoice)
-        self.assertEqual(self_invoice.state, "paid", msg="Invalid self-invoice status")
-        self.assertEqual(self_invoice.amount_tax, 22.0)
-        self.assertEqual(self_invoice.amount_total, 122.0)
-    def _test_rc_1_sale(self):
-        xref = "z0bug.invoice_Z0_9"
-        invoice = self.resource_browse(xref=xref)
-        self.resource_edit(resource=invoice, actions="action_invoice_open")
-        invoice = self.resource_browse(xref=xref)
+        self.assertTrue("Intra EU supplier" in invoice.rc_self_invoice_id.comment)
+    def test_intra_EU_2_mixed_lines(self):
+        """Create an invoice with two lines: one is RC and the other is not.
+        By default, the onchange method `onchange_invoice_line_tax_id` assigns
+        the same RC flag to both lines, so we force one of them not to be RC"""
+        invoice = self.invoice_model.create(
+            {
+                "partner_id": self.supplier_intraEU.id,
+                "account_id": self.invoice_account,
+                "type": "in_invoice",
+            }
+        )
+        invoice_line_vals = {
+            "name": "Invoice for sample product 1",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "product_id": self.sample_product.id,
+            "price_unit": 100,
+            "rc": True,
+            "invoice_line_tax_ids": [(4, self.tax_22ai.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        invoice_line_vals = {
+            "name": "Invoice for sample product 2",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "price_unit": 200,
+            "rc": False,
+            "invoice_line_tax_ids": [(4, self.tax_22.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        invoice_line.rc = False
+        invoice.compute_taxes()
+        invoice.action_invoice_open()
+        self.assertEqual(invoice.amount_total, 366.0)
+        self.assertEqual(invoice.residual, 344.0)
+    def test_intra_EU_amount_tax_amount_payments_widget_discrepancy(self):
+        """Create an invoice with round_globally where there was discrepancy
+        between amount_tax (29.17) and amount shown on payments_widget (29.18).
+        """
+        invoice = self.invoice_model.create(
+            {
+                "partner_id": self.supplier_intraEU.id,
+                "account_id": self.invoice_account,
+                "type": "in_invoice",
+            }
+        )
+        invoice.company_id.tax_calculation_rounding_method = "round_globally"
+        invoice_line_vals = {
+            "name": "invoice line 1",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "price_unit": 2.89,
+            "quantity": 15,
+            "rc": True,
+            "invoice_line_tax_ids": [(4, self.tax_22ai.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        invoice_line_vals = {
+            "name": "invoice line 2",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "price_unit": 4.05,
+            "quantity": 5,
+            "rc": True,
+            "invoice_line_tax_ids": [(4, self.tax_22ai.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        invoice_line_vals = {
+            "name": "invoice line 3",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "price_unit": 4.12,
+            "quantity": 5,
+            "rc": True,
+            "invoice_line_tax_ids": [(4, self.tax_22ai.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        invoice_line_vals = {
+            "name": "invoice line 4",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "price_unit": 1.60,
+            "quantity": 5,
+            "rc": True,
+            "invoice_line_tax_ids": [(4, self.tax_22ai.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        invoice_line_vals = {
+            "name": "invoice line 5",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "price_unit": 5.65,
+            "quantity": 5,
+            "rc": True,
+            "invoice_line_tax_ids": [(4, self.tax_22ai.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        invoice_line_vals = {
+            "name": "invoice line 6",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "price_unit": 12,
+            "quantity": 1,
+            "rc": True,
+            "invoice_line_tax_ids": [(4, self.tax_22ai.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        invoice_line_vals = {
+            "name": "invoice line 7",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "price_unit": 0.13,
+            "quantity": 1,
+            "rc": True,
+            "invoice_line_tax_ids": [(4, self.tax_22ai.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        invoice.compute_taxes()
+        invoice.action_invoice_open()
+        self.assertIsNot(bool(invoice.rc_self_invoice_id), False)
+        self.assertIsNot(bool(invoice.rc_self_invoice_id.payment_term_id), True)
+        self.assertEqual(invoice.rc_self_invoice_id.state, "paid")
         self.assertEqual(
-            invoice.state, "open", msg="action_invoice_open() FAILED: no state changed!"
+            invoice.rc_self_invoice_id.payment_move_line_ids.move_id.state, "posted"
         )
-        self.assertEqual(round(invoice.amount_tax, 2), 32.91)
-        self.assertEqual(invoice.amount_total, 182.50)
-        self.assertEqual(invoice.amount_net_pay, 160.50)
-        self.assertEqual(invoice.residual, 160.50)
-        self.assertEqual(invoice.amount_rc, -22.0)
-        template = []
-        tmpl_move = []
-        vals = {
-            "account_id": invoice.account_id.id,
-            "debit": 182.50,
-            "credit": 0.0,
-            "tax_line_id": False,
-            "tax_ids": [],
-        }
-        tmpl_move.append(vals)
-        vals = {
-            "account_id": invoice.account_id.id,
-            "debit": 0.0,
-            "credit": 22.0,
-            "tax_line_id": self.env.ref("z0bug.tax_a17c6cv"),
-            "tax_ids": [],
-        }
-        tmpl_move.append(vals)
-        template.append({"line_ids": tmpl_move})
-        self.validate_records(template, invoice.move_id)
-    def _test_rc_2_purchase(self):
-        self.env["account.journal"].search([("update_posted", "!=", True)]).write(
-            {"update_posted": True}
-        )
-        xref = "z0bug.invoice_ZI_6"
-        invoice = self.resource_browse(xref=xref)
-        invoice.action_invoice_cancel()
-        invoice.action_invoice_draft()
-        fp = invoice.fiscal_position_id
-        rct = invoice.fiscal_position_id.rc_type_id
-        fp.write(
-            {
-                "rc_type": rct.rc_type,
-                "partner_type": rct.partner_type,
-                "partner_id": rct.partner_id.id,
-                "self_journal_id": rct.self_journal_id.id,
-                "payment_journal_id": rct.payment_journal_id.id,
-                "transient_account_id": rct.transient_account_id.id,
-            }
-        )
-        rct.write(
-            {
-                "rc_type": False,
-                "partner_type": False,
-                "partner_id": False,
-                "self_journal_id": False,
-                "payment_journal_id": False,
-                "transient_account_id": False,
-            }
-        )
-        for taxmap in rct.tax_ids:
-            taxmap.purchase_tax_id.write({"rc_sale_tax_id": taxmap.sale_tax_id.id})
-        self.resource_edit(resource=invoice, actions="action_invoice_open")
-        invoice = self.resource_browse(xref=xref)
+        invoice._get_payment_info_JSON()
+        info = json.loads(invoice.payments_widget)["content"][0]
+        self.assertEqual(info["amount"], invoice.amount_tax)
+    def test_extra_EU(self):
+        invoice = self.invoice_model.create(
+            {
+                "partner_id": self.supplier_extraEU.id,
+                "account_id": self.invoice_account,
+                "type": "in_invoice",
+            }
+        )
+        invoice_line_vals = {
+            "name": "Invoice for sample product",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "product_id": self.sample_product.id,
+            "price_unit": 100,
+            "invoice_line_tax_ids": [(4, self.tax_0_pur.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        invoice.compute_taxes()
+        invoice.action_invoice_open()
+        self.assertIsNot(bool(invoice.rc_self_purchase_invoice_id), False)
+        self.assertEqual(invoice.rc_self_purchase_invoice_id.state, "paid")
         self.assertEqual(
-            invoice.state, "open", msg="action_invoice_open() FAILED: no state changed!"
+            invoice.rc_self_purchase_invoice_id.payment_move_line_ids.move_id.state,
+            "posted",
+        )
+        invoice.action_cancel()
+        self.assertEqual(invoice.state, "cancel")
+        invoice.action_invoice_draft()
+        self.assertEqual(invoice.state, "draft")
+    def test_intra_EU_cancel_and_draft(self):
+        invoice = self.invoice_model.create(
+            {
+                "partner_id": self.supplier_intraEU.id,
+                "account_id": self.invoice_account,
+                "type": "in_invoice",
+            }
         )
-        self.assertEqual(invoice.amount_tax, 32.97)
-        self.assertEqual(invoice.amount_total, 182.85)
-        self.assertEqual(invoice.amount_net_pay, 160.85)
-        self.assertEqual(invoice.residual, 160.85)
-        self.assertEqual(invoice.amount_rc, -22.0)
-        self_invoice = invoice.rc_self_invoice_id
-        self.assertTrue(self_invoice)
-        self.assertEqual(self_invoice.state, "paid", msg="Invalid self-invoice status")
-        self.assertEqual(self_invoice.amount_tax, 22.0)
-        self.assertEqual(self_invoice.amount_total, 122.0)
-    def test_rc(self):
-        _logger.info("🎺 Testing Reverse Charge")
-        self.resource_browse("z0bug.tax_a17c6ca").rc_sale_tax_id = self.resource_browse(
-            "z0bug.tax_a17c6ca"
-        )
-        self._test_rc_1_purchase()
-        self._test_rc_1_sale()
-        self._test_rc_2_purchase()
+        invoice_line_vals = {
+            "name": "Invoice for sample product",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "product_id": self.sample_product.id,
+            "price_unit": 100,
+            "invoice_line_tax_ids": [(4, self.tax_22ai.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        invoice.compute_taxes()
+        invoice.action_invoice_open()
+        invoice.action_cancel()
+        self.assertEqual(invoice.state, "cancel")
+        invoice.action_invoice_draft()
+        self.assertEqual(invoice.state, "draft")
+    def test_new_refund_flag(self):
+        """Check that the lines of a new refund have the RC flag properly set."""
+        invoice = self.invoice_model.create(
+            {
+                "partner_id": self.supplier_extraEU.id,
+                "account_id": self.invoice_account,
+                "type": "in_refund",
+            }
+        )
+        invoice_line_vals = {
+            "name": "Invoice for sample product",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "product_id": self.sample_product.id,
+            "price_unit": 100,
+            "invoice_line_tax_ids": [(4, self.tax_22ai.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        self.assertTrue(all(line.rc for line in invoice.invoice_line_ids))
+    def test_intra_EU_exempt(self):
+        self.supplier_intraEU.property_payment_term_id = self.term_15_30.id
+        invoice = self.invoice_model.create(
+            {
+                "partner_id": self.supplier_intraEU_exempt.id,
+                "account_id": self.invoice_account,
+                "type": "in_invoice",
+            }
+        )
+        invoice_line_vals = {
+            "name": "Invoice for sample product",
+            "account_id": self.invoice_line_account,
+            "invoice_id": invoice.id,
+            "product_id": self.sample_product.id,
+            "price_unit": 100,
+            "invoice_line_tax_ids": [(4, self.tax_0_pur.id, 0)],
+        }
+        invoice_line = self.invoice_line_model.create(invoice_line_vals)
+        invoice_line.onchange_invoice_line_tax_id()
+        invoice.compute_taxes()
+        invoice.action_invoice_open()
+        self.assertEqual(invoice.amount_total, 100)
+        self.assertEqual(invoice.residual, 100)
+        self.assertEqual(invoice.rc_self_invoice_id.state, "paid")
+        self.assertEqual(invoice.rc_self_invoice_id.amount_total, 100)
+        self.assertEqual(invoice.rc_self_invoice_id.residual, 0)
+        invoice.action_cancel()
+        self.assertEqual(invoice.state, "cancel")
+        invoice.action_invoice_draft()
+        self.assertEqual(invoice.state, "draft")
```

### `l10n_it_riba_commission/__manifest__.py`

```diff
--- A/l10n_it_riba_commission/__manifest__.py
+++ B/l10n_it_riba_commission/__manifest__.py
@@ -3,11 +3,12 @@
     "summary": "Ricevute bancarie & commissioni",
     "version": "10.0.1.0.1",
     "category": "Accounting & Finance",
-    "website": "https://github.com/OCA/l10n-italy" "l10n_it_riba_commission",
+    "website": "https://github.com/OCA/l10n-italy/tree/10.0/" "l10n_it_riba_commission",
     "author": "Agile Business Group, Odoo Community Association (OCA)",
     "license": "AGPL-3",
     "application": False,
-    "installable": False,
+    "installable": True,
     "depends": ["l10n_it_ricevute_bancarie", "sale_commission"],
+    "auto_install": True,
     "data": ["views/sale_commission.xml"],
 }
```

### `l10n_it_ricevute_bancarie/__manifest__.py`

```diff
--- A/l10n_it_ricevute_bancarie/__manifest__.py
+++ B/l10n_it_ricevute_bancarie/__manifest__.py
@@ -1,17 +1,11 @@
 {
     "name": "Ricevute Bancarie",
-    "version": "10.0.1.3.17",
+    "version": "10.0.1.3.0",
+    "author": "Odoo Community Association (OCA)",
     "category": "Accounting & Finance",
-    "summary": "Ricevute Bancarie",
-    "author": (
-        "Odoo Community Association (OCA),Agile Business Group sagl"
-        ",Apulia Software s.r.l.,SHS-AV s.r.l."
-    ),
-    "website": "https://www.zeroincombenze.it/fatturazione-elettronica",
-    "development_status": "Beta",
+    "website": "https://odoo-community.org/",
     "license": "AGPL-3",
     "depends": [
-        "account",
         "account_accountant",
         "l10n_it_fiscalcode",
         "account_due_list",
@@ -21,21 +15,19 @@
     "data": [
         "views/partner_view.xml",
         "views/configuration_view.xml",
-        "data/riba_sequence.xml",
-        "wizard/wizard_accreditation.xml",
-        "wizard/wizard_unsolved.xml",
-        "wizard/wizard_line_settlement.xml",
+        "riba_sequence.xml",
+        "views/wizard_accreditation.xml",
+        "views/wizard_unsolved.xml",
         "views/riba_view.xml",
         "views/account_view.xml",
-        "wizard/wizard_riba_issue.xml",
-        "wizard/wizard_riba_file_export.xml",
+        "views/wizard_riba_issue.xml",
+        "views/wizard_riba_file_export.xml",
         "views/account_config_view.xml",
-        "data/riba_workflow.xml",
+        "riba_workflow.xml",
         "views/distinta_report.xml",
-        "views/report.xml",
+        "report.xml",
         "security/ir.model.access.csv",
     ],
     "demo": ["demo/riba_demo.xml"],
-    "maintainer": "Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>",
     "installable": True,
 }
```

### `l10n_it_ricevute_bancarie/models/__init__.py`

```diff
--- A/l10n_it_ricevute_bancarie/models/__init__.py
+++ B/l10n_it_ricevute_bancarie/models/__init__.py
@@ -1,6 +1,5 @@
 from . import account
 from . import account_config
-from . import open_items
 from . import partner
 from . import riba
 from . import riba_config
```

### `l10n_it_ricevute_bancarie/models/riba.py`

```diff
--- A/l10n_it_ricevute_bancarie/models/riba.py
+++ B/l10n_it_ricevute_bancarie/models/riba.py
@@ -1,4 +1,4 @@
-from .open_items import OpenItems
+from datetime import date
 from odoo import _
 from odoo import api
 from odoo import fields
@@ -7,9 +7,6 @@
 import odoo.addons.decimal_precision as dp
 from odoo.exceptions import Warning as UserError
 class RibaList(models.Model):
-    _name = "riba.distinta"
-    _description = "Riba list"
-    _order = "registration_date desc,name desc"
     @api.multi
     def _compute_acceptance_move_ids(self):
         for riba in self:
@@ -25,16 +22,14 @@
                 move_ids |= line.unsolved_move_id
             riba.unsolved_move_ids = move_ids
     @api.multi
-    @api.depends("line_ids")
     def _compute_payment_ids(self):
         for riba in self:
-            payment_lines = self.env["account.move.line"]
-            extra_lines = self.env["account.move.line"]
+            move_lines = self.env["account.move.line"]
             for line in riba.line_ids:
-                payment_lines |= line.payment_ids
-                extra_lines |= line.extra_payment_ids
-            riba.payment_ids = payment_lines
-            riba.extra_payment_ids = extra_lines
+                move_lines |= line.payment_ids
+            riba.payment_ids = move_lines
+    _name = "riba.distinta"
+    _description = "Riba list"
     name = fields.Char(
         "Reference",
         required=True,
@@ -56,7 +51,7 @@
             ("draft", "Draft"),
             ("accepted", "Accepted"),
             ("accredited", "Accredited"),
-            ("paid", "Full Paid"),
+            ("paid", "Paid"),
             ("unsolved", "Unsolved"),
             ("cancel", "Canceled"),
         ],
@@ -109,9 +104,6 @@
     payment_ids = fields.Many2many(
         "account.move.line", compute="_compute_payment_ids", string="Payments"
     )
-    extra_payment_ids = fields.Many2many(
-        "account.move.line", compute="_compute_payment_ids", string="Extra Payments"
-    )
     unsolved_move_ids = fields.Many2many(
         "account.move", compute="_compute_unsolved_move_ids", string="Unsolved Entries"
     )
@@ -127,16 +119,6 @@
         default=lambda self: fields.Date.context_today(self),
         help="Keep empty to use the current date",
     )
-    @api.onchange("date_accepted", "date_accreditation")
-    def _onchange_date(self):
-        if self.date_accepted and self.date_accreditation:
-            if self.date_accepted > self.date_accreditation:
-                raise UserError(
-                    _(
-                        "Date accreditation must be greater or equal to"
-                        " date acceptance"
-                    )
-                )
     @api.multi
     def unlink(self):
         for riba_list in self:
@@ -154,132 +136,86 @@
         for ribalist in self:
             for line in ribalist.line_ids:
                 line.confirm()
-            ribalist.signal_workflow("accepted")
     @api.multi
-    def back_to_draft(self):
-        for riba_list in self:
-            riba_list.date_accepted = False
-            if riba_list.acceptance_move_ids:
-                for move in riba_list.acceptance_move_ids:
-                    move.line_ids.remove_move_reconcile()
-                    move.button_cancel()
-                    move.unlink()
-            riba_list.action_draft()
+    def riba_new(self):
+        self.state = "draft"
     @api.multi
-    def back_to_accepted(self):
+    def riba_cancel(self):
         for riba_list in self:
-            riba_list.date_accreditation = False
+            for line in riba_list.line_ids:
+                line.state = "cancel"
+                if line.acceptance_move_id:
+                    line.acceptance_move_id.unlink()
+                if line.unsolved_move_id:
+                    line.unsolved_move_id.unlink()
             if riba_list.accreditation_move_id:
-                riba_list.accreditation_move_id.line_ids.remove_move_reconcile()
-                riba_list.accreditation_move_id.button_cancel()
                 riba_list.accreditation_move_id.unlink()
-            for line in riba_list.line_ids:
-                line.riba_line_back2accepted(harmless=True)
-            riba_list.signal_workflow("accepted")
-            if riba_list.state != "accepted" and riba_list.config_id.type == "incasso":
-                riba_list.riba_accepted()
-    @api.multi
-    def back_to_accredited(self):
-        for riba_list in self:
-            riba_list.date_paid = False
-            for line in riba_list.line_ids:
-                line.riba_line_back2accredited(harmless=True)
-            riba_list.signal_workflow("accredited")
-            if (
-                riba_list.state != "accredited"
-                and riba_list.config_id.type == "incasso"
-            ):
-                riba_list.riba_accredited()
+            riba_list.state = "cancel"
     @api.multi
     def settle_all_line(self):
         for riba_list in self:
             for line in riba_list.line_ids:
                 if line.state == "accredited":
                     line.riba_line_settlement()
-            riba_list.signal_workflow("paid")
-    @api.multi
-    def action_draft(self):
-        for riba_list in self:
-            workflow.trg_delete(
-                self.env.user.id, "riba.distinta", riba_list.id, self._cr
-            )
-            workflow.trg_create(
-                self.env.user.id, "riba.distinta", riba_list.id, self._cr
-            )
-            riba_list.state = "draft"
-            for line in riba_list.line_ids:
-                line.riba_line_back2draft(harmless=True)
-    @api.multi
-    def riba_new(self):
-        for riba_list in self:
-            riba_list.state = "draft"
+    @api.onchange("date_accepted", "date_accreditation")
+    def _onchange_date(self):
+        if self.date_accepted and self.date_accreditation:
+            if self.date_accepted > self.date_accreditation:
+                raise UserError(
+                    _(
+                        "Date accreditation must be greater or equal to"
+                        " date acceptance"
+                    )
+                )
     @api.multi
     def riba_accepted(self):
-        for riba_list in self:
-            riba_list.state = "accepted"
-            if not riba_list.date_accepted:
-                riba_list.date_accepted = fields.Date.context_today(riba_list)
-            for line in riba_list.line_ids:
-                line.state = "accepted"
+        self.state = "accepted"
+        if not self.date_accepted:
+            self.date_accepted = fields.Date.context_today(self)
     @api.multi
     def riba_accredited(self):
+        self.state = "accredited"
+        if not self.date_accreditation:
+            self.date_accreditation = fields.Date.context_today(self)
         for riba_list in self:
-            riba_list.state = "accredited"
-            if not riba_list.date_accreditation:
-                riba_list.date_accreditation = fields.Date.context_today(self)
             for line in riba_list.line_ids:
-                line.state = "paid" if line.payment_ids else "accredited"
+                line.state = "accredited"
     @api.multi
     def riba_paid(self):
-        for riba_list in self:
-            riba_list.state = "paid"
-            riba_list.date_paid = fields.Date.context_today(self)
+        self.state = "paid"
+        self.date_paid = fields.Date.context_today(self)
     @api.multi
     def riba_unsolved(self):
-        for riba_list in self:
-            riba_list.state = "unsolved"
-            riba_list.date_unsolved = fields.Date.context_today(self)
-    @api.multi
-    def riba_cancel(self):
-        for riba_list in self:
-            for line in riba_list.line_ids:
-                line.riba_line_back2solved(harmless=True)
-                if line.payment_ids:
-                    for move_line in line.payment_ids:
-                        line.payment_ids = [(3, move_line.id)]
-                        for ln in move_line.move_id.line_ids:
-                            if ln.reconciled:
-                                ln.remove_move_reconcile()
-                        move_line.move_id.button_cancel()
-                        move_line.move_id.unlink()
-                if line.acceptance_move_id:
-                    line.acceptance_move_id.line_ids.remove_move_reconcile()
-                    line.acceptance_move_id.button_cancel()
-                    line.acceptance_move_id.unlink()
-                line.state = "cancel"
-            if riba_list.accreditation_move_id:
-                riba_list.accreditation_move_id.line_ids.remove_move_reconcile()
-                riba_list.accreditation_move_id.button_cancel()
-                riba_list.accreditation_move_id.unlink()
-            riba_list.state = "cancel"
+        self.state = "unsolved"
+        self.date_unsolved = fields.Date.context_today(self)
     @api.multi
-    def test_state(self, states):
-        if not iter(states):
-            states = [states]
+    def test_state(self, state):
         for riba_list in self:
             for line in riba_list.line_ids:
-                if line.state not in states:
+                if line.state != state:
                     return False
         return True
     @api.multi
     def test_accepted(self):
-        return self.test_state("accepted")
+        return self.test_state("confirmed")
     @api.multi
     def test_unsolved(self):
-        return self.test_state(["unsolved", "paid"])
+        return self.test_state("unsolved")
     @api.multi
     def test_paid(self):
         return self.test_state("paid")
+    @api.multi
+    def action_cancel_draft(self):
+        for riba_list in self:
+            workflow.trg_delete(
+                self.env.user.id, "riba.distinta", riba_list.id, self._cr
+            )
+            workflow.trg_create(
+                self.env.user.id, "riba.distinta", riba_list.id, self._cr
+            )
+            riba_list.state = "draft"
+            for line in riba_list.line_ids:
+                line.state = "draft"
 class RibaListLine(models.Model):
     _name = "riba.distinta.line"
     _description = "Riba details"
@@ -292,50 +228,30 @@
             line.invoice_number = ""
             for move_line in line.move_line_ids:
                 line.amount += move_line.amount
-                if move_line.move_line_id.invoice_id:
-                    invoice_date = fields.Date.from_string(
-                        move_line.move_line_id.invoice_id.date_invoice
-                    ).strftime("%d/%m/%Y")
-                    invoice_number = move_line.move_line_id.invoice_id.move_name
-                else:
-                    invoice_date = "???"
-                    invoice_number = "???"
                 if not line.invoice_date:
-                    line.invoice_date = invoice_date
+                    line.invoice_date = str(
+                        fields.Date.from_string(
+                            move_line.move_line_id.invoice_id.date_invoice
+                        ).strftime("%d/%m/%Y")
+                    )
                 else:
-                    line.invoice_date = "%s, %s" % (line.invoice_date, invoice_date)
+                    line.invoice_date = "%s, %s" % (
+                        line.invoice_date,
+                        str(
+                            fields.Date.from_string(
+                                move_line.move_line_id.invoice_id.date_invoice
+                            ).strftime("%d/%m/%Y")
+                        ),
+                    )
                 if not line.invoice_number:
-                    line.invoice_number = invoice_number
+                    line.invoice_number = str(
+                        move_line.move_line_id.invoice_id.move_name
+                    )
                 else:
                     line.invoice_number = "%s, %s" % (
                         line.invoice_number,
-                        invoice_number,
+                        str(move_line.move_line_id.invoice_id.move_name),
                     )
-    @api.multi
-    def _compute_extra_payments(self):
-        for riba_line in self:
-            if all([x.move_line_id.reconciled for x in riba_line.move_line_ids]):
-                reconciled_lines = [
-                    x.move_line_id.full_reconcile_id.reconciled_line_ids
-                    for x in riba_line.move_line_ids
-                ][0]
-                reconciled_ids = [x.id for x in reconciled_lines]
-                inv_ids = [x.move_line_id.id for x in riba_line.move_line_ids]
-                riba_ids = riba_line.acceptance_move_id.line_ids.ids
-                extra_ids = list((set(reconciled_ids) - set(inv_ids)) - set(riba_ids))
-                extra_payments = [x for x in reconciled_lines if x.id in extra_ids]
-                if extra_payments:
-                    extra_payment_ids = self.env["account.move.line"]
-                    for line in extra_payments[0]:
-                        for ln in line.move_id.line_ids:
-                            if ln != line and ln.user_type_id == self.env.ref(
-                                "account.data_account_type_liquidity"
-                            ):
-                                extra_payment_ids |= ln
-                    riba_line.extra_payment_ids = extra_payment_ids
-    def _compute_has_unsolved(self):
-        for riba_line in self:
-            riba_line.has_unsolved = bool(riba_line.unsolved_move_id)
     amount = fields.Float(compute="_compute_line_values", string="Amount")
     invoice_date = fields.Char(
         compute="_compute_line_values", string="Invoice Date", size=256
@@ -362,6 +278,21 @@
         move_lines = self.env["account.move.line"].browse(line_ids)
         reconcilied = all(line.reconciled for line in move_lines)
         return reconcilied
+    @api.multi
+    def _compute_lines(self):
+        for riba_line in self:
+            payment_lines = []
+            if riba_line.acceptance_move_id and not riba_line.state == "unsolved":
+                for line in riba_line.acceptance_move_id.line_ids:
+                    payment_lines.extend(
+                        filter(
+                            None,
+                            [rp.credit_move_id.id for rp in line.matched_credit_ids],
+                        )
+                    )
+            riba_line.payment_ids = self.env["account.move.line"].browse(
+                list(set(payment_lines))
+            )
     sequence = fields.Integer("Number")
     move_line_ids = fields.One2many(
         "riba.distinta.move.line", "riba_line_id", string="Credit move lines"
@@ -372,9 +303,6 @@
     unsolved_move_id = fields.Many2one(
         "account.move", string="Unsolved Entry", readonly=True
     )
-    has_unsolved = fields.Boolean(
-        string="Has Unsolved", compute="_compute_has_unsolved"
-    )
     acceptance_account_id = fields.Many2one(
         "account.account", string="Acceptance Account"
     )
@@ -390,7 +318,7 @@
     state = fields.Selection(
         [
             ("draft", "Draft"),
-            ("accepted", "Confirmed"),
+            ("confirmed", "Confirmed"),
             ("accredited", "Accredited"),
             ("paid", "Paid"),
             ("unsolved", "Unsolved"),
@@ -400,11 +328,12 @@
         readonly=True,
         track_visibility="onchange",
     )
-    payment_ids = fields.Many2many("account.move.line", string="Payments")
-    extra_payment_ids = fields.Many2many(
-        "account.move.line", string="Extra Payments", compute="_compute_extra_payments"
+    payment_ids = fields.Many2many(
+        "account.move.line", compute="_compute_lines", string="Payments"
+    )
+    type = fields.Char(
+        relation="distinta_id.type", size=32, string="Type", readonly=True
     )
-    type = fields.Selection(string="Type", related="distinta_id.type", readonly=True)
     @api.multi
     def confirm(self):
         move_model = self.env["account.move"]
@@ -417,11 +346,7 @@
                     "ref": "Ri.Ba. %s - line %s"
                     % (line.distinta_id.name, line.sequence),
                     "journal_id": journal.id,
-                    "date": (
-                        line.distinta_id.registration_date
-                        if line.distinta_id.config_id.type == "sbf"
-                        else line.due_date
-                    ),
+                    "date": line.distinta_id.registration_date,
                 }
             )
             to_be_reconciled = self.env["account.move.line"]
@@ -438,33 +363,20 @@
                         ),
                         "partner_id": line.partner_id.id,
                         "account_id": (riba_move_line.move_line_id.account_id.id),
-                        "credit": (
-                            riba_move_line.amount
-                            if riba_move_line.amount >= 0.0
-                            else 0.0
-                        ),
-                        "debit": (
-                            0.0
-                            if riba_move_line.amount >= 0.0
-                            else -riba_move_line.amount
-                        ),
+                        "credit": riba_move_line.amount,
+                        "debit": 0.0,
                         "move_id": move.id,
                     }
                 )
-                if move_line.account_id == riba_move_line.move_line_id.account_id:
-                    to_be_reconciled |= move_line
-                    to_be_reconciled |= riba_move_line.move_line_id
+                to_be_reconciled |= move_line
+                to_be_reconciled |= riba_move_line.move_line_id
             move_line_model.with_context({"check_move_validity": False}).create(
                 {
                     "name": "Ri.Ba. %s - line %s"
                     % (line.distinta_id.name, line.sequence),
                     "account_id": (
-                        (
-                            line.acceptance_account_id.id
-                            or line.distinta_id.config_id.acceptance_account_id.id
-                        )
-                        if line.distinta_id.config_id.type == "sbf"
-                        else line.distinta_id.config_id.liquidity_account_id.id
+                        line.acceptance_account_id.id
+                        or line.distinta_id.config_id.acceptance_account_id.id
                     ),
                     "partner_id": line.partner_id.id,
                     "date_maturity": line.due_date,
@@ -474,104 +386,67 @@
                 }
             )
             move.post()
-            if to_be_reconciled:
-                to_be_reconciled.reconcile()
+            to_be_reconciled.reconcile()
             line.write(
                 {
                     "acceptance_move_id": move.id,
-                    "state": "accepted",
+                    "state": "confirmed",
                 }
             )
+            line.distinta_id.signal_workflow("accepted")
     @api.multi
     def riba_line_settlement(self):
         for riba_line in self:
             if not riba_line.distinta_id.config_id.settlement_journal_id:
                 raise UserError(_("Please define a Settlement journal"))
-            if not riba_line.extra_payment_ids:
-                move_model = self.env["account.move"]
-                open_items = OpenItems().add_payorder_line(riba_line)
-                vals = open_items.load_move_vals()
-                if vals:
-                    settlement_move = move_model.create(vals)
-                    settlement_move.post()
-                    open_items.couple_settlement(settlement_move)
-                    move_line_debit = False
-                    for move_line in settlement_move.line_ids:
-                        if move_line.debit > 0.0:
-                            if not move_line_debit:
-                                move_line_debit = move_line
-                            elif (
-                                move_line.account_id == open_items.liquidity_account_id
-                            ):
-                                move_line_debit = move_line
-                    riba_line.payment_ids = [(4, move_line_debit.id)]
-                    open_items.do_reconciles()
-            self.riba_line_set_state("paid")
-    @api.multi
-    def riba_line_set_state(self, state, harmless=None):
-        if state not in (
-            "draft",
-            "accepted",
-            "accredited",
-            "cancel",
-            "paid",
-            "unsolved",
-        ):
-            return
-        states = {}
-        for line in self:
-            if state == "paid":
-                if all([x.move_line_id.reconciled for x in line.move_line_ids]):
-                    line.state = state
-            elif state == "unsolved":
-                if line.unsolved_move_id:
-                    line.state = state
-            else:
-                line.riba_line_back2solved(harmless=True)
-                if line.payment_ids:
-                    for move_line in line.payment_ids:
-                        line.payment_ids = [(3, move_line.id)]
-                        for ln in move_line.move_id.line_ids:
-                            if ln.reconciled:
-                                ln.remove_move_reconcile()
-                        move_line.move_id.button_cancel()
-                        move_line.move_id.unlink()
-                    line.state = state
-            if not harmless:
-                if line.distinta_id not in states:
-                    states[line.distinta_id] = []
-                    for ln in line.distinta_id.line_ids:
-                        if ln.state not in states[line.distinta_id]:
-                            states[line.distinta_id].append(ln.state)
-        for distinta, state in states.items():
-            if len(state) == 1:
-                distinta.state = state[0]
-            elif "unsolved" in state:
-                distinta.state = "unsolved"
-    @api.multi
-    def riba_line_back2solved(self, harmless=None):
-        for line in self:
-            if line.unsolved_move_id:
-                for move in line.unsolved_move_id:
-                    move.line_ids.remove_move_reconcile()
-                    move.button_cancel()
-                    move.unlink()
-            if line.payment_ids:
-                line.state = "paid"
-            else:
-                line.state = "accredited"
-    @api.multi
-    def riba_line_back2accredited(self, harmless=None):
-        self.riba_line_set_state("accredited", harmless=harmless)
-    @api.multi
-    def riba_line_back2accepted(self, harmless=None):
-        self.riba_line_set_state("accepted", harmless=harmless)
-    @api.multi
-    def riba_line_back2draft(self, harmless=None):
-        self.riba_line_set_state("draft", harmless=harmless)
-    @api.multi
-    def riba_line_back2cancel(self, harmless=None):
-        self.riba_line_set_state("cancel", harmless=harmless)
+            move_model = self.env["account.move"]
+            move_line_model = self.env["account.move.line"]
+            settlement_move_line = move_line_model.search(
+                [
+                    ("account_id", "=", riba_line.acceptance_account_id.id),
+                    ("move_id", "=", riba_line.acceptance_move_id.id),
+                    ("debit", "!=", 0),
+                ]
+            )
+            settlement_move_amount = settlement_move_line.debit
+            move_ref = "Settlement RIBA {} - {}".format(
+                riba_line.distinta_id.name,
+                riba_line.partner_id.name,
+            )
+            settlement_move = move_model.create(
+                {
+                    "journal_id": riba_line.distinta_id.config_id.settlement_journal_id.id,
+                    "date": date.today().strftime("%Y-%m-%d"),
+                    "ref": move_ref,
+                }
+            )
+            move_line_credit = move_line_model.with_context(
+                {"check_move_validity": False}
+            ).create(
+                {
+                    "name": move_ref,
+                    "partner_id": riba_line.partner_id.id,
+                    "account_id": riba_line.acceptance_account_id.id,
+                    "credit": settlement_move_amount,
+                    "debit": 0.0,
+                    "move_id": settlement_move.id,
+                }
+            )
+            accr_acc = riba_line.distinta_id.config_id.accreditation_account_id
+            move_line_model.with_context({"check_move_validity": False}).create(
+                {
+                    "name": move_ref,
+                    "account_id": accr_acc.id,
+                    "credit": 0.0,
+                    "debit": settlement_move_amount,
+                    "move_id": settlement_move.id,
+                }
+            )
+            to_be_settled = self.env["account.move.line"]
+            to_be_settled |= move_line_credit
+            to_be_settled |= settlement_move_line
+            to_be_settled.reconcile()
+            settlement_move.post()
 class RibaListMoveLine(models.Model):
     _name = "riba.distinta.move.line"
     _description = "Riba details"
```

### `l10n_it_ricevute_bancarie/models/riba_config.py`

```diff
--- A/l10n_it_ricevute_bancarie/models/riba_config.py
+++ B/l10n_it_ricevute_bancarie/models/riba_config.py
@@ -1,4 +1,3 @@
-from odoo import api
 from odoo import fields
 from odoo import models
 class RibaConfiguration(models.Model):
@@ -42,30 +41,14 @@
         domain=[("type", "=", "bank")],
         help="Journal used when Ri.Ba. amount is accredited by the bank",
     )
-    accreditation_account_debit_id = fields.Many2one(
+    accreditation_account_id = fields.Many2one(
         "account.account",
-        "Accreditation account (debit side - Subject To Collection C/O)",
-        oldname="bank_account_id",
-        help="Account receiving amount when list is accepted by the bank.\n"
-        "May be the liquidity bank account or a transitory account.",
-    )
-    accreditation_account_credit_id = fields.Many2one(
-        "account.account",
-        "Accreditation account (credit side - C/O portfolio bank)",
-        oldname="accreditation_account_id",
+        "Ri.Ba. bank account",
         help="Account used when Ri.Ba. is accepted by the bank",
+        domain=[("internal_type", "!=", "liquidity")],
     )
-    accreditation2_account_debit_id = fields.Many2one(
-        string="Accreditation account (debit side – supplemental)",
-        comodel_name="account.account",
-    )
-    accreditation2_account_credit_id = fields.Many2one(
-        string="Accreditation account (credit side – supplemental)",
-        comodel_name="account.account",
-    )
-    liquidity_account_id = fields.Many2one(
-        "account.account",
-        "A/C Bank Account",
+    bank_account_id = fields.Many2one(
+        "account.account", "Bank account", domain=[("internal_type", "=", "liquidity")]
     )
     bank_expense_account_id = fields.Many2one(
         "account.account", "Bank Expenses account"
@@ -76,13 +59,12 @@
         domain=[("type", "=", "bank")],
         help="Journal used when Ri.Ba. is unsolved",
     )
-    overdue_account_debit_id = fields.Many2one(
+    overdue_effects_account_id = fields.Many2one(
         "account.account",
-        "Overdue Effects account (receivable)",
-        oldname="overdue_account_credit_id",
+        "Overdue Effects account",
         domain=[("internal_type", "=", "receivable")],
     )
-    overdue_expenses_account_id = fields.Many2one(
+    protest_charge_account_id = fields.Many2one(
         "account.account", "Protest charge account"
     )
     settlement_journal_id = fields.Many2one(
@@ -111,33 +93,3 @@
             and ribalist_line.distinta_id.config_id[field_name].id
             or False
         )
-    def get_default_account_receivable(self, company):
-        code = company.chart_template_id.property_account_receivable_id.code
-        digits = company.chart_template_id.code_digits
-        if len(code) < digits:
-            code = (code + ("0" * digits))[:digits]
-        res = self.env["account.account"].search(
-            [("company_id", "=", company.id), ("code", "=", code)]
-        )
-        return res[0] if res else False
-    @api.onchange(
-        "acceptance_journal_id",
-        "acceptance_account_id",
-        "accreditation_journal_id",
-        "accreditation_account_debit_id",
-        "accreditation_account_credit_id",
-        "bank_expense_account_id",
-    )
-    def onchange_some_fields(self):
-        if self.bank_expense_account_id and not self.overdue_expenses_account_id:
-            self.overdue_expenses_account_id = self.bank_expense_account_id
-        if self.acceptance_journal_id and not self.settlement_journal_id:
-            self.settlement_journal_id = self.acceptance_journal_id
-        if self.acceptance_journal_id and not self.accreditation_journal_id:
-            self.accreditation_journal_id = self.acceptance_journal_id
-        if self.acceptance_journal_id and not self.unsolved_journal_id:
-            self.unsolved_journal_id = self.acceptance_journal_id
-        if not self.overdue_account_debit_id:
-            self.overdue_account_debit_id = self.get_default_account_receivable(
-                self.company_id
-            )
```

### `l10n_it_ricevute_bancarie/tests/__init__.py`

```diff
--- A/l10n_it_ricevute_bancarie/tests/__init__.py
+++ B/l10n_it_ricevute_bancarie/tests/__init__.py
@@ -1,2 +1,2 @@
+from . import riba_common
 from . import test_riba
-from . import testenv
```

### `l10n_it_ricevute_bancarie/tests/test_riba.py`

```diff
--- A/l10n_it_ricevute_bancarie/tests/test_riba.py
+++ B/l10n_it_ricevute_bancarie/tests/test_riba.py
@@ -1,677 +1,314 @@
-from .testenv import MainTest as SingleTransactionCase
-import logging
+from . import riba_common
+from odoo.report import render_report
+from odoo.tools import config
 import os
-import python_plus
-_logger = logging.getLogger(__name__)
-TEST_ACCOUNT_ACCOUNT = {
-    "z0bug.coa_bnk1a": {
-        "code": "101451",
-        "name": "Wallet bank",
-        "user_type_id": "account.data_account_type_liquidity",
-    },
-    "z0bug.coa_liq_tra1": {
-        "code": "101710",
-        "name": "Effetti attivi",
-        "reconcile": True,
-        "user_type_id": "account.data_account_type_receivable",
-    },
-    "z0bug.coa_liq_tra2": {
-        "code": "101720",
-        "name": "Effetti SBF",
-        "reconcile": False,
-        "user_type_id": "account.data_account_type_liquidity",
-    },
-    "z0bug.coa_tax_recv": {
-        "code": "111200",
-        "reconcile": False,
-        "user_type_id": "account.data_account_type_current_liabilities",
-        "name": "IVA n/debito",
-    },
-    "z0bug.coa_sale": {
-        "code": "200000",
-        "name": "Merci c/vendita",
-        "user_type_id": "account.data_account_type_revenue",
-        "reconcile": False,
-    },
-    "z0bug.coa_bnk_fee": {
-        "code": "212300",
-        "reconcile": False,
-        "user_type_id": "account.data_account_type_expenses",
-        "name": "Costi bancari",
-    },
-}
-TEST_ACCOUNT_JOURNAL = {
-    "external.INV": {
-        "code": "INV",
-        "type": "sale",
-        "update_posted": True,
-        "name": "Fatture di vendita",
-    },
-    "external.BNK1": {
-        "code": "BNK1",
-        "type": "bank",
-        "update_posted": True,
-        "name": "Banca",
-    },
-}
-TEST_ACCOUNT_INVOICE = {
-    "z0bug.invoice_Z0_1": {
-        "partner_id": "z0bug.res_partner_1",
-        "origin": "P1/2021/0001",
-        "reference": "P1/2021/0001",
-        "date_invoice": "####-<#-99",
-        "type": "out_invoice",
-        "journal_id": "external.INV",
-        "payment_term_id": "z0bug.payment_1",
-    },
-    "z0bug.invoice_Z0_2": {
-        "partner_id": "z0bug.res_partner_2",
-        "origin": "SO123",
-        "reference": "SO123",
-        "date_invoice": "####-<#-99",
-        "type": "out_invoice",
-        "journal_id": "external.INV",
-        "payment_term_id": "z0bug.payment_2",
-    },
-}
-TEST_ACCOUNT_INVOICE_LINE = {
-    "z0bug.invoice_Z0_1_1": {
-        "sequence": 1,
-        "invoice_id": "z0bug.invoice_Z0_1",
-        "product_id": "z0bug.product_product_1",
-        "name": "Prodotto Alpha",
-        "quantity": 200,
-        "account_id": "z0bug.coa_sale",
-        "price_unit": 0.84,
-        "invoice_line_tax_ids": "external.22v",
-    },
-    "z0bug.invoice_Z0_2_1": {
-        "sequence": 1,
-        "invoice_id": "z0bug.invoice_Z0_2",
-        "product_id": "z0bug.product_product_1",
-        "name": "Prodotto Alpha",
-        "quantity": 100,
-        "account_id": "z0bug.coa_sale",
-        "price_unit": 0.42,
-        "invoice_line_tax_ids": "external.22v",
-    },
-    "z0bug.invoice_Z0_2_2": {
-        "sequence": 2,
-        "invoice_id": "z0bug.invoice_Z0_2",
-        "product_id": "z0bug.product_product_2",
-        "name": "Prodotto Beta",
-        "quantity": 100,
-        "account_id": "z0bug.coa_sale",
-        "price_unit": 1.69,
-        "invoice_line_tax_ids": "external.22v",
-    },
-}
-TEST_ACCOUNT_PAYMENT_TERM = {
-    "z0bug.payment_1": {
-        "name": "RiBA 30GG",
-        "riba": True,
-    },
-    "z0bug.payment_2": {
-        "name": "RiBA 30/60 GG",
-        "riba": True,
-    },
-}
-TEST_ACCOUNT_PAYMENT_TERM_LINE = {
-    "z0bug.payment_1_1": {
-        "payment_id": "z0bug.payment_1",
-        "sequence": 1,
-        "days": 30,
-        "value": "balance",
-    },
-    "z0bug.payment_2_1": {
-        "payment_id": "z0bug.payment_2",
-        "sequence": 1,
-        "days": 30,
-        "value": "percent",
-        "value_amount": 50,
-    },
-    "z0bug.payment_2_2": {
-        "payment_id": "z0bug.payment_2",
-        "sequence": 2,
-        "days": 60,
-        "value": "balance",
-    },
-}
-TEST_ACCOUNT_TAX = {
-    "external.22v": {
-        "description": "22v",
-        "name": "IVA 22% su vendite",
-        "amount_type": "percent",
-        "account_id": "z0bug.coa_tax_recv",
-        "refund_account_id": "z0bug.coa_tax_recv",
-        "amount": 22,
-        "type_tax_use": "sale",
-        "price_include": False,
-    },
-}
-TEST_PRODUCT_TEMPLATE = {
-    "z0bug.product_template_1": {
-        "property_account_income_id": "z0bug.coa_sale",
-        "name": "Prodotto Alpha",
-        "weight": 0.1,
-        "type": "consu",
-        "standard_price": 0.42,
-        "uom_id": "product.product_uom_unit",
-        "lst_price": 0.84,
-        "default_code": "AA",
-        "uom_po_id": "product.product_uom_unit",
-        "taxes_id": "external.22v",
-    },
-    "z0bug.product_template_2": {
-        "property_account_income_id": "z0bug.coa_sale",
-        "name": "Prodotto Beta",
-        "weight": 0.2,
-        "type": "consu",
-        "standard_price": 1.69,
-        "uom_id": "product.product_uom_unit",
-        "lst_price": 3.38,
-        "default_code": "BB",
-        "uom_po_id": "product.product_uom_unit",
-        "taxes_id": "external.22v",
-    },
-}
-TEST_RES_PARTNER = {
-    "z0bug.res_partner_1": {
-        "name": "Prima Alpha S.p.A.",
-        "street": "Via I Maggio, 101",
-        "country_id": "base.it",
-        "zip": "20022",
-        "city": "Castano Primo",
-        "state_id": "base.state_it_mi",
-        "customer": True,
-        "supplier": True,
-        "is_company": True,
-        "email": "info@prima-alpha.it",
-        "phone": "+39 0255582285",
-        "vat": "IT00115719999",
-        "website": "http://www.prima-alpha.it",
-        "property_payment_term_id": "z0bug.payment_1",
-        "property_supplier_payment_term_id": "z0bug.payment_1",
-    },
-    "z0bug.res_partner_2": {
-        "name": "Latte Beta Due Più s.n.c.",
-        "street": "Via Dueville, 2",
-        "country_id": "base.it",
-        "zip": "10060",
-        "city": "S. Secondo Pinerolo",
-        "state_id": "base.state_it_to",
-        "customer": True,
-        "supplier": False,
-        "is_company": True,
-        "email": "agrolait2@libero.it",
-        "phone": "+39 0121555123",
-        "vat": "IT02345670018",
-        "website": "http://www.agrolait2.it/",
-        "property_payment_term_id": "z0bug.payment_2",
-    },
-}
-TEST_RES_PARTNER_BANK = {
-    "z0bug.bank_company_1": {
-        "partner_id": "base.main_partner",
-        "sequence": 1,
-        "acc_type": "iban",
-        "acc_number": "IT15A0123412345100000123456",
-        "codice_sia": "A7721",
-    },
-    "z0bug.bank_partner_1": {
-        "partner_id": "z0bug.res_partner_1",
-        "acc_type": "iban",
-        "acc_number": "IT73C0102001011010101987654",
-    },
-    "z0bug.bank_partner_2": {
-        "partner_id": "z0bug.res_partner_2",
-        "acc_type": "iban",
-        "acc_number": "IT82B0200802002200000000022",
-    },
-}
-TEST_RIBA_CONFIGURATION = {
-    "z0bug.riba_config": {
-        "name": "RIBA SBF",
-        "type": "sbf",
-        "bank_id": "z0bug.bank_company_1",
-        "acceptance_journal_id": "external.BNK1",
-        "acceptance_account_id": "z0bug.coa_liq_tra1",
-    },
-}
-TEST_SETUP_LIST = [
-    "account.account",
-    "account.tax",
-    "account.payment.term",
-    "account.payment.term.line",
-    "product.template",
-    "res.partner",
-    "res.partner.bank",
-    "account.journal",
-    "riba.configuration",
-    "account.invoice",
-    "account.invoice.line",
-]
-class TestRiba(SingleTransactionCase):
+class TestInvoiceDueCost(riba_common.TestRibaCommon):
     def setUp(self):
-        super(TestRiba, self).setUp()
-        self.debug_level = 0
-        data = {"TEST_SETUP_LIST": TEST_SETUP_LIST}
-        for resource in TEST_SETUP_LIST:
-            item = "TEST_%s" % resource.upper().replace(".", "_")
-            data[item] = globals()[item]
-        self.declare_all_data(data)
-        self.setup_company(
-            self.default_company(),
-            xref="z0bug.mycompany",
-            partner_xref="z0bug.partner_mycompany",
-            bnk1_xref="z0bug.coa_bnk1",
-            values={
-                "name": "Test Company",
-                "street": "Via dei Matti, 0",
-                "country_id": "base.it",
-                "zip": "20080",
-                "city": "Ozzero",
-                "state_id": "base.state_it_mi",
-                "customer": False,
-                "supplier": False,
-                "is_company": True,
-                "email": "info@testcompany.org",
-                "phone": "+39 025551234",
-                "vat": "IT05111810015",
-                "website": "https://www.testcompany.org",
-            },
-        )
-        self.setup_env()
-    def tearDown(self):
-        super(TestRiba, self).tearDown()
-        if os.environ.get("ODOO_COMMIT_TEST", ""):
-            self.env.cr.commit()
-            _logger.info("✨ Test data committed")
-    def _validate_cbi_file(self, riba_cbi, due_records):
-        state = ""
-        ctr_recs = ctr_dues = 0
-        for ln in python_plus._u(riba_cbi).split("\n"):
-            if not ln:
-                self.assertFalse(state, "Empty line in CBI file")
-                continue
-            line_id = ln[:3]
-            self.assertTrue(
-                line_id
-                in (" IB", " 14", " 20", " 30", " 40", " 50", " 51", " 70", " EF"),
-                "Invalid CBI contents!",
-            )
-            ctr_recs += 1
-            if line_id.startswith(" IB"):
-                state = "body"
-            elif line_id.startswith(" 14"):
-                ctr_dues += 1
-            elif line_id.startswith(" EF"):
-                state = ""
-                self.assertEqual(
-                    int(ln[46:52]), ctr_dues, "Invalid # of dues in CBI file"
-                )
-                self.assertEqual(
-                    int(ln[83:89]), ctr_recs, "Invalid # of records in CBI file"
-                )
-                self.assertEqual(
-                    ctr_dues, len(due_records), "Invalid # of dues in CBI file"
-                )
-    def _edit_riba_config(self):
-        riba_config = self.resource_browse("z0bug.riba_config")
-        self.resource_edit(
-            resource=riba_config,
-            web_changes=[
-                ("accreditation_account_debit_id", "z0bug.coa_liq_tra2"),
-                ("accreditation_account_credit_id", "z0bug.coa_bnk1a"),
-                ("bank_expense_account_id", "z0bug.coa_bnk_fee"),
-                ("liquidity_account_id", "z0bug.coa_bnk1"),
-            ],
-        )
+        super(TestInvoiceDueCost, self).setUp()
+    def test_add_due_cost(self):
+        self.invoice.company_id.due_cost_service_id = self.service_due_cost.id
+        self.invoice.action_invoice_open()
+        self.assertEquals(len(self.invoice.invoice_line_ids), 3)
         self.assertEqual(
-            riba_config["accreditation_account_debit_id"],
-            self.env.ref("z0bug.coa_liq_tra2"),
+            self.invoice.invoice_line_ids[1].product_id.id, self.service_due_cost.id
         )
         self.assertEqual(
-            riba_config["accreditation_account_credit_id"],
-            self.env.ref("z0bug.coa_bnk1a"),
+            self.invoice.invoice_line_ids[2].product_id.id, self.service_due_cost.id
         )
         self.assertEqual(
-            riba_config["liquidity_account_id"], self.env.ref("z0bug.coa_bnk1")
-        )
-    def _validate_invoice(self):
-        invoices = self.env["account.invoice"]
-        for xref in TEST_ACCOUNT_INVOICE.keys():
-            invoice = self.resource_browse(xref)
-            invoice.compute_taxes()
-            invoice.action_invoice_open()
-            invoices |= invoice
-        due_records = self.env["account.move.line"].search(
-            [
-                ("invoice_id", "in", [x.id for x in invoices]),
-                (
-                    "account_id.user_type_id",
-                    "=",
-                    self.env.ref("account.data_account_type_receivable").id,
-                ),
-            ],
-            order="date_maturity,partner_id",
-        )
-        date_invoice = self.compute_date("####-<#-99")
-        date_due1 = self.compute_date(+30, refdate=date_invoice)
-        date_due2 = self.compute_date(+60, refdate=date_invoice)
-        template_dues = []
-        vals = {
-            "account_id": invoice[0].account_id.id,
-            "partner_id": "z0bug.res_partner_1",
-            "date": date_invoice,
-            "date_maturity": date_due1,
-            "riba": True,
-        }
-        template_dues.append(vals)
-        vals = {
-            "account_id": invoice[0].account_id.id,
-            "partner_id": "z0bug.res_partner_2",
-            "date": date_invoice,
-            "date_maturity": date_due1,
-            "riba": True,
-        }
-        template_dues.append(vals)
-        vals = {
-            "account_id": invoice[0].account_id.id,
-            "partner_id": "z0bug.res_partner_2",
-            "date": date_invoice,
-            "date_maturity": date_due2,
-            "riba": True,
-        }
-        template_dues.append(vals)
-        self.validate_records(template_dues, due_records)
-        return invoices, due_records
-    def _generate_payment_order(self, due_records):
-        act_windows = self.wizard(
-            module=".",
-            action_name="riba_issue_action",
-            records=due_records,
-            default={"configuration_id": "z0bug.riba_config"},
-            button_name="create_list",
-        )
-        self.assertTrue(self.is_action(act_windows))
-        return self.get_records_from_act_windows(act_windows)
-    def _download_cbi(self, payment_order, due_records):
-        riba_cbi = self.resource_download(
-            module=".",
-            action_name="action_wizard_riba_file_export",
-            records=payment_order,
-            button_name="act_getfile",
-            field="riba_txt",
-        )
-        self.assertTrue(riba_cbi)
-        self._validate_cbi_file(riba_cbi, due_records)
-        return riba_cbi
-    def _payorder_accepted(self, payment_order):
-        self.resource_edit(
-            resource=payment_order,
-            actions="confirm",
-        )
-        self.assertEqual(payment_order.state, "accepted")
-        self.assertTrue(payment_order.acceptance_move_ids)
-    def _validate_accepted_moves(self, payment_order, due_records):
-        acceptance_account_id = self.env.ref("z0bug.coa_liq_tra1")
-        template = []
-        for due in due_records:
-            tmpl_move = []
-            vals = {
-                "account_id": acceptance_account_id.id,
-                "debit": due.debit or due.credit,
-                "credit": 0.0,
-            }
-            tmpl_move.append(vals)
-            vals = {
-                "account_id": due.account_id.id,
-                "debit": 0.0,
-                "credit": due.credit or due.debit,
+            (
+                self.invoice.invoice_line_ids[1].price_unit
+                + self.invoice.invoice_line_ids[2].price_unit
+            ),
+            10.00,
+        )
+        new_inv = self.invoice.copy()
+        self.assertEqual(len(new_inv.invoice_line_ids), 1)
+    def test_not_add_due_cost(self):
+        self.invoice.company_id.due_cost_service_id = self.service_due_cost.id
+        self.invoice.action_invoice_open()
+        self.invoice2.payment_term_id = self.payment_term2
+        self.invoice2.action_invoice_open()
+        self.assertEquals(len(self.invoice2.invoice_line_ids), 1)
+    def test_delete_due_cost_line(self):
+        self.invoice.company_id.due_cost_service_id = self.service_due_cost.id
+        self.invoice.journal_id.update_posted = True
+        self.invoice.action_invoice_open()
+        self.invoice.action_invoice_cancel()
+        self.invoice.action_invoice_draft()
+        self.assertEqual(len(self.invoice.invoice_line_ids), 1)
+    def test_riba_flow(self):
+        recent_date = (
+            self.env["account.invoice"]
+            .search([("date_invoice", "!=", False)], order="date_invoice desc", limit=1)
+            .date_invoice
+        )
+        invoice = self.env["account.invoice"].create(
+            {
+                "date_invoice": recent_date,
+                "journal_id": self.sale_journal.id,
+                "partner_id": self.partner.id,
+                "payment_term_id": self.account_payment_term_riba.id,
+                "account_id": self.account_rec1_id.id,
+                "invoice_line_ids": [
+                    (
+                        0,
+                        0,
+                        {
+                            "name": "product1",
+                            "product_id": self.product1.id,
+                            "quantity": 1.0,
+                            "price_unit": 450.00,
+                            "account_id": self.sale_account.id,
+                        },
+                    )
+                ],
             }
-            tmpl_move.append(vals)
-            template.append({"line_ids": tmpl_move})
-        self.validate_records(template, payment_order.acceptance_move_ids)
-    def _payorder_accreditation(self, payment_order, due_records):
-        bank_amount = 0.0
-        for line in due_records:
-            bank_amount += line.debit - line.credit
-        act_windows = self.wizard(
-            module=".",
-            action_name="riba_accreditation_action",
-            records=payment_order,
-            web_changes=[("bank_amount", bank_amount)],
-            button_name="create_move",
-        )
-        self.assertTrue(self.is_action(act_windows))
-        self.assertEqual(payment_order.state, "accredited")
-        self.assertTrue(payment_order.accreditation_move_id)
-    def _validate_accreditation_moves(self, payment_order, due_records):
-        accreditation_account_debit_id = self.env.ref("z0bug.coa_liq_tra2").id
-        accreditation_account_credit_id = self.env.ref("z0bug.coa_bnk1a").id
-        bank_amount = 0.0
-        for line in due_records:
-            bank_amount += line.debit - line.credit
-        for line in payment_order.accreditation_move_id.line_ids:
-            if line.credit > 0.0:
-                self.assertEqual(
-                    line.account_id.id,
-                    accreditation_account_credit_id,
-                )
-                self.assertEqual(
-                    line.credit,
-                    bank_amount,
-                )
-            else:
-                self.assertEqual(
-                    line.account_id.id,
-                    accreditation_account_debit_id,
-                )
-                self.assertEqual(
-                    line.debit,
-                    bank_amount,
+        )
+        invoice.action_invoice_open()
+        riba_move_line_id = False
+        for move_line in invoice.move_id.line_ids:
+            if move_line.account_id.id == self.account_rec1_id.id:
+                riba_move_line_id = move_line.id
+                line_ids = self.move_line_model.search(
+                    [
+                        "&",
+                        "|",
+                        ("riba", "=", "True"),
+                        ("unsolved_invoice_ids", "!=", False),
+                        ("account_id.internal_type", "=", "receivable"),
+                        ("reconciled", "=", False),
+                        ("distinta_line_ids", "=", False),
+                    ]
                 )
-    def _confirm_all_payments(self, payment_order, due_records):
-        self.resource_edit(
-            resource=payment_order,
-            actions="settle_all_line",
-        )
-        self.assertEqual(payment_order.state, "paid")
-        for line_distinta in payment_order.line_ids:
-            self.assertTrue(line_distinta.payment_ids)
-        self.assertTrue(payment_order.payment_ids)
-    def _validate_payment_moves(self, payment_order, due_records):
-        acceptance_account_id = self.env.ref("z0bug.coa_liq_tra1")
-        accreditation_account_debit_id = self.env.ref("z0bug.coa_liq_tra2").id
-        accreditation_account_credit_id = self.env.ref("z0bug.coa_bnk1a").id
-        liquidity_account_id = self.env.ref("z0bug.coa_bnk1").id
-        template = []
-        for due in due_records:
-            tmpl_move = []
-            vals = {
-                "account_id": liquidity_account_id,
-                "debit": due.debit or due.credit,
-                "credit": 0.0,
-            }
-            tmpl_move.append(vals)
-            vals = {
-                "account_id": acceptance_account_id,
-                "debit": 0.0,
-                "credit": due.credit or due.debit,
-                "reconciled": True,
-            }
-            tmpl_move.append(vals)
-            vals = {
-                "account_id": accreditation_account_credit_id,
-                "debit": due.debit or due.credit,
-                "credit": 0.0,
-            }
-            tmpl_move.append(vals)
-            vals = {
-                "account_id": accreditation_account_debit_id,
-                "debit": 0.0,
-                "credit": due.credit or due.debit,
-            }
-            tmpl_move.append(vals)
-            template.append({"line_ids": tmpl_move})
-        self.validate_records(
-            template, [ln.move_id for ln in payment_order.payment_ids]
-        )
-    def _validate_payment_moves_with_unsolved(self, payment_order, due_records):
-        acceptance_account_id = self.env.ref("z0bug.coa_liq_tra1")
-        accreditation_account_debit_id = self.env.ref("z0bug.coa_liq_tra2").id
-        accreditation_account_credit_id = self.env.ref("z0bug.coa_bnk1a").id
-        liquidity_account_id = self.env.ref("z0bug.coa_bnk1").id
-        template = []
-        for due in due_records:
-            if due == payment_order.line_ids[0].move_line_ids.move_line_id:
-                continue
-            tmpl_move = []
-            vals = {
-                "account_id": liquidity_account_id,
-                "debit": due.debit or due.credit,
-                "credit": 0.0,
-            }
-            tmpl_move.append(vals)
-            vals = {
-                "account_id": acceptance_account_id,
-                "debit": 0.0,
-                "credit": due.credit or due.debit,
-                "reconciled": True,
+                self.assertEqual(len(line_ids), 1)
+                self.assertEqual(line_ids[0].id, move_line.id)
+        self.assertTrue(riba_move_line_id)
+        wizard_riba_issue = self.env["riba.issue"].create(
+            {"configuration_id": self.riba_config.id}
+        )
+        action = wizard_riba_issue.with_context(
+            {"active_ids": [riba_move_line_id]}
+        ).create_list()
+        riba_list_id = action and action["res_id"] or False
+        riba_list = self.distinta_model.browse(riba_list_id)
+        riba_list.confirm()
+        self.assertEqual(riba_list.state, "accepted")
+        self.assertEqual(invoice.state, "paid")
+        self.assertEqual(len(riba_list.acceptance_move_ids), 1)
+        self.assertEqual(len(riba_list.payment_ids), 0)
+        riba_list.acceptance_move_ids[0].assert_balanced()
+        data, format = render_report(
+            self.env.cr,
+            self.env.uid,
+            riba_list.ids,
+            "l10n_it_ricevute_bancarie.distinta_qweb",
+            {},
+            {},
+        )
+        if config.get("test_report_directory"):
+            file(
+                os.path.join(config["test_report_directory"], "riba-list." + format),
+                "wb+",
+            ).write(data)
+        wiz_accreditation = (
+            self.env["riba.accreditation"]
+            .with_context(
+                {
+                    "active_model": "riba.distinta",
+                    "active_ids": [riba_list_id],
+                    "active_id": riba_list_id,
+                }
+            )
+            .create(
+                {
+                    "bank_amount": 445,
+                    "expense_amount": 5,
+                }
+            )
+        )
+        wiz_accreditation.create_move()
+        self.assertEqual(riba_list.state, "accredited")
+        riba_list.accreditation_move_id.assert_balanced()
+        bank_accreditation_line = False
+        for accr_line in riba_list.accreditation_move_id.line_ids:
+            if accr_line.account_id.id == self.bank_account.id:
+                bank_accreditation_line = accr_line
+                break
+        self.assertTrue(bank_accreditation_line)
+        st = self.env["account.bank.statement"].create(
+            {
+                "journal_id": self.bank_journal.id,
+                "name": "bank statement",
+                "line_ids": [
+                    (
+                        0,
+                        0,
+                        {
+                            "name": "riba",
+                            "amount": 445,
+                        },
+                    )
+                ],
             }
-            tmpl_move.append(vals)
-            vals = {
-                "account_id": accreditation_account_credit_id,
-                "debit": due.debit or due.credit,
-                "credit": 0.0,
+        )
+        move_lines_for_rec = st.line_ids[0].get_move_lines_for_reconciliation()
+        self.assertTrue(
+            bank_accreditation_line.id in [l.id for l in move_lines_for_rec]
+        )
+        bank_move = self.move_model.create(
+            {
+                "journal_id": self.bank_journal.id,
+                "line_ids": [
+                    (
+                        0,
+                        0,
+                        {
+                            "partner_id": self.partner.id,
+                            "account_id": self.sbf_effects.id,
+                            "credit": 450,
+                            "debit": 0,
+                            "name": "sbf effects",
+                        },
+                    ),
+                    (
+                        0,
+                        0,
+                        {
+                            "partner_id": self.partner.id,
+                            "account_id": self.riba_account.id,
+                            "credit": 0,
+                            "debit": 450,
+                            "name": "Banca conto ricevute bancarie",
+                        },
+                    ),
+                ],
             }
-            tmpl_move.append(vals)
-            vals = {
-                "account_id": accreditation_account_debit_id,
-                "debit": 0.0,
-                "credit": due.credit or due.debit,
+        )
+        to_reconcile = self.env["account.move.line"]
+        line_set = bank_move.line_ids | riba_list.acceptance_move_ids[0].line_ids
+        for line in line_set:
+            if line.account_id.id == self.sbf_effects.id:
+                to_reconcile |= line
+        self.assertEqual(len(to_reconcile), 2)
+        to_reconcile.reconcile()
+        riba_list.refresh()
+        self.assertEqual(riba_list.state, "paid")
+        self.assertEqual(len(riba_list.payment_ids), 1)
+        self.assertEqual(len(riba_list.line_ids), 1)
+        self.assertEqual(riba_list.line_ids[0].state, "paid")
+        to_reconcile.remove_move_reconcile()
+        self.assertEqual(riba_list.state, "accredited")
+        self.assertEqual(riba_list.line_ids[0].state, "accredited")
+    def test_unsolved_riba(self):
+        recent_date = (
+            self.env["account.invoice"]
+            .search([("date_invoice", "!=", False)], order="date_invoice desc", limit=1)
+            .date_invoice
+        )
+        invoice = self.env["account.invoice"].create(
+            {
+                "date_invoice": recent_date,
+                "journal_id": self.sale_journal.id,
+                "partner_id": self.partner.id,
+                "payment_term_id": self.account_payment_term_riba.id,
+                "account_id": self.account_rec1_id.id,
+                "invoice_line_ids": [
+                    (
+                        0,
+                        0,
+                        {
+                            "name": "product1",
+                            "product_id": self.product1.id,
+                            "quantity": 1.0,
+                            "price_unit": 100.00,
+                            "account_id": self.sale_account.id,
+                        },
+                    )
+                ],
             }
-            tmpl_move.append(vals)
-            template.append({"line_ids": tmpl_move})
-        self.validate_records(
-            template, [ln.move_id for ln in payment_order.payment_ids]
-        )
-    def _riba_unsolved(self, payment_order):
-        line_distinta = payment_order.line_ids[0]
-        self.resource_edit(
-            resource=line_distinta,
-            actions="riba_line_back2accredited",
-        )
-        self.assertEqual(line_distinta.state, "accredited")
-        act_windows = self.wizard(
-            module=".",
-            action_name="riba_unsolved_action",
-            records=line_distinta,
-            default={
-                "bank_amount": line_distinta.amount,
-            },
-            button_name="create_move",
-        )
-        self.assertTrue(self.is_action(act_windows))
-        self.assertEqual(line_distinta.state, "unsolved")
-        self.assertTrue(line_distinta.unsolved_move_id)
-        self.assertEqual(payment_order.state, "unsolved")
-        self.assertTrue(payment_order.unsolved_move_ids)
-    def _riba_solved(self, distinta):
-        line_distinta = distinta.line_ids[0]
-        self.resource_edit(
-            resource=line_distinta,
-            actions="riba_line_back2solved",
-        )
-        self.assertEqual(line_distinta.state, "accredited")
-        self.resource_edit(
-            resource=line_distinta,
-            actions="riba_line_settlement",
-        )
-        self.assertEqual(line_distinta.state, "paid")
-    def _distinta_back_accreditated(self, distinta):
-        self.resource_edit(
-            resource=distinta,
-            actions="back_to_accredited",
-        )
-        self.assertEqual(distinta.state, "accredited")
-        self.assertFalse(distinta.payment_ids)
-    def _distinta_back_accepted(self, distinta):
-        self.resource_edit(
-            resource=distinta,
-            actions="back_to_accepted",
-        )
-        self.assertEqual(distinta.state, "accepted")
-        self.assertFalse(distinta.accreditation_move_id)
-    def _distinta_back_draft(self, distinta):
-        self.resource_edit(
-            resource=distinta,
-            actions="back_to_draft",
-        )
-        self.assertEqual(distinta.state, "draft")
-        self.assertFalse(distinta.acceptance_move_ids)
-    def _distinta_cancel(self, distinta):
-        self.resource_edit(
-            resource=distinta,
-            actions="riba_cancel",
-        )
-        self.assertEqual(distinta.state, "cancel")
-    def _distinta_reset_draft(self, distinta):
-        self.resource_edit(
-            resource=distinta,
-            actions="action_draft",
-        )
-        self.assertEqual(distinta.state, "draft")
-    def pay_invoice(self, invoice, distinta):
-        act_windows = self.resource_edit(
-            resource=invoice,
-            actions="account.action_account_invoice_payment",
-        )
-        if self.is_action(act_windows):
-            self.wizard(
-                act_windows=act_windows,
-                default={
-                    "journal_id": "external.BNK1",
-                },
-                button_name="post",
+        )
+        invoice.action_invoice_open()
+        for move_line in invoice.move_id.line_ids:
+            if move_line.account_id.id == self.account_rec1_id.id:
+                riba_move_line_id = move_line.id
+        wizard_riba_issue = self.env["riba.issue"].create(
+            {"configuration_id": self.riba_config.id}
+        )
+        action = wizard_riba_issue.with_context(
+            {"active_ids": [riba_move_line_id]}
+        ).create_list()
+        riba_list_id = action and action["res_id"] or False
+        riba_list = self.distinta_model.browse(riba_list_id)
+        riba_list.confirm()
+        self.assertEqual(riba_list.state, "accepted")
+        self.assertEqual(invoice.state, "paid")
+        wiz_accreditation = (
+            self.env["riba.accreditation"]
+            .with_context(
+                {
+                    "active_model": "riba.distinta",
+                    "active_ids": [riba_list_id],
+                    "active_id": riba_list_id,
+                }
+            )
+            .create(
+                {
+                    "bank_amount": 95,
+                    "expense_amount": 5,
+                }
+            )
+        )
+        wiz_accreditation.create_move()
+        self.assertEqual(riba_list.state, "accredited")
+        riba_list.accreditation_move_id.assert_balanced()
+        wiz_unsolved = (
+            self.env["riba.unsolved"]
+            .with_context(
+                {
+                    "active_model": "riba.distinta.line",
+                    "active_ids": [riba_list.line_ids[0].id],
+                    "active_id": riba_list.line_ids[0].id,
+                }
             )
-        self.assertEqual(distinta.state, "paid")
-        for line_distinta in distinta.line_ids:
-            self.assertTrue(
-                line_distinta.payment_ids or line_distinta.extra_payment_ids
+            .create(
+                {
+                    "bank_amount": 102,
+                    "expense_amount": 2,
+                }
             )
-        self.assertTrue(distinta.payment_ids)
-    def test_riba(self):
-        _logger.info("🎺 Starting test_riba()")
-        self._edit_riba_config()
-        invoices, due_records = self._validate_invoice()
-        payment_order = self._generate_payment_order(due_records)
-        self._download_cbi(payment_order, due_records)
-        self._payorder_accepted(payment_order)
-        self._validate_accepted_moves(payment_order, due_records)
-        self._payorder_accreditation(payment_order, due_records)
-        self._validate_accreditation_moves(payment_order, due_records)
-        self._confirm_all_payments(payment_order, due_records)
-        self._validate_payment_moves(payment_order, due_records)
-        _logger.info("🎺 Reset test_riba()")
-        self._distinta_back_accreditated(payment_order)
-        self._distinta_back_accepted(payment_order)
-        self._distinta_back_draft(payment_order)
-        self._distinta_cancel(payment_order)
-        self._distinta_reset_draft(payment_order)
-        _logger.info("🎺 Repeat test_riba()")
-        self._download_cbi(payment_order, due_records)
-        self._payorder_accepted(payment_order)
-        self._validate_accepted_moves(payment_order, due_records)
-        self._payorder_accreditation(payment_order, due_records)
-        self._validate_accreditation_moves(payment_order, due_records)
-        self._confirm_all_payments(payment_order, due_records)
-        self._validate_payment_moves(payment_order, due_records)
-        _logger.info("🎺 Test unsolved and pay test_riba()")
-        self._riba_unsolved(payment_order)
-        self._validate_payment_moves_with_unsolved(payment_order, due_records)
-        self._riba_solved(payment_order)
-        self._validate_payment_moves(payment_order, due_records)
-        self._riba_unsolved(payment_order)
-        self.pay_invoice(invoices[0], payment_order)
+        )
+        wiz_unsolved.create_move()
+        self.assertEqual(riba_list.state, "unsolved")
+        self.assertEqual(len(riba_list.line_ids), 1)
+        self.assertEqual(riba_list.line_ids[0].state, "unsolved")
+        self.assertTrue(invoice.unsolved_move_line_ids)
+        self.assertEqual(len(riba_list.unsolved_move_ids), 1)
+        bank_unsolved_line = False
+        for unsolved_line in riba_list.unsolved_move_ids[0].line_ids:
+            if unsolved_line.account_id.id == self.bank_account.id:
+                bank_unsolved_line = unsolved_line
+                break
+        self.assertTrue(bank_unsolved_line)
+        st = self.env["account.bank.statement"].create(
+            {
+                "journal_id": self.bank_journal.id,
+                "name": "bank statement",
+                "line_ids": [
+                    (
+                        0,
+                        0,
+                        {
+                            "name": "riba",
+                            "amount": -102,
+                        },
+                    )
+                ],
+            }
+        )
+        move_lines_for_rec = st.line_ids[0].get_move_lines_for_reconciliation()
+        self.assertTrue(bank_unsolved_line.id in [l.id for l in move_lines_for_rec])
+        riba_list.line_ids[0].unsolved_move_id.line_ids.remove_move_reconcile()
+        self.assertEqual(riba_list.state, "accredited")
+        self.assertEqual(len(riba_list.line_ids), 1)
+        self.assertEqual(riba_list.line_ids[0].state, "accredited")
```

### `l10n_it_ricevute_bancarie/wizard/__init__.py`

```diff
--- A/l10n_it_ricevute_bancarie/wizard/__init__.py
+++ B/l10n_it_ricevute_bancarie/wizard/__init__.py
@@ -1,5 +1,4 @@
 from . import wizard_accreditation
-from . import wizard_line_settlement
 from . import wizard_riba_file_export
 from . import wizard_riba_issue
 from . import wizard_unsolved
```

### `l10n_it_ricevute_bancarie/wizard/wizard_accreditation.py`

```diff
--- A/l10n_it_ricevute_bancarie/wizard/wizard_accreditation.py
+++ B/l10n_it_ricevute_bancarie/wizard/wizard_accreditation.py
@@ -10,14 +10,14 @@
             "accreditation_journal_id"
         )
     @api.model
-    def _get_accreditation_account_credit_id(self):
+    def _get_accreditation_account_id(self):
         return self.env["riba.configuration"].get_default_value_by_list(
-            "accreditation_account_credit_id"
+            "accreditation_account_id"
         )
     @api.model
-    def _get_accreditation_account_debit_id(self):
+    def _get_bank_account_id(self):
         return self.env["riba.configuration"].get_default_value_by_list(
-            "accreditation_account_debit_id"
+            "bank_account_id"
         )
     @api.model
     def _get_bank_expense_account_id(self):
@@ -42,19 +42,17 @@
         domain=[("type", "=", "bank")],
         default=_get_accreditation_journal_id,
     )
-    accreditation_account_credit_id = fields.Many2one(
-        "account.account",
-        "Ri.Ba. bank account",
-        default=_get_accreditation_account_credit_id,
+    accreditation_account_id = fields.Many2one(
+        "account.account", "Ri.Ba. bank account", default=_get_accreditation_account_id
     )
     accreditation_amount = fields.Float(
         "Credit amount", default=_get_accreditation_amount
     )
-    accreditation_account_debit_id = fields.Many2one(
+    bank_account_id = fields.Many2one(
         "account.account",
         "Bank account",
         domain=[("internal_type", "=", "liquidity")],
-        default=_get_accreditation_account_debit_id,
+        default=_get_bank_account_id,
     )
     bank_amount = fields.Float("Paid amount")
     bank_expense_account_id = fields.Many2one(
@@ -77,8 +75,8 @@
         wizard = self
         if (
             not wizard.accreditation_journal_id
-            or not wizard.accreditation_account_credit_id
-            or not wizard.accreditation_account_debit_id
+            or not wizard.accreditation_account_id
+            or not wizard.bank_account_id
             or not wizard.bank_expense_account_id
         ):
             raise UserError(_("Every account is mandatory"))
@@ -91,7 +89,7 @@
                     0,
                     {
                         "name": _("Credit"),
-                        "account_id": wizard.accreditation_account_credit_id.id,
+                        "account_id": wizard.accreditation_account_id.id,
                         "credit": wizard.accreditation_amount,
                         "debit": 0.0,
                     },
@@ -101,7 +99,7 @@
                     0,
                     {
                         "name": _("Bank"),
-                        "account_id": wizard.accreditation_account_debit_id.id,
+                        "account_id": wizard.bank_account_id.id,
                         "debit": wizard.bank_amount,
                         "credit": 0.0,
                     },
@@ -122,7 +120,6 @@
                 ),
             )
         move = move_model.create(move_vals)
-        move.post()
         distinta.write({"accreditation_move_id": move.id})
         distinta_model.browse(active_id).signal_workflow("accredited")
         return {
```

### `l10n_it_ricevute_bancarie/wizard/wizard_riba_file_export.py`

```diff
--- A/l10n_it_ricevute_bancarie/wizard/wizard_riba_file_export.py
+++ B/l10n_it_ricevute_bancarie/wizard/wizard_riba_file_export.py
@@ -1,16 +1,10 @@
 import base64
 import datetime
-import logging
 from odoo import _
 from odoo import fields
 from odoo import models
 from odoo.exceptions import UserError
 import re
-_logger = logging.getLogger(__name__)
-try:
-    from unidecode import unidecode
-except ImportError as err:
-    _logger.debug(err)
 class RibaFileExport(models.TransientModel):
     """
     ***************************************************************************
@@ -129,14 +123,14 @@
         cap_citta_creditore,
         ref_creditore,
     ):
-        self._creditore = unidecode(ragione_soc1_creditore).ljust(24)
+        self._creditore = ragione_soc1_creditore.ljust(24)
         return (
             " 20"
             + str(self._progressivo).rjust(7, "0")
             + self._creditore[0:24]
-            + unidecode(indirizzo_creditore).ljust(24)[0:24]
-            + unidecode(cap_citta_creditore).ljust(24)[0:24]
-            + unidecode(ref_creditore).ljust(24)[0:24]
+            + indirizzo_creditore.ljust(24)[0:24]
+            + cap_citta_creditore.ljust(24)[0:24]
+            + ref_creditore.ljust(24)[0:24]
             + " " * 14
             + "\r\n"
         )
@@ -144,7 +138,7 @@
         return (
             " 30"
             + str(self._progressivo).rjust(7, "0")
-            + unidecode(nome_debitore).ljust(60)[0:60]
+            + nome_debitore.ljust(60)[0:60]
             + codice_fiscale_debitore.ljust(16, " ")
             + " " * 34
             + "\r\n"
@@ -163,17 +157,17 @@
         return (
             " 40"
             + str(self._progressivo).rjust(7, "0")
-            + unidecode(indirizzo_debitore).ljust(30)[0:30]
+            + indirizzo_debitore.ljust(30)[0:30]
             + str(cap_debitore).rjust(5, "0")
-            + unidecode(self._comune_provincia_debitor)
-            + unidecode(descrizione_domiciliataria).ljust(50)[0:50]
+            + self._comune_provincia_debitor
+            + descrizione_domiciliataria.ljust(50)[0:50]
             + "\r\n"
         )
     def _Record50(
         self, importo_debito, invoice_ref, data_invoice, partita_iva_creditore
     ):
         self._descrizione = (
-            "RIF.FATT.N. "
+            "PER LA FATTURA N. "
             + invoice_ref
             + " DEL "
             + data_invoice
@@ -194,12 +188,19 @@
             " 51"
             + str(self._progressivo).rjust(7, "0")
             + str(numero_ricevuta_creditore).rjust(10, "0")
-            + unidecode(self._creditore)[0:20]
+            + self._creditore[0:20]
             + " " * 80
             + "\r\n"
         )
     def _Record70(self):
-        return " 70" + str(self._progressivo).rjust(7, "0") + " " * 110 + "\r\n"
+        return (
+            " 70"
+            + str(self._progressivo).rjust(7, "0")
+            + " " * 91
+            + self.env.user.company_id.riba_payment_response
+            + " " * 18
+            + "\r\n"
+        )
     def _RecordEF(self):
         return (
             " EF"
```

### `l10n_it_ricevute_bancarie/wizard/wizard_riba_issue.py`

```diff
--- A/l10n_it_ricevute_bancarie/wizard/wizard_riba_issue.py
+++ B/l10n_it_ricevute_bancarie/wizard/wizard_riba_issue.py
@@ -37,9 +37,7 @@
         }
         rd_id = riba_list.create(rd).id
         grouped_lines = {}
-        move_lines = move_line_obj
-        for id in self._context["active_ids"]:
-            move_lines += move_line_obj.browse(id)
+        move_lines = move_line_obj.search([("id", "in", self._context["active_ids"])])
         for move_line in move_lines:
             if move_line.partner_id.group_riba:
                 if not grouped_lines.get(
```

### `l10n_it_ricevute_bancarie/wizard/wizard_unsolved.py`

```diff
--- A/l10n_it_ricevute_bancarie/wizard/wizard_unsolved.py
+++ B/l10n_it_ricevute_bancarie/wizard/wizard_unsolved.py
@@ -10,6 +10,11 @@
             "unsolved_journal_id"
         )
     @api.model
+    def _get_effects_account_id(self):
+        return self.env["riba.configuration"].get_default_value_by_list_line(
+            "acceptance_account_id"
+        )
+    @api.model
     def _get_effects_amount(self):
         if not self.env.context.get("active_id", False):
             return False
@@ -17,19 +22,24 @@
             self.env["riba.distinta.line"].browse(self.env.context["active_id"]).amount
         )
     @api.model
-    def _get_overdue_account_debit_id(self):
+    def _get_riba_bank_account_id(self):
         return self.env["riba.configuration"].get_default_value_by_list_line(
-            "overdue_account_debit_id"
+            "accreditation_account_id"
         )
     @api.model
-    def _get_overdue_account_credit_id(self):
+    def _get_overdue_effects_account_id(self):
         return self.env["riba.configuration"].get_default_value_by_list_line(
-            "liquidity_account_id"
+            "overdue_effects_account_id"
+        )
+    @api.model
+    def _get_bank_account_id(self):
+        return self.env["riba.configuration"].get_default_value_by_list_line(
+            "bank_account_id"
         )
     @api.model
     def _get_bank_expense_account_id(self):
         return self.env["riba.configuration"].get_default_value_by_list_line(
-            "overdue_expenses_account_id"
+            "protest_charge_account_id"
         )
     _name = "riba.unsolved"
     unsolved_journal_id = fields.Many2one(
@@ -38,21 +48,34 @@
         domain=[("type", "=", "bank")],
         default=_get_unsolved_journal_id,
     )
+    effects_account_id = fields.Many2one(
+        "account.account",
+        "Effects account",
+        domain=[("internal_type", "=", "receivable")],
+        default=_get_effects_account_id,
+    )
     effects_amount = fields.Float("Effects amount", default=_get_effects_amount)
+    riba_bank_account_id = fields.Many2one(
+        "account.account", "Ri.Ba. bank account", default=_get_riba_bank_account_id
+    )
     riba_bank_amount = fields.Float("Ri.Ba. bank amount", default=_get_effects_amount)
-    overdue_account_debit_id = fields.Many2one(
+    overdue_effects_account_id = fields.Many2one(
         "account.account",
-        "Overdue Receivable account (debit)",
+        "Overdue Effects account",
         domain=[("internal_type", "=", "receivable")],
-        default=_get_overdue_account_debit_id,
+        default=_get_overdue_effects_account_id,
+    )
+    overdue_effects_amount = fields.Float(
+        "Overdue Effects amount", default=_get_effects_amount
     )
-    overdue_account_credit_id = fields.Many2one(
+    bank_account_id = fields.Many2one(
         "account.account",
-        "Overdue Bank account (credit)",
-        default=_get_overdue_account_credit_id,
+        "Bank account",
+        domain=[("internal_type", "=", "liquidity")],
+        default=_get_bank_account_id,
     )
-    bank_amount = fields.Float("Taken amount", required=True)
-    overdue_expenses_account_id = fields.Many2one(
+    bank_amount = fields.Float("Taken amount")
+    bank_expense_account_id = fields.Many2one(
         "account.account", "Bank Expenses account", default=_get_bank_expense_account_id
     )
     expense_amount = fields.Float("Expenses amount")
@@ -70,13 +93,17 @@
         if not active_id:
             raise UserError(_("No active ID found"))
         move_model = self.env["account.move"]
+        invoice_model = self.env["account.invoice"]
+        move_line_model = self.env["account.move.line"]
         distinta_line = self.env["riba.distinta.line"].browse(active_id)
         wizard = self
         if (
             not wizard.unsolved_journal_id
-            or not wizard.overdue_account_debit_id
-            or not wizard.overdue_account_credit_id
-            or (not wizard.overdue_expenses_account_id and wizard.expense_amount)
+            or not wizard.effects_account_id
+            or not wizard.riba_bank_account_id
+            or not wizard.overdue_effects_account_id
+            or not wizard.bank_account_id
+            or not wizard.bank_expense_account_id
         ):
             raise UserError(_("Every account is mandatory"))
         move_vals = {
@@ -88,9 +115,30 @@
                     0,
                     0,
                     {
+                        "name": _("Effects"),
+                        "account_id": wizard.effects_account_id.id,
+                        "partner_id": distinta_line.partner_id.id,
+                        "credit": wizard.effects_amount,
+                        "debit": 0.0,
+                    },
+                ),
+                (
+                    0,
+                    0,
+                    {
+                        "name": _("Ri.Ba. Bank"),
+                        "account_id": wizard.riba_bank_account_id.id,
+                        "debit": wizard.riba_bank_amount,
+                        "credit": 0.0,
+                    },
+                ),
+                (
+                    0,
+                    0,
+                    {
                         "name": _("Overdue Effects"),
-                        "account_id": wizard.overdue_account_debit_id.id,
-                        "debit": wizard.effects_amount,
+                        "account_id": wizard.overdue_effects_account_id.id,
+                        "debit": wizard.overdue_effects_amount,
                         "credit": 0.0,
                         "partner_id": distinta_line.partner_id.id,
                         "date_maturity": distinta_line.due_date,
@@ -100,11 +148,10 @@
                     0,
                     0,
                     {
-                        "name": _("Ri.Ba. Bank"),
-                        "account_id": wizard.overdue_account_credit_id.id,
-                        "debit": 0.0,
+                        "name": _("Bank"),
+                        "account_id": wizard.bank_account_id.id,
                         "credit": wizard.bank_amount,
-                        "partner_id": distinta_line.partner_id.id,
+                        "debit": 0.0,
                     },
                 ),
             ],
@@ -116,46 +163,46 @@
                     0,
                     {
                         "name": _("Expenses"),
-                        "account_id": wizard.overdue_expenses_account_id.id,
+                        "account_id": wizard.bank_expense_account_id.id,
                         "debit": wizard.expense_amount,
                         "credit": 0.0,
-                        "partner_id": distinta_line.partner_id.id,
                     },
                 ),
             )
         move = move_model.create(move_vals)
         move.post()
-        if (
-            wizard.overdue_account_debit_id
-            == distinta_line.move_line_ids[0].move_line_id.account_id
-        ):
-            for line in move.line_ids:
-                if line.name == _("Overdue Effects"):
-                    overdue_line_id = line.id
-                    break
-            for line_dist in distinta_line.move_line_ids:
-                line_ids = [
-                    line_dist.move_line_id.id,
-                    overdue_line_id,
-                ]
-                self.env["account.move.line"].browse(line_ids).remove_move_reconcile()
-            for acceptance_move_line in distinta_line.acceptance_move_id.line_ids:
-                if (
-                    acceptance_move_line.account_id.id
-                    == wizard.overdue_account_debit_id.id
-                ):
-                    line_ids = [
-                        overdue_line_id,
-                        acceptance_move_line.id,
-                    ]
-                    break
-            self.env["account.move.line"].browse(line_ids).reconcile()
+        to_be_reconciled = []
+        for move_line in move.line_ids:
+            if move_line.account_id.id == wizard.overdue_effects_account_id.id:
+                for riba_move_line in distinta_line.move_line_ids:
+                    invoice_ids = []
+                    if riba_move_line.move_line_id.invoice_id:
+                        invoice_ids = [riba_move_line.move_line_id.invoice_id.id]
+                    elif riba_move_line.move_line_id.unsolved_invoice_ids:
+                        invoice_ids = [
+                            i.id
+                            for i in riba_move_line.move_line_id.unsolved_invoice_ids
+                        ]
+                    invoice_model.browse(invoice_ids).write(
+                        {
+                            "unsolved_move_line_ids": [(4, move_line.id)],
+                        }
+                    )
+            if move_line.account_id.id == wizard.effects_account_id.id:
+                to_be_reconciled.append(move_line.id)
+        for acceptance_move_line in distinta_line.acceptance_move_id.line_ids:
+            if acceptance_move_line.account_id.id == wizard.effects_account_id.id:
+                to_be_reconciled.append(acceptance_move_line.id)
         distinta_line.write(
             {
                 "unsolved_move_id": move.id,
+                "state": "unsolved",
             }
         )
-        distinta_line.riba_line_set_state("unsolved")
+        to_be_reconciled_lines = move_line_model.with_context(
+            {"unsolved_reconciliation": True}
+        ).browse(to_be_reconciled)
+        to_be_reconciled_lines.reconcile()
         distinta_line.distinta_id.signal_workflow("unsolved")
         return {
             "name": _("Unsolved Entry"),
```

### `l10n_it_split_payment/__init__.py`

```diff
--- A/l10n_it_split_payment/__init__.py
+++ B/l10n_it_split_payment/__init__.py
@@ -1,2 +1 @@
 from . import models
-from ._check4deps_ import check_4_depending
```

### `l10n_it_split_payment/__manifest__.py`

```diff
--- A/l10n_it_split_payment/__manifest__.py
+++ B/l10n_it_split_payment/__manifest__.py
@@ -1,25 +1,15 @@
 {
     "name": "Split Payment",
-    "version": "10.0.1.1.4",
+    "version": "10.0.1.1.0",
     "category": "Localization/Italy",
-    "summary": "Italian Split Payment Management",
-    "author": (
-        "Abstract,Agile Business Group,Odoo Community Association (OCA)"
-        ",SHS-AV s.r.l."
-    ),
-    "website": "https://www.zeroincombenze.it/fatturazione-elettronica",
-    "development_status": "Beta",
+    "summary": "Split Payment",
+    "author": "Abstract, Agile Business Group, " "Odoo Community Association (OCA)",
+    "website": "https://github.com/OCA/l10n-italy",
     "license": "AGPL-3",
-    "depends": [
-        "account",
-        "l10n_it_account",
-    ],
-    "version_depends": ["l10n_it_account>=10.0.1.2.13"],
+    "depends": ["account"],
     "data": [
         "views/account_view.xml",
         "views/config_view.xml",
     ],
-    "maintainer": "Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>",
     "installable": True,
-    "pre_init_hook": "check_4_depending",
 }
```

### `l10n_it_split_payment/models/__init__.py`

```diff
--- A/l10n_it_split_payment/models/__init__.py
+++ B/l10n_it_split_payment/models/__init__.py
@@ -1,3 +1,3 @@
-from . import account_fiscal_position
-from . import account_invoice
+from . import account
+from . import account_tax
 from . import config
```

### `l10n_it_split_payment/models/config.py`

```diff
--- A/l10n_it_split_payment/models/config.py
+++ B/l10n_it_split_payment/models/config.py
@@ -7,11 +7,6 @@
         string="Split Payment Write-off Account",
         help="Account used to write off the VAT amount",
     )
-    sp_tax_id = fields.Many2one(
-        "account.tax",
-        string="Split Payment Write-off tax",
-        help="Account used to write off the VAT amount",
-    )
 class AccountConfigSettings(models.TransientModel):
     _inherit = "account.config.settings"
     sp_account_id = fields.Many2one(
@@ -19,8 +14,3 @@
         string="Split Payment Write-off account",
         help="Account used to write off the VAT amount",
     )
-    sp_tax_id = fields.Many2one(
-        related="company_id.sp_tax_id",
-        string="Split Payment Write-off tax",
-        help="Account used to write off the VAT amount",
-    )
```

### `l10n_it_split_payment/tests/test_splitpayment.py`

```diff
--- A/l10n_it_split_payment/tests/test_splitpayment.py
+++ B/l10n_it_split_payment/tests/test_splitpayment.py
@@ -1,5 +1,4 @@
 from odoo.addons.account.tests.account_test_users import AccountTestUsers
-from odoo.tools.translate import _
 class TestSP(AccountTestUsers):
     def setUp(self):
         super(TestSP, self).setUp()
@@ -8,32 +7,42 @@
         self.term_model = self.env["account.payment.term"]
         self.inv_line_model = self.env["account.invoice.line"]
         self.fp_model = self.env["account.fiscal.position"]
-        self.company = self.env.ref("base.main_company")
-        self.company.sp_account_id = self.env["account.account"].search(
-            [
-                (
-                    "user_type_id",
-                    "=",
-                    self.env.ref("account.data_account_type_current_assets").id,
-                )
-            ],
-            limit=1,
+        self.tax22sp = self.tax_model.create(
+            {
+                "name": "22% SP",
+                "amount": 22,
+            }
         )
         self.tax22 = self.tax_model.create(
             {
                 "name": "22%",
                 "amount": 22,
-                "account_id": self.company.sp_account_id.id,
-                "refund_account_id": self.company.sp_account_id.id,
             }
         )
         self.sp_fp = self.fp_model.create(
             {
                 "name": "Split payment",
                 "split_payment": True,
+                "tax_ids": [
+                    (
+                        0,
+                        0,
+                        {"tax_src_id": self.tax22.id, "tax_dest_id": self.tax22sp.id},
+                    )
+                ],
             }
         )
-        self.company.sp_tax_id = self.tax22
+        self.company = self.env.ref("base.main_company")
+        self.company.sp_account_id = self.env["account.account"].search(
+            [
+                (
+                    "user_type_id",
+                    "=",
+                    self.env.ref("account.data_account_type_current_assets").id,
+                )
+            ],
+            limit=1,
+        )
         account_user_type = self.env.ref("account.data_account_type_receivable")
         self.a_recv = self.account_model.sudo(self.account_manager.id).create(
             dict(
@@ -87,6 +96,7 @@
             [("date_invoice", "!=", False)], order="date_invoice desc", limit=1
         ).date_invoice
     def test_invoice(self):
+        self.assertTrue(self.tax22sp.is_split_payment)
         invoice = self.invoice_model.create(
             {
                 "date_invoice": self.recent_date,
@@ -103,7 +113,7 @@
                             "account_id": self.a_sale.id,
                             "quantity": 1,
                             "price_unit": 100,
-                            "invoice_line_tax_ids": [(6, 0, {self.tax22.id})],
+                            "invoice_line_tax_ids": [(6, 0, {self.tax22sp.id})],
                         },
                     )
                 ],
@@ -111,27 +121,22 @@
         )
         self.assertTrue(invoice.split_payment)
         invoice.action_invoice_open()
-        self.assertEqual(invoice.amount_sp, -22)
-        self.assertEqual(invoice.amount_total, 122)
+        self.assertEqual(invoice.amount_sp, 22)
+        self.assertEqual(invoice.amount_total, 100)
         self.assertEqual(invoice.residual, 100)
-        self.assertEqual(invoice.amount_tax, 22)
-        test_res = {
-            self.a_recv.id: {"debit": 122, "credit": 22},
-            self.company.sp_account_id.id: {"debit": 22, "credit": 22},
-        }
+        self.assertEqual(invoice.amount_tax, 0)
+        vat_line = False
+        credit_line = False
         for line in invoice.move_id.line_ids:
-            if line.account_id.id in test_res:
-                if line.debit == test_res[line.account_id.id]["debit"]:
-                    test_res[line.account_id.id]["debit"] = -1
-                elif line.credit == test_res[line.account_id.id]["credit"]:
-                    test_res[line.account_id.id]["credit"] = -1
-                else:
-                    raise AssertionError("Invalid invoice line!")
-        for id in test_res:
-            if test_res[id]["debit"] != -1:
-                raise AssertionError("Debit invoice line not found!")
-            elif test_res[id]["credit"] != -1:
-                raise AssertionError("Credit invoice line not found!")
+            if line.account_id.id == self.company.sp_account_id.id:
+                vat_line = True
+                self.assertEqual(line.debit, 22)
+            if line.account_id.id == self.a_recv.id:
+                credit_line = True
+                self.assertEqual(line.debit, 100)
+        self.assertTrue(vat_line)
+        self.assertTrue(credit_line)
+        invoice.action_cancel()
         invoice2 = self.invoice_model.create(
             {
                 "partner_id": self.env.ref("base.res_partner_3").id,
@@ -148,36 +153,28 @@
                             "account_id": self.a_sale.id,
                             "quantity": 1,
                             "price_unit": 100,
-                            "invoice_line_tax_ids": [(6, 0, {self.tax22.id})],
+                            "invoice_line_tax_ids": [(6, 0, {self.tax22sp.id})],
                         },
                     )
                 ],
             }
         )
         invoice2.action_invoice_open()
-        self.assertEqual(invoice2.amount_sp, -22)
-        self.assertEqual(invoice2.amount_total, 122)
+        self.assertEqual(invoice2.amount_sp, 22)
+        self.assertEqual(invoice2.amount_total, 100)
         self.assertEqual(invoice2.residual, 100)
-        self.assertEqual(invoice2.amount_tax, 22)
-        vat_line_count = 0
+        self.assertEqual(invoice2.amount_tax, 0)
+        vat_line = False
         credit_line_count = 0
         for line in invoice2.move_id.line_ids:
             if line.account_id.id == self.company.sp_account_id.id:
-                vat_line_count += 1
-                if line.debit:
-                    self.assertEqual(line.debit, 22)
-                else:
-                    self.assertEqual(line.credit, 22)
+                vat_line = True
+                self.assertEqual(line.debit, 22)
             if line.account_id.id == self.a_recv.id:
                 credit_line_count += 1
-                if line.name == _("Split Payment Write Off"):
-                    self.assertEqual(line.credit, 22)
-                elif line.name == "Importo + IVA split-payment":
-                    self.assertEqual(line.debit, 72)
-                else:
-                    self.assertEqual(line.debit, 50)
-        self.assertEqual(vat_line_count, 2)
-        self.assertEqual(credit_line_count, 3)
+                self.assertEqual(line.debit, 50)
+        self.assertTrue(vat_line)
+        self.assertEqual(credit_line_count, 2)
         invoice3 = self.invoice_model.create(
             {
                 "date_invoice": self.recent_date,
@@ -195,7 +192,7 @@
                             "account_id": self.a_sale.id,
                             "quantity": 1,
                             "price_unit": 100,
-                            "invoice_line_tax_ids": [(6, 0, {self.tax22.id})],
+                            "invoice_line_tax_ids": [(6, 0, {self.tax22sp.id})],
                         },
                     )
                 ],
@@ -203,19 +200,18 @@
         )
         self.assertTrue(invoice3.split_payment)
         invoice3.action_invoice_open()
-        self.assertEqual(invoice3.amount_sp, -22)
-        self.assertEqual(invoice3.amount_total, 122)
+        self.assertEqual(invoice3.amount_sp, 22)
+        self.assertEqual(invoice3.amount_total, 100)
         self.assertEqual(invoice3.residual, 100)
-        self.assertEqual(invoice3.amount_tax, 22)
-        test_res = {
-            self.a_recv.id: {"debit": 22, "credit": 122},
-            self.company.sp_account_id.id: {"debit": 22, "credit": 22},
-        }
+        self.assertEqual(invoice3.amount_tax, 0)
+        vat_line = False
+        credit_line = False
         for line in invoice3.move_id.line_ids:
-            if line.account_id.id in test_res:
-                if line.debit == test_res[line.account_id.id]["debit"]:
-                    test_res[line.account_id.id]["debit"] = -1
-                elif line.credit == test_res[line.account_id.id]["credit"]:
-                    test_res[line.account_id.id]["credit"] = -1
-                else:
-                    raise AssertionError("Invalid invoice line!")
+            if line.account_id.id == self.company.sp_account_id.id:
+                vat_line = True
+                self.assertEqual(line.credit, 22)
+            if line.account_id.id == self.a_recv.id:
+                credit_line = True
+                self.assertEqual(line.credit, 100)
+        self.assertTrue(vat_line)
+        self.assertTrue(credit_line)
```

### `l10n_it_vat_registries/__manifest__.py`

```diff
--- A/l10n_it_vat_registries/__manifest__.py
+++ B/l10n_it_vat_registries/__manifest__.py
@@ -1,14 +1,13 @@
 {
     "name": "ITA - Registri IVA",
-    "version": "10.0.1.3.2",
+    "version": "10.0.1.3.1",
     "category": "Localization/Italy",
     "author": "Agile Business Group, Odoo Community Association (OCA)" ", LinkIt Srl",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "http://www.agilebg.com",
     "license": "AGPL-3",
     "development_status": "Production/Stable",
     "depends": [
         "base_setup",
-        "l10n_it_ade",
         "account",
         "l10n_it_account",
         "report",
```

### `l10n_it_vat_registries/models/vat_registry.py`

```diff
--- A/l10n_it_vat_registries/models/vat_registry.py
+++ B/l10n_it_vat_registries/models/vat_registry.py
@@ -43,77 +43,49 @@
         return self.env["account.invoice"].search([("move_id", "=", move.id)])
     def _get_move_line(self, move, data):
         return [move_line for move_line in move.line_ids]
-    def _tax_amounts_by_tax_id(
-        self, move, move_lines, registry_type, split_payment=None
-    ):
-        def _parse_tax(tax, move_line, registry_type, res):
+    def _tax_amounts_by_tax_id(self, move, move_lines, registry_type):
+        res = {}
+        for move_line in move_lines:
             set_cee_absolute_value = False
-            tax_id = tax.id
-            if (
-                not move_line.tax_line_id
-                and tax.parent_tax_ids
-                and len(tax.parent_tax_ids) == 1
-            ):
-                tax = tax.parent_tax_ids[0]
-            if tax.exclude_from_registries:
-                return 0.0, tax.id, tax.exclude_from_registries
+            if not (move_line.tax_line_id or move_line.tax_ids):
+                continue
+            if move_line.tax_ids and len(move_line.tax_ids) != 1:
+                raise UserError(
+                    _("Move line %s has too many base taxes") % move_line.name
+                )
+            if move_line.tax_ids:
+                tax = move_line.tax_ids[0]
+                is_base = True
+            else:
+                tax = move_line.tax_line_id
+                is_base = False
             if (registry_type == "customer" and tax.cee_type == "sale") or (
                 registry_type == "supplier" and tax.cee_type == "purchase"
             ):
                 set_cee_absolute_value = True
             elif tax.cee_type:
-                return 0.0, tax.id, tax.exclude_from_registries
+                continue
+            if tax.parent_tax_ids and len(tax.parent_tax_ids) == 1:
+                tax = tax.parent_tax_ids[0]
+            if tax.exclude_from_registries:
+                continue
+            if not res.get(tax.id):
+                res[tax.id] = {
+                    "name": tax.name,
+                    "base": 0,
+                    "tax": 0,
+                }
             tax_amount = move_line.debit - move_line.credit
             if set_cee_absolute_value:
                 tax_amount = abs(tax_amount)
-            if "receivable" in move.move_type:
+            if "receivable" in move.move_type or (
+                "payable_refund" == move.move_type and tax_amount > 0
+            ):
                 tax_amount = -tax_amount
-            return tax_amount, tax_id, tax.exclude_from_registries
-        res = {}
-        split_payment = split_payment or {}
-        if split_payment:
-            res[split_payment["sp_tax_id"].id] = {
-                "name": split_payment["sp_tax_id"].name,
-                "base": 0,
-                "tax": 0,
-            }
-        for move_line in move_lines:
-            if not (move_line.tax_line_id or move_line.tax_ids):
-                continue
-            if move_line.tax_line_id:
-                tax = move_line.tax_line_id
-                tax_amount, tax_id, exclude = _parse_tax(
-                    tax, move_line, registry_type, res
-                )
-                if exclude:
-                    continue
-                if tax_id not in res:
-                    res[tax.id] = {
-                        "name": tax.name,
-                        "base": 0,
-                        "tax": 0,
-                    }
-                res[tax.id]["tax"] += tax_amount
-                if split_payment:
-                    res[split_payment["sp_tax_id"].id]["tax"] -= tax_amount
+            if is_base:
+                res[tax.id]["base"] += tax_amount
             else:
-                is_base = True
-                for move_line_tax in move_line.tax_ids:
-                    tax = move_line_tax
-                    tax_amount, tax_id, exclude = _parse_tax(
-                        tax, move_line, registry_type, res
-                    )
-                    if exclude:
-                        continue
-                    if tax_id not in res:
-                        res[tax.id] = {
-                            "name": tax.name,
-                            "base": 0,
-                            "tax": 0,
-                        }
-                    if is_base:
-                        res[tax.id]["base"] += tax_amount
-                        is_base = False
+                res[tax.id]["tax"] += tax_amount
         return res
     def _get_tax_lines(self, move, data):
         """
@@ -128,39 +100,18 @@
         used_taxes = self.env["account.tax"]
         index = 0
         invoice = self._get_invoice_from_move(move)
-        if "refund" in invoice.type:
+        if "refund" in move.move_type:
             invoice_type = "NC"
         else:
-            invoice_type = "FT"
-        if invoice.fiscal_position_id and invoice.fiscal_position_id.split_payment:
-            if not invoice.company_id.sp_account_id:
-                raise UserError(
-                    _(
-                        "Please set 'Split Payment Write-off Account' field in"
-                        " accounting configuration"
-                    )
-                )
-            if not invoice.company_id.sp_tax_id:
-                raise UserError(
-                    _(
-                        "Please set 'Split Payment Write-off Tax' field in"
-                        " accounting configuration"
-                    )
-                )
-            split_payment_params = {
-                "sp_account_id": invoice.company_id.sp_account_id,
-                "sp_tax_id": invoice.company_id.sp_tax_id,
-            }
-        else:
-            split_payment_params = {}
+            invoice_type = "FA"
         move_lines = self._get_move_line(move, data)
         amounts_by_tax_id = self._tax_amounts_by_tax_id(
-            move, move_lines, data["registry_type"], split_payment=split_payment_params
+            move, move_lines, data["registry_type"]
         )
         for tax_id in amounts_by_tax_id:
             tax = self.env["account.tax"].browse(tax_id)
             tax_item = {
-                "tax_code_name": amounts_by_tax_id[tax_id]["name"],
+                "tax_code_name": tax._get_tax_name(),
                 "base": amounts_by_tax_id[tax_id]["base"],
                 "tax": amounts_by_tax_id[tax_id]["tax"],
                 "index": index,
```

### `l10n_it_vat_registries/wizard/print_registro_iva.py`

```diff
--- A/l10n_it_vat_registries/wizard/print_registro_iva.py
+++ B/l10n_it_vat_registries/wizard/print_registro_iva.py
@@ -6,7 +6,6 @@
 from odoo.exceptions import Warning as UserError
 class WizardRegistroIva(models.TransientModel):
     _name = "wizard.registro.iva"
-    _description = "Run VAT registry"
     date_range_id = fields.Many2one("date.range", string="Date range")
     from_date = fields.Date("From date", required=True)
     to_date = fields.Date("To date", required=True)
@@ -14,7 +13,7 @@
         [
             ("customer", "Customer Invoices"),
             ("supplier", "Supplier Invoices"),
-            ("corrispettivi", "Fee"),
+            ("corrispettivi", "Corrispettivi"),
         ],
         "Layout",
         required=True,
@@ -48,7 +47,7 @@
     @api.onchange("from_date")
     def get_year_footer(self):
         if self.from_date:
-            self.year_footer = str(datetime.strptime(self.from_date, "%Y-%m-%d").year)
+            self.year_footer = datetime.strptime(self.from_date, "%Y-%m-%d").year
     @api.onchange("tax_registry_id")
     def on_change_tax_registry_id(self):
         if self.tax_registry_id:
@@ -76,8 +75,6 @@
                 )
             )
         move_ids = self._get_move_ids(wizard)
-        if not move_ids:
-            raise UserError(_("No documents found in the current selection"))
         datas_form = {}
         datas_form["from_date"] = wizard.from_date
         datas_form["to_date"] = wizard.to_date
```

### `l10n_it_vat_registries_cash_basis/__manifest__.py`

```diff
--- A/l10n_it_vat_registries_cash_basis/__manifest__.py
+++ B/l10n_it_vat_registries_cash_basis/__manifest__.py
@@ -1,11 +1,12 @@
 {
     "name": "Italian Localization - VAT Registries - Cash Basis",
-    "version": "10.0.1.0.0",
+    "version": "10.0.1.0.1",
     "category": "Hidden",
     "author": "LinkIt Srl, Agile Business Group" ", Odoo Community Association (OCA)",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "http://www.linkgroup.it/",
     "license": "LGPL-3",
     "depends": ["l10n_it_vat_registries", "account_tax_cash_basis"],
     "data": [],
-    "installable": False,
+    "installable": True,
+    "auto_install": True,
 }
```

### `l10n_it_vat_registries_cash_basis/wizard/print_registro_iva.py`

```diff
--- A/l10n_it_vat_registries_cash_basis/wizard/print_registro_iva.py
+++ B/l10n_it_vat_registries_cash_basis/wizard/print_registro_iva.py
@@ -90,7 +90,10 @@
         wizard = self
         cash_move_ids = {}
         move_ids = []
-        move_ids, cash_move_ids = self._get_cash_basis_move_ids(wizard)
+        if self.env.user.company_id.tax_cash_basis_journal_id:
+            move_ids, cash_move_ids = self._get_cash_basis_move_ids(wizard)
+        else:
+            move_ids = super(WizardRegistroIva, self)._get_move_ids(wizard)
         if not move_ids:
             raise UserError(_("No documents found in the current selection"))
         datas_form = {}
@@ -99,6 +102,7 @@
         datas_form["journal_ids"] = [j.id for j in wizard.journal_ids]
         datas_form["fiscal_page_base"] = wizard.fiscal_page_base
         datas_form["registry_type"] = wizard.layout_type
+        datas_form["year_footer"] = wizard.year_footer
         datas_form["cash_move_ids"] = cash_move_ids
         lang_code = self.env.user.company_id.partner_id.lang
         lang = self.env["res.lang"]
```

### `l10n_it_website_sale_corrispettivi/__init__.py`

```diff
--- A/l10n_it_website_sale_corrispettivi/__init__.py
+++ B/l10n_it_website_sale_corrispettivi/__init__.py
@@ -1 +1,2 @@
 from . import controllers
+from . import models
```

### `l10n_it_website_sale_corrispettivi/__manifest__.py`

```diff
--- A/l10n_it_website_sale_corrispettivi/__manifest__.py
+++ B/l10n_it_website_sale_corrispettivi/__manifest__.py
@@ -2,14 +2,13 @@
     "name": "Italian localization - Website Sale Corrispettivi",
     "category": "e-commerce",
     "author": "Agile Business Group," "Odoo Community Association (OCA)",
-    "version": "10.0.1.1.0",
+    "version": "10.0.1.1.1",
     "license": "AGPL-3",
-    "website": (
-        "https://github.com/OCA/l10n-italy" "/l10n_it_website_sale_corrispettivi"
-    ),
+    "website": "https://github.com/OCA/l10n-italy/tree/10.0/"
+    "l10n_it_website_sale_corrispettivi",
     "depends": ["website_sale", "l10n_it_corrispettivi_sale"],
     "data": [
         "views/templates.xml",
     ],
-    "installable": False,
+    "installable": True,
 }
```

### `l10n_it_website_sale_fiscalcode/__manifest__.py`

```diff
--- A/l10n_it_website_sale_fiscalcode/__manifest__.py
+++ B/l10n_it_website_sale_fiscalcode/__manifest__.py
@@ -2,12 +2,13 @@
     "name": "Website Sale FiscalCode",
     "category": "e-commerce",
     "author": "Agile Business Group," "Odoo Community Association (OCA)",
-    "version": "10.0.1.0.1",
+    "version": "10.0.1.0.2",
     "license": "LGPL-3",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "http://www.agilebg.com",
     "depends": ["website_sale", "l10n_it_fiscalcode"],
     "data": [
         "views/templates.xml",
     ],
     "installable": True,
+    "auto_install": True,
 }
```

### `l10n_it_withholding_tax/__init__.py`

```diff
--- A/l10n_it_withholding_tax/__init__.py
+++ B/l10n_it_withholding_tax/__init__.py
@@ -1,2 +1 @@
 from . import models
-from ._check4deps_ import check_4_depending
```

### `l10n_it_withholding_tax/__manifest__.py`

```diff
--- A/l10n_it_withholding_tax/__manifest__.py
+++ B/l10n_it_withholding_tax/__manifest__.py
@@ -1,22 +1,11 @@
 {
     "name": "Italian Withholding Tax",
-    "version": "10.0.1.2.10",
+    "version": "10.0.2.0.1",
     "category": "Account",
-    "summary": "Italian Withholding Tax",
-    "author": (
-        "Odoo Community Association (OCA) and other subjects,Open Force"
-        ",Agile Business Group sagl,SHS-AV s.r.l."
-    ),
-    "website": "https://www.zeroincombenze.it/fatturazione-elettronica",
-    "development_status": "Beta",
+    "author": "Openforce, Odoo Italia Network, " "Odoo Community Association (OCA)",
+    "website": "https://www.odoo-italia.net/",
     "license": "AGPL-3",
-    "depends": [
-        "account",
-        "l10n_it_account",
-        "l10n_it_causali_pagamento",
-        "l10n_it_einvoice_base",
-    ],
-    "version_depends": ["l10n_it_account>=10.0.1.2.12"],
+    "depends": ["account"],
     "data": [
         "views/account.xml",
         "views/withholding_tax.xml",
@@ -24,7 +13,5 @@
         "workflow.xml",
         "security/security.xml",
     ],
-    "maintainer": "Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>",
     "installable": True,
-    "pre_init_hook": "check_4_depending",
 }
```

### `l10n_it_withholding_tax/models/__init__.py`

```diff
--- A/l10n_it_withholding_tax/models/__init__.py
+++ B/l10n_it_withholding_tax/models/__init__.py
@@ -1,3 +1,2 @@
-from . import account_invoice
-from . import account_move
+from . import account
 from . import withholding_tax
```

### `l10n_it_withholding_tax/models/withholding_tax.py`

```diff
--- A/l10n_it_withholding_tax/models/withholding_tax.py
+++ B/l10n_it_withholding_tax/models/withholding_tax.py
@@ -29,17 +29,10 @@
             self.tax = 0
             self.base = 1
     def _default_wt_journal(self):
-        misc_journal = self.env["account.journal"].search([("code", "=", _("MISC"))])
+        misc_journal = self.env["account.journal"].search([("code", "=", "MISC")])
         if misc_journal:
             return misc_journal[0].id
         return False
-    def _get_journal_domain(self):
-        ids = []
-        for journal in self.env["account.journal"].search(
-            [("type", "not in", ["sale", "purchase"])]
-        ):
-            ids.append(journal.id)
-        return [("id", "in", ids)]
     active = fields.Boolean("Active", default=True)
     company_id = fields.Many2one(
         "res.company",
@@ -66,7 +59,6 @@
         help="Journal used at invoice payment to register withholding tax",
         default=lambda self: self._default_wt_journal(),
         required=True,
-        domain=lambda self: self._get_journal_domain(),
     )
     payment_term = fields.Many2one(
         "account.payment.term", "Payment Terms", required=True
@@ -76,10 +68,6 @@
     rate_ids = fields.One2many(
         "withholding.tax.rate", "withholding_tax_id", "Rates", required=True
     )
-    causale_pagamento_id = fields.Many2one(
-        "causale.pagamento", string="Causale pagamento"
-    )
-    welfare_fund_type_id = fields.Many2one("welfare.fund.type", "Welfare Fund Type")
     wt_types = fields.Selection(
         [
             ("enasarco", "Enasarco tax"),
@@ -182,7 +170,6 @@
     """
     _name = "withholding.tax.statement"
     _description = "Withholding Tax Statement"
-    _order = "id desc"
     @api.multi
     @api.depends("move_ids.amount", "move_ids.state", "move_ids.reconcile_partial_id")
     def _compute_total(self):
@@ -196,31 +183,45 @@
             statement.amount = tot_wt_amount
             statement.amount_paid = tot_wt_amount_paid
     date = fields.Date("Date")
+    wt_type = fields.Selection(
+        [
+            ("in", "In"),
+            ("out", "Out"),
+        ],
+        "Type",
+        store=True,
+        compute="_compute_type",
+    )
     move_id = fields.Many2one("account.move", "Account move", ondelete="cascade")
     invoice_id = fields.Many2one("account.invoice", "Invoice", ondelete="cascade")
     partner_id = fields.Many2one("res.partner", "Partner")
     withholding_tax_id = fields.Many2one("withholding.tax", string="Withholding Tax")
     company_id = fields.Many2one(
-        "res.company",
-        string="Company",
-        related="withholding_tax_id.company_id",
+        "res.company", string="Company", related="withholding_tax_id.company_id"
     )
     base = fields.Float("Base")
     tax = fields.Float("Tax")
     amount = fields.Float(
-        string="WT amount applied",
-        store=True,
-        readonly=True,
-        compute="_compute_total",
+        string="WT amount applied", store=True, readonly=True, compute="_compute_total"
     )
     amount_paid = fields.Float(
-        string="WT amount paid",
-        store=True,
-        readonly=True,
-        compute="_compute_total",
+        string="WT amount paid", store=True, readonly=True, compute="_compute_total"
     )
     move_ids = fields.One2many("withholding.tax.move", "statement_id", "Moves")
     display_name = fields.Char(compute="_compute_display_name")
+    @api.depends("move_id.line_ids.account_id.user_type_id.type")
+    def _compute_type(self):
+        for st in self:
+            if st.move_id:
+                domain = [
+                    ("move_id", "=", st.move_id.id),
+                    ("account_id.user_type_id.type", "=", "payable"),
+                ]
+                lines = self.env["account.move.line"].search(domain)
+                if lines:
+                    st.wt_type = "in"
+                else:
+                    st.wt_type = "out"
     def get_wt_competence(self, amount_reconcile):
         dp_obj = self.env["decimal.precision"]
         amount_wt = 0
@@ -239,8 +240,7 @@
                     )
                     base = round(amount_base * wt_inv.base_coeff, 5)
                     amount_wt = round(
-                        base * wt_inv.tax_coeff,
-                        dp_obj.precision_get("Account"),
+                        base * wt_inv.tax_coeff, dp_obj.precision_get("Account")
                     )
                 if st.invoice_id.type in ["in_refund", "out_refund"]:
                     amount_wt = -1 * amount_wt
@@ -252,11 +252,11 @@
         self.display_name = self.partner_id.name + " - " + self.withholding_tax_id.name
 class WithholdingTaxMove(models.Model):
     """
-    The Withholding tax moves are created at the payment of invoice
+    The Withholding tax moves are created at the payment of invoice using
+    voucher
     """
     _name = "withholding.tax.move"
     _description = "Withholding Tax Move"
-    _order = "id desc"
     state = fields.Selection(
         [
             ("due", "Due"),
@@ -268,11 +268,18 @@
         default="due",
     )
     statement_id = fields.Many2one("withholding.tax.statement", "Statement")
+    wt_type = fields.Selection(
+        [
+            ("in", "In"),
+            ("out", "Out"),
+        ],
+        "Type",
+        store=True,
+        related="statement_id.wt_type",
+    )
     date = fields.Date("Date Competence")
     reconcile_partial_id = fields.Many2one(
-        "account.partial.reconcile",
-        "Reconcile Partial",
-        ondelete="cascade",
+        "account.partial.reconcile", "Reconcile Partial", ondelete="cascade"
     )
     payment_line_id = fields.Many2one(
         "account.move.line", "Payment Line", ondelete="cascade"
@@ -288,9 +295,7 @@
     )
     withholding_tax_id = fields.Many2one("withholding.tax", "Withholding Tax")
     company_id = fields.Many2one(
-        "res.company",
-        string="Company",
-        related="withholding_tax_id.company_id",
+        "res.company", string="Company", related="withholding_tax_id.company_id"
     )
     amount = fields.Float("Amount")
     partner_id = fields.Many2one("res.partner", "Partner")
@@ -300,7 +305,11 @@
     )
     wt_account_move_id = fields.Many2one("account.move", "WT Move", ondelete="cascade")
     display_name = fields.Char(compute="_compute_display_name")
-    @api.multi
+    full_reconcile_id = fields.Many2one(
+        "account.full.reconcile",
+        compute="_compute_full_reconcile_id",
+        string="WT reconciliation",
+    )
     def unlink(self):
         for rec in self:
             if rec.state not in ["due"]:
@@ -320,10 +329,7 @@
             )
         move_vals = {
             "ref": _("WT %s - %s")
-            % (
-                self.withholding_tax_id.code,
-                self.credit_debit_line_id.move_id.name,
-            ),
+            % (self.withholding_tax_id.code, self.credit_debit_line_id.move_id.name),
             "journal_id": self.withholding_tax_id.journal_id.id,
             "date": self.payment_line_id.move_id.date,
         }
@@ -447,3 +453,16 @@
         if wt_moves_not_eresable:
             raise ValidationError(_("Warning! Only Withholding Tax moves in Due status \
                     can be deleted"))
+    @api.multi
+    def _compute_full_reconcile_id(self):
+        for move in self:
+            move.full_reconcile_id = None
+            wt_lines = self.env["account.move.line"]
+            for move_line in move.wt_account_move_id.line_ids:
+                if not move_line.partner_id:
+                    wt_lines |= move_line
+            if not wt_lines:
+                continue
+            full_reconciliations = wt_lines.mapped("full_reconcile_id")
+            if len(full_reconciliations) == 1:
+                move.full_reconcile_id = full_reconciliations[0].id
```

### `l10n_it_withholding_tax/tests/__init__.py`

```diff
--- A/l10n_it_withholding_tax/tests/__init__.py
+++ B/l10n_it_withholding_tax/tests/__init__.py
@@ -0,0 +1 @@
+from . import test_withholding_tax
```

### `l10n_it_withholding_tax_payment/__manifest__.py`

```diff
--- A/l10n_it_withholding_tax_payment/__manifest__.py
+++ B/l10n_it_withholding_tax_payment/__manifest__.py
@@ -1,9 +1,9 @@
 {
     "name": "Italian Withholding Tax Payment",
-    "version": "10.0.1.1.0",
+    "version": "10.0.2.0.0",
     "category": "Account",
     "author": "Openforce, Odoo Italia Network, " "Odoo Community Association (OCA)",
-    "website": "https://github.com/OCA/l10n-italy",
+    "website": "https://odoo-community.org/",
     "license": "AGPL-3",
     "depends": ["account", "l10n_it_withholding_tax"],
     "data": [
```

### `l10n_it_withholding_tax_payment/models/withholding_tax.py`

```diff
--- A/l10n_it_withholding_tax_payment/models/withholding_tax.py
+++ B/l10n_it_withholding_tax_payment/models/withholding_tax.py
@@ -86,7 +86,7 @@
                 if wt_move.amount > 0:
                     debit = wt_move.amount
                 else:
-                    credit = wt_move.amount
+                    credit = abs(wt_move.amount)
                 vals = {
                     "name": _("Withholding Tax Payment %s") % wt_move.partner_id.name,
                     "account_id": wt_move.withholding_tax_id.account_payable_id.id,
```

