# -*- coding: utf-8 -*-

from collective.behavior.internalnumber import TYPE_CONFIG
from collective.behavior.internalnumber.testing import COLLECTIVE_BEHAVIOR_INTERNALNUMBER_INTEGRATION_TESTING  # noqa
from plone import api

import unittest


class TestControlPanel(unittest.TestCase):

    layer = COLLECTIVE_BEHAVIOR_INTERNALNUMBER_INTEGRATION_TESTING

    def setUp(self):
        self.portal = self.layer["portal"]
        self.request = self.layer["request"]

    def test_configlet(self):
        configlets = [a.getId() for a in api.portal.get_tool("portal_controlpanel").listActions()]
        self.assertIn("internalnumber.settings", configlets)

    def test_view(self):
        api.portal.set_registry_record(
            TYPE_CONFIG,
            [
                {
                    u"portal_type": u"testtype",
                    u"uniqueness": True,
                    u"default_number": 7,
                    u"default_expression": u"string:N${number}",
                }
            ],
        )
        html = self.portal.restrictedTraverse("@@internalnumber-settings")()
        self.assertIn("form-widgets-portal_type_config", html)
        self.assertIn("string:N${number}", html)
