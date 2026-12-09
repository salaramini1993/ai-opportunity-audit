# Glossary

This page defines the words that the audit uses.
For the formulas, see [scoring.md](scoring.md).

## Answer

A reply to one yes/no question. An answer is yes, no, or a number
from 0 to 3. Yes counts as 3. No counts as 0.

## Area

A group of related opportunities. For example, support or sales.
Use `--list-areas` to see the area names.

## Cost level

A rough cost of an opportunity per month. The levels are:

- low: under 50 EUR.
- medium: 50-300 EUR.
- high: more than 300 EUR.

Use `--list-cost-levels` to see the ranges.

## Effort

A number from 1 to 5 that shows how hard the change is. Lower is easier.
It comes from the catalog.

## Fit

A number from 0.0 to 1.0 that shows how well an opportunity matches
the answers. An opportunity is shown only when its fit is at least 0.5.

## Impact

A whole number from 1 to 5 that shows how much the change can help.
Higher is better.

## Industry

The kind of business. The tool uses the industry to choose the
opportunities. Use `--list-industries` to see the industry names.

## Opportunity

One AI task that a business can start. Each opportunity has a key, an area,
a title, risks and checks, and sometimes GDPR notes.

## Opportunity key

A short unique name for one opportunity. For example, `support_faq_assistant`.
Use the key with `--include` and `--exclude`. Use `--list-opportunities`
to see the keys.

## Priority

A number that shows the order of the opportunities. It is impact times
area weight, divided by effort. The list is sorted by priority.

## Quadrant

A group that shows what to do first. The four quadrants are:

- quick win: high impact and low effort.
- strategic project: high impact and high effort.
- small improvement: low impact and low effort.
- not now: low impact and high effort.

Use `--quadrant` to show only one quadrant.

## Area weight

A number from 0.1 to 5.0 that changes the priority of one area.
The default is 1.0. Use `--weight AREA=NUMBER` to change it.

## Hours saved per week

A rough estimate of the hours that the change can save each week.
It is the range from the catalog times the fit. Do not use it as a promise.

## Risks and checks

The risks of an opportunity, and the checks that a person must do.
For example, a human must review the output before it is sent.

## GDPR note

A note for an opportunity that uses personal data. The note tells you
what data the task uses and what to do. It is not legal advice.
