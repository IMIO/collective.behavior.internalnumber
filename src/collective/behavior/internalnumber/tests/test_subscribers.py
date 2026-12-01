# -*- coding: utf-8 -*-

from collective.behavior.internalnumber import TYPE_CONFIG
from collective.behavior.internalnumber.browser.settings import get_pt_settings
from collective.behavior.internalnumber.subscribers import object_added
from collective.behavior.internalnumber.testing import COLLECTIVE_BEHAVIOR_INTERNALNUMBER_INTEGRATION_TESTING  # noqa
from plone import api

import unittest


class TestSubscribers(unittest.TestCase):
    """Test settings."""

    layer = COLLECTIVE_BEHAVIOR_INTERNALNUMBER_INTEGRATION_TESTING

    def setUp(self):
        """Custom shared utility setup for tests."""
        self.portal = self.layer["portal"]
        self.tt1 = self.portal["tt1"]
        api.portal.set_registry_record(
            TYPE_CONFIG,
            [
                {
                    "portal_type": "glo_bal",
                    "uniqueness": False,
                    "default_number": 1,
                    "default_expression": "number",
                },
                {
                    "portal_type": "testtype",
                    "uniqueness": True,
                    "default_number": 1,
                    "default_expression": "number",
                },
            ],
        )

    def test_object_added(self):
        self.assertDictEqual(get_pt_settings("testtype"), {"u": True, "nb": 1, "expr": "number"})
        self.assertDictEqual(get_pt_settings("glo_bal"), {"u": False, "nb": 1, "expr": "number"})
        # test with testtype
        object_added(self.tt1, None)
        self.assertDictEqual(get_pt_settings("testtype"), {"u": True, "nb": 2, "expr": "number"})
        self.assertDictEqual(get_pt_settings("glo_bal"), {"u": False, "nb": 1, "expr": "number"})

        class Dummy(object):
            def __init__(self, val=None, pt="unknown"):
                self.internal_number = val
                self.portal_type = pt

        # test with other type
        object_added(Dummy(val="xxx"), None)
        self.assertDictEqual(get_pt_settings("testtype"), {"u": True, "nb": 2, "expr": "number"})
        self.assertDictEqual(get_pt_settings("glo_bal"), {"u": False, "nb": 2, "expr": "number"})
        # test with empty value
        object_added(Dummy(), None)
        self.assertDictEqual(get_pt_settings("testtype"), {"u": True, "nb": 2, "expr": "number"})
        self.assertDictEqual(get_pt_settings("glo_bal"), {"u": False, "nb": 2, "expr": "number"})
        # test with empty config
        api.portal.set_registry_record(TYPE_CONFIG, [])
        object_added(Dummy(self.tt1), None)
        self.assertDictEqual(get_pt_settings("testtype"), {})
        self.assertDictEqual(get_pt_settings("glo_bal"), {})
