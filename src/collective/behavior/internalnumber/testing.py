# -*- coding: utf-8 -*-
from collective.behavior.internalnumber import TYPE_CONFIG
from collective.behavior.internalnumber.behavior import DefaultinternalNumber
from collective.behavior.internalnumber.behavior import InternalNumberValidator
from plone import api
from plone.app.robotframework.testing import REMOTE_LIBRARY_BUNDLE_FIXTURE
from plone.app.testing import applyProfile
from plone.app.testing import FunctionalTesting
from plone.app.testing import IntegrationTesting
from plone.app.testing import PLONE_FIXTURE
from plone.app.testing import PloneSandboxLayer
from plone.app.testing import setRoles
from plone.app.testing import TEST_USER_ID
from zope.component import provideAdapter

import collective.behavior.internalnumber
import transaction


try:
    from plone.testing.zope import WSGI_SERVER_FIXTURE as SERVER_FIXTURE
except ImportError:  # Plone 4
    from plone.testing.z2 import ZSERVER_FIXTURE as SERVER_FIXTURE


class CollectiveBehaviorInternalnumberLayer(PloneSandboxLayer):

    defaultBases = (PLONE_FIXTURE,)

    def setUpZope(self, app, configurationContext):
        # Load any other ZCML that is required for your tests.
        # The z3c.autoinclude feature is disabled in the Plone fixture base
        # layer.
        self.loadZCML(package=collective.behavior.internalnumber, name="testing.zcml")
        # registered at import time (behavior.py), before the layers stack the global registry
        provideAdapter(DefaultinternalNumber, name="default")
        provideAdapter(InternalNumberValidator)

    def setUpPloneSite(self, portal):
        applyProfile(portal, "collective.behavior.internalnumber:testing")
        setRoles(portal, TEST_USER_ID, ["Manager"])
        content = api.content.create(
            container=portal, id="tt1", type="testtype", title="My content", internal_number="AA123"
        )
        content.reindexObject()


COLLECTIVE_BEHAVIOR_INTERNALNUMBER_FIXTURE = CollectiveBehaviorInternalnumberLayer()


COLLECTIVE_BEHAVIOR_INTERNALNUMBER_INTEGRATION_TESTING = IntegrationTesting(
    bases=(COLLECTIVE_BEHAVIOR_INTERNALNUMBER_FIXTURE,), name="CollectiveBehaviorInternalnumberLayer:IntegrationTesting"
)


COLLECTIVE_BEHAVIOR_INTERNALNUMBER_FUNCTIONAL_TESTING = FunctionalTesting(
    bases=(COLLECTIVE_BEHAVIOR_INTERNALNUMBER_FIXTURE,), name="CollectiveBehaviorInternalnumberLayer:FunctionalTesting"
)


class RobotLayer(CollectiveBehaviorInternalnumberLayer):
    """Testtype numbered "TT-<number>" from 5, unique."""

    def setUpPloneSite(self, portal):
        super(RobotLayer, self).setUpPloneSite(portal)
        api.portal.set_registry_record(
            TYPE_CONFIG,
            [
                {
                    u"portal_type": u"testtype",
                    u"uniqueness": True,
                    u"default_number": 5,
                    u"default_expression": u"string:TT-${number}",
                }
            ],
        )
        transaction.commit()


ROBOT_FIXTURE = RobotLayer()


COLLECTIVE_BEHAVIOR_INTERNALNUMBER_ACCEPTANCE_TESTING = FunctionalTesting(
    bases=(ROBOT_FIXTURE, REMOTE_LIBRARY_BUNDLE_FIXTURE, SERVER_FIXTURE),
    name="CollectiveBehaviorInternalnumberLayer:AcceptanceTesting",
)
ACCEPTANCE = COLLECTIVE_BEHAVIOR_INTERNALNUMBER_ACCEPTANCE_TESTING
