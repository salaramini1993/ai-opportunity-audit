# Changelog

All notable changes to this project are listed here.
The newest changes are at the top.

## Unreleased

### Added

- `--show KEY` option that prints the details of one opportunity.
- `--list-cost-levels` option that prints the cost levels and their ranges.
- `--list-weight-range` option that prints the lowest and highest `--weight` value.
- `--list-answer-scale` option that prints the lowest and highest answer number.
- `--reverse` option that reverses the order that `--sort` gives.
- Pharmacy example business (`examples/pharmacy.json`).
- Gym example business (`examples/gym.json`).
- `--exclude KEY` option that hides an opportunity by key. It can be repeated.
- Hotel example business (`examples/hotel.json`).
- `--min-priority` option that hides the opportunities with a low priority.
- `--list-questions` option that prints each question key and text.
- `--list-opportunities` option that prints each opportunity key, area and title.
- `--list-industries` option that prints the industry names for `--industry`.
- `--version` option that prints the toolkit version.
- JSON report (`--format json`) with the priority list.
- `--template` option that prints a blank answers file to start your own.
- Accounting firm example business (`examples/accounting_firm.json`).
- Travel agency example business (`examples/travel_agency.json`).
- Guide for running an audit interview with a business owner
  (`docs/interview.md`).
- Restaurant example business (`examples/restaurant.json`).
- Dental clinic example business (`examples/dental_clinic.json`).
- Law firm example business (`examples/law_firm.json`).
- `docs/examples.md`: the example businesses. A test checks that every
  example file is listed.
- `docs/report_formats.md`: the Markdown, HTML and CSV reports, with the
  CSV columns. A test checks that it covers every format and column.
- `--list-areas` option that prints the area names for `--weight`.
- Tests for the CLI with JSON input, bad input and output files.
- GitHub Actions workflow that runs the tests on each push.
- Report in Persian: headings, labels and plan text (`--lang fa`),
  opportunity text, risks and GDPR notes. The HTML report and chart
  use right-to-left layout.
- Report in Swedish: headings, labels, plan text, opportunity text,
  risks and GDPR notes. Use `--lang sv`.
- CSV export of the priority list (`--format csv`).
- HTML report (`--format html`) with an impact/effort chart and a
  30/60/90-day action plan.
- 30/60/90-day action plan section in the Markdown report.
- Estimates of hours saved per week and cost per month for each
  opportunity.
- Answers with a scale from 0 to 3, in addition to yes and no.
- Area weights, so one area can count more in the priority list.
- Industry filter: retail, services, manufacturing and restaurant.
- Human-review and data-privacy checks for each opportunity.
- GDPR notes for opportunities that use personal data.
- HR, e-commerce and logistics opportunities.
- `pyproject.toml`, so the tool installs with `pip install .`, and an
  `aiaudit` command.
- Catalog loaded from a JSON data file (`aiaudit/data/catalog.json`).

### Changed

- Opportunity catalog and question bank moved out of Python code into
  JSON data files.
