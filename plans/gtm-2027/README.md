# SEEAKK sales plan 2027 (January to June)

Three files, all built from the same numbers by `source/build.py`:

| File | What it is |
|---|---|
| `SEEAKK-Target-Report-2027.pdf` | 4-page A4 target report for the founder: summary, monthly revenue targets, break-even and team growth, January plan and the decisions needed |
| `SEEAKK-January-Daily-Plan.pdf` | 39-page A5 daily plan: tappable calendar, how the day works, one page per day (actions, trial calls, numbers, post), toolkit (demo, 7-day free trial, answers and price, posting on autopilot) and messages M1–M9 in English and Malayalam |
| `SEEAKK-January-Tasks-Import.csv` | The same daily actions as 127 tasks (numbers 5–131) in the project management import template; due 6 pm IST on their day, Assignee Email left blank |

Key numbers: ₹400 per user per month after a 7-day free trial; 5 users per company on average (assumption).
January: 160 leads · 40 demos · 20 free trials · 10 paying companies · ₹20,000 a month.
Paying companies by month end: Jan 10 · Feb 25 · Mar 45 · Apr 70 · May 100 · Jun 130 (₹2,60,000 a month).
All numbers are planning targets, not forecasts. Re-plan at each month end with the real conversion rates.

Rebuild: `cd source && python3 build.py && node render.cjs && python3 bookmarks.py`
(the build checks that the day pages add up to the January targets; `render.cjs` reports any page that overflows).
