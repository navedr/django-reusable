# Changelog

## 16.0

- Requires Django 5.2+ and Python 3.12+. Projects on older Django stay on 15.x.
- Supports Django 5.2, 6.0 and 6.1 on Python 3.12, 3.13 and 3.14.
- `list_to_table`, `list_to_ul` and `get_html_list_from_iterable` now escape every cell/item with
  `conditional_escape` (values already marked safe stay HTML) and return `SafeString`.
- `pytz` and `six` are no longer used (`zoneinfo` / `str`); `pytz` is no longer a dependency.
- `default_app_config` removed; the app config is discovered through `django_reusable/apps.py`.
- Templates use `{% load static %}` and the `bootstrap4` crispy template pack (`crispy-bootstrap4` is now a dependency).
- `EnhancedAdminInlineMixin.media` adds its script as a `forms.Media` asset; the bare string it appended
  before cannot be rendered on Django 6.1.
- New migration `0002_error_ordering_meta` (state-only Meta options change, no schema change).
- Tests added under `tests/` (`python -m django test --settings=tests.settings`).
