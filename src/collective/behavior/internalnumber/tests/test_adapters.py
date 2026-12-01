# -*- coding: utf-8 -*-

from collective.behavior.internalnumber.adapters import common_marker
from collective.behavior.internalnumber.adapters import internal_number_index
from collective.behavior.internalnumber.adapters import InternalNumberSearchableExtender
from collective.behavior.internalnumber.testing import COLLECTIVE_BEHAVIOR_INTERNALNUMBER_INTEGRATION_TESTING  # noqa
from plone import api

import unittest


class TestAdapters(unittest.TestCase):

    layer = COLLECTIVE_BEHAVIOR_INTERNALNUMBER_INTEGRATION_TESTING

    def setUp(self):
        self.portal = self.layer["portal"]
        self.tt1 = self.portal["tt1"]

    def test_internal_number_index(self):
        self.assertEqual(internal_number_index(self.tt1)(), "AA123")
        tt2 = api.content.create(container=self.portal, id="tt2", type="testtype", title="No number")
        self.assertIs(internal_number_index(tt2)(), common_marker)
        # not acquired from a parent
        doc = api.content.create(container=self.portal, id="doc", type="Document", title="Doc")
        self.assertIs(internal_number_index(doc)(), common_marker)

    def test_searchable_extender(self):
        self.assertEqual(InternalNumberSearchableExtender(self.tt1)(), u"AA123")
