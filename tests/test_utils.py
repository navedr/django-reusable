from datetime import datetime

from django.test import SimpleTestCase
from django.utils.safestring import SafeString, mark_safe

from django_reusable.utils import get_tz_offset, list_to_table, list_to_ul
from django_reusable.utils.utils import get_html_list_from_iterable


class ListToTableTests(SimpleTestCase):
    def test_structure_with_header(self):
        html = list_to_table([['A', 'B'], [1, 2]], table_class='t c', has_header=True)
        self.assertIsInstance(html, SafeString)
        self.assertEqual(
            html,
            '<table class="t c"><thead><tr><th>A</th><th>B</th></tr></thead>'
            '<tbody><tr><td>1</td><td>2</td></tr></tbody></table>',
        )

    def test_structure_without_header(self):
        self.assertEqual(
            list_to_table([['x']]),
            '<table class=""><tbody><tr><td>x</td></tr></tbody></table>',
        )

    def test_script_cell_is_escaped(self):
        html = list_to_table([['<script>alert(1)</script>']])
        self.assertNotIn('<script>', html)
        self.assertIn('&lt;script&gt;alert(1)&lt;/script&gt;', html)

    def test_header_cell_is_escaped_and_stays_in_thead(self):
        html = list_to_table([['<b>h</b>'], ['v']], has_header=True)
        self.assertTrue(html.startswith('<table class=""><thead><tr><th>&lt;b&gt;h&lt;/b&gt;</th></tr></thead>'))
        self.assertIn('<tbody><tr><td>v</td></tr></tbody>', html)

    def test_safe_cell_stays_html(self):
        html = list_to_table([[mark_safe('<a href="/x">x</a>')]])
        self.assertIn('<td><a href="/x">x</a></td>', html)

    def test_table_class_is_escaped(self):
        self.assertIn('class="&quot;&gt;&lt;x"', list_to_table([['a']], table_class='"><x'))


class ListToUlTests(SimpleTestCase):
    def test_structure(self):
        html = list_to_ul(['a', 2], css_class_name='c')
        self.assertIsInstance(html, SafeString)
        self.assertEqual(html, '<ul class="c"><li>a</li><li>2</li></ul>')

    def test_empty(self):
        self.assertEqual(list_to_ul([]), '')

    def test_escapes_items_but_keeps_safe_ones(self):
        html = list_to_ul(['<script>x</script>', mark_safe('<b>ok</b>')])
        self.assertEqual(html, '<ul class=""><li>&lt;script&gt;x&lt;/script&gt;</li><li><b>ok</b></li></ul>')

    def test_get_html_list_from_iterable_escapes(self):
        html = get_html_list_from_iterable(['<i>'], lambda v: v, tag='ol')
        self.assertEqual(html, '<ol><li>&lt;i&gt;</li></ol>')


class TzOffsetTests(SimpleTestCase):
    def test_pacific_offsets(self):
        self.assertEqual(get_tz_offset(datetime(2024, 1, 15, 12, 0)), -8)
        self.assertEqual(get_tz_offset(datetime(2024, 7, 15, 12, 0)), -7)


class EscapingHelpersTests(SimpleTestCase):
    def test_image_escapes_urls(self):
        from django_reusable.utils.utils import image

        class Obj:
            def find_full_image_url(self, name):
                return "x'><script>"

        html = image(Obj(), 'f', '/ok.png')
        self.assertNotIn('<script>', html)
        self.assertIn("src='/ok.png'", html)

    def test_file_link_widget_escapes(self):
        import os
        import tempfile
        from django_reusable.forms.widgets import FileLinkWidget
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d, 'a.txt'), 'w').close()
            link = FileLinkWidget(d, '/m"><b>').get_link('a.txt')
        self.assertNotIn('<b>', link)
        self.assertIn('href="/m&quot;&gt;&lt;b&gt;/a.txt"', link)
