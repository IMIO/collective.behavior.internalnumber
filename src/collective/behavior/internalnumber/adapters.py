# -*- coding: utf-8 -*-

from collective.behavior.internalnumber.behavior import IInternalNumberBehavior
from plone.app.dexterity.textindexer.interfaces import IDynamicTextIndexExtender
from plone.base.utils import base_hasattr
from plone.base.utils import safe_text
from plone.indexer import indexer
from Products.CMFCore.interfaces import IContentish
from Products.PluginIndexes.unindex import _marker as common_marker
from zope.component import adapter
from zope.interface import implementer


@indexer(IContentish)
def internal_number_index(obj):
    """Index method escaping acquisition and ready for ZCatalog 3"""
    if base_hasattr(obj, "internal_number") and obj.internal_number:
        return obj.internal_number
    return common_marker


@adapter(IInternalNumberBehavior)
@implementer(IDynamicTextIndexExtender)
class InternalNumberSearchableExtender(object):
    """
    Extends SearchableText of IInternalNumberBehavior objects.
    """

    def __init__(self, context):
        self.context = context

    def __call__(self):
        return safe_text(self.context.internal_number)
