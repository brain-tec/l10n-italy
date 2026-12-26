# -*- coding: utf-8 -*-
# Copyright 2026 SHS-AV s.r.l. <https://www.zeroincombenze.it/>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests import common


class TestAccountTaxCopy(common.TransactionCase):
    def setUp(self):
        super(TestAccountTaxCopy, self).setUp()
        # With 2 languages, renaming a tax in Italian updates only the translation
        self.env["res.lang"].load_lang("it_IT")
        # Method get_installed() is cached: refresh it now and after rollback
        self.env["res.lang"].clear_caches()
        self.addCleanup(self.registry.clear_caches)
        self.assertGreater(len(self.env["res.lang"].get_installed()), 1)
        self.tax = (
            self.env["account.tax"]
            .with_context(lang="it_IT")
            .create({"name": "Test copy 22%", "amount": 22, "type_tax_use": "sale"})
        )

    def db_name(self, tax):
        return tax.with_context(lang=None).name

    def numbered(self, name, number):
        """'X (Copy)' -> 'X (Copy 2)', whatever the translation of 'Copy' is"""
        return "%s %d)" % (name[:-1], number)

    def test_copy_many_times(self):
        first = self.db_name(self.tax.copy())
        self.assertTrue(first.startswith("Test copy 22% ("))
        self.assertEqual(self.db_name(self.tax.copy()), self.numbered(first, 2))
        self.assertEqual(self.db_name(self.tax.copy()), self.numbered(first, 3))

    def test_copy_translated_tax(self):
        self.tax.with_context(lang=None).write(
            {"name": "English name", "description": "English label"}
        )
        self.tax.write({"name": "Nome italiano", "description": "Etichetta"})
        copied = self.tax.copy()
        self.assertTrue(copied.name.startswith("Nome italiano ("))
        self.assertEqual(self.db_name(copied), copied.name)
        self.assertEqual(copied.description, "Etichetta")
        self.assertEqual(copied.with_context(lang=None).description, "English label")
        self.assertEqual(self.tax.name, "Nome italiano")
        self.assertEqual(self.db_name(self.tax), "English name")

    def test_copy_without_lang(self):
        tax = self.tax.with_context(lang=None)
        first = tax.copy().name
        self.assertEqual(tax.copy().name, self.numbered(first, 2))

    def test_copy_after_translated_rename(self):
        copied = self.tax.copy()
        first = self.db_name(copied)
        copied.name = "Renamed"
        self.assertEqual(copied.name, "Renamed")
        self.assertEqual(self.db_name(copied), first)
        second = self.tax.copy()
        self.assertEqual(self.db_name(second), self.numbered(first, 2))
        self.assertEqual(second.name, self.numbered(first, 2))

    def test_copy_with_archived_copy(self):
        copied = self.tax.copy()
        copied.active = False
        self.assertEqual(
            self.db_name(self.tax.copy()), self.numbered(self.db_name(copied), 2)
        )

    def test_copy_to_other_scope(self):
        """The same name is allowed when the tax scope is different"""
        first = self.db_name(self.tax.copy())
        other = self.tax.copy({"type_tax_use": "purchase"})
        self.assertEqual(self.db_name(other), first)
