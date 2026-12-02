# Step 6 — Testing & Validation Log

## Automated & Lint Checks
- Django test suite (\python manage.py test\): Passed (4/4 tests, \OK\)
- Ruff linter (\uff check inventory config manage.py\): Passed (\All checks passed!\) with \uff.toml\ ignoring \RUF012\ on Django model/form attributes

## Environment & Test Issues Resolved
- **PostgreSQL \CREATEDB\ permission:** Granted \CREATEDB\ to \	racker_user\ so Django could create and destroy the test database.
- **Staticfiles manifest during tests:** Ran \python manage.py collectstatic --noinput\ so \CompressedManifestStaticFilesStorage\ had the manifest entry for \css/styles.css\.
- **Ruff \RUF012\ warnings:** Added \uff.toml\ with \ignore = ["RUF012"]\ for standard Django model/form class attributes.

## Manual Browser & Validator Checks
| Check / Flow | Expected Result | Actual Result | Status | Notes / Fixes |
| :--- | :--- | :--- | :--- | :--- |
| Add Market | Market saved and available in filter/form | | Pass / Fail | |
| Add Record | Commodity record saved and shown on list | | Pass / Fail | |
| Search & Filter | Matching records returned; non-matching show empty state | | Pass / Fail | |
| Update Record | Changes saved and reflected on list/detail | | Pass / Fail | |
| Delete Record | Record removed cleanly | | Pass / Fail | |
| W3C HTML Validator | Rendered page source passes with no errors | | Pass / Fail | |
| W3C CSS Validator | Stylesheet passes with no errors | | Pass / Fail | |
| JSHint | Custom JS passes with no syntax/undefined errors | | Pass / Fail | |
