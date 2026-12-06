"""Smoke tests for the parts of django_reusable the Seattle Jamaat portal uses."""
import importlib
import pkgutil
from datetime import date

from django import forms
from django.contrib.auth.models import AnonymousUser
from django.http import HttpResponse
from django.test import RequestFactory, SimpleTestCase, TestCase
from django.apps import apps

import django_reusable
from django_reusable.forms.widgets import DateInput, ReadOnlyInput, ReadonlySelect
from django_reusable.middleware import CRequestMiddleware
from django_reusable.utils import global_request, get_absolute_url, CustomEncoder, ifilter, imap, none_safe_get


class ImportAllTests(SimpleTestCase):
    def test_every_module_imports(self):
        skipped = {'django_reusable.admin.suit_multi_admin', 'django_reusable.config.py_to_ts_interfaces.__main__'}
        for mod in pkgutil.walk_packages(django_reusable.__path__, 'django_reusable.'):
            if mod.name in skipped:
                continue
            importlib.import_module(mod.name)

    def test_app_config_discovered(self):
        self.assertEqual(type(apps.get_app_config('django_reusable')).__name__, 'DjangoReusableConfig')


class WidgetTests(SimpleTestCase):
    def test_date_input_in_form(self):
        class F(forms.Form):
            d = forms.DateField(widget=DateInput())
            r = forms.CharField(widget=ReadOnlyInput(), required=False)
            s = forms.ChoiceField(widget=ReadonlySelect(), choices=[('a', 'A')], required=False)

        html = F(initial={'d': date(2024, 3, 5), 'r': 'x', 's': 'a'}).as_p()
        self.assertIn('name="d"', html)
        self.assertIn('2024', html)


class MiddlewareTests(TestCase):
    def test_global_request_inside_request(self):
        seen = {}

        def view(request):
            seen['request'] = global_request()
            seen['url'] = get_absolute_url('/y')
            return HttpResponse('ok')

        request = RequestFactory().get('/x')
        request.user = AnonymousUser()
        CRequestMiddleware(view)(request)
        self.assertIs(seen['request'], request)
        self.assertEqual(seen['url'], 'http://testserver/y')


class MiscUtilTests(SimpleTestCase):
    def test_helpers(self):
        self.assertEqual(imap(str, [1]), ['1'])
        self.assertEqual(ifilter(bool, [0, 1]), [1])
        self.assertEqual(none_safe_get(None, 'x', 5), 5)
        self.assertIn('2024', CustomEncoder().encode({'d': date(2024, 1, 1)}))


class ErrorTrackerViewTests(TestCase):
    """Renders templates that use ``{% load static %}``."""

    @classmethod
    def setUpTestData(cls):
        from django.contrib.auth.models import User
        cls.admin = User.objects.create_superuser('root', 'root@example.com', 'x')

    def test_error_list_renders(self):
        self.client.force_login(self.admin)
        response = self.client.get('/reusable/errors/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'django_reusable/css/admin/overrides.css')


class EnhancedAdminInlineMediaTests(SimpleTestCase):
    """The inline's script is added as a proper Media asset, which Django 6.1 can render."""

    def _inline(self):
        from django.contrib import admin
        from django.contrib.auth.models import Group, Permission
        from django_reusable.admin.mixins import EnhancedAdminInlineMixin

        class PermissionInline(EnhancedAdminInlineMixin, admin.TabularInline):
            model = Permission

        return PermissionInline(Group, admin.site)

    def test_media_renders_with_the_inline_script(self):
        html = str(self._inline().media)
        self.assertEqual(html.count('django_reusable/js/enhanced-admin-inline.js'), 1)

    def test_media_is_not_mutated_between_calls(self):
        inline = self._inline()
        str(inline.media)
        self.assertEqual(str(inline.media).count('enhanced-admin-inline.js'), 1)
