from django.test import SimpleTestCase
from django.utils.safestring import SafeString, mark_safe

from django_reusable.views.mixins import _items_to_ul


class ReviewListMarkupTests(SimpleTestCase):
    def test_markup_and_escaping(self):
        html = _items_to_ul(['a', '<script>x</script>', mark_safe('<b>ok</b>')])
        self.assertIsInstance(html, SafeString)
        self.assertEqual(html, '<ul><li>a</li><li>&lt;script&gt;x&lt;/script&gt;</li><li><b>ok</b></li></ul>')
