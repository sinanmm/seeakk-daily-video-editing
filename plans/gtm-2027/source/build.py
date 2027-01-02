# Builds the three SEEAKK January files from one set of numbers:
#   report.html -> SEEAKK-Target-Report-2027.pdf   (A4, revenue-based targets, January to June 2027)
#   daily.html  -> SEEAKK-January-Daily-Plan.pdf   (A5, one page per day, tappable calendar)
#   ../SEEAKK-January-Tasks-Import.csv              (the same daily actions as tasks for the project management import)
# Run:  python3 build.py && node render.cjs && python3 bookmarks.py
import csv, io, json, math, re
from datetime import date, datetime, timezone

PRICE, USERS = 400, 5              # ₹ per user per month; average users per paying company (assumption)
PER_CO = PRICE * USERS             # ₹2,000 a month per paying company


def inr(n):
    s = str(int(n))
    if len(s) <= 3:
        return s
    head, tail, g = s[:-3], s[-3:], []
    while len(head) > 2:
        g.insert(0, head[-2:]); head = head[:-2]
    return ','.join(([head] if head else []) + g) + ',' + tail


def short(n):
    return f'₹{n // 1000}K' if n < 100000 else f'₹{n / 100000:g}L'


# ------------------------------------------------------------------ 6-month targets
# (month, focus, new paying companies, Meta ads budget proposal)
MONTHS = [
    ('Jan', 'Existing leads, referrals, first 10 customers', 10, 7000),
    ('Feb', 'Referrals, partners, more ads · caller joins', 15, 15000),
    ('Mar', 'Customer stories · sales executive joins', 20, 25000),
    ('Apr', 'Scale winning ads · support person joins', 25, 35000),
    ('May', 'Partners bring customers every week', 30, 45000),
    ('Jun', 'English content for international leads', 30, 50000),
]
ROWS, tot = [], 0
for m, focus, new, ads in MONTHS:
    tot += new
    # funnel: 1 in 4 leads books a demo, 1 in 2 demos starts the free trial, 1 in 2 trials pays
    ROWS.append(dict(m=m, focus=focus, new=new, total=tot, users=tot * USERS, mrr=tot * PER_CO,
                     leads=new * 16, demos=new * 4, trials=new * 2, ads=ads))
J = ROWS[0]
assert (J['leads'], J['demos'], J['trials'], J['total']) == (160, 40, 20, 10) and tot == 130

FONTS = r"""
@font-face{font-family:G;src:url(glacial-indifference-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:G;src:url(glacial-indifference-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:B;src:url(barlow-semi-condensed-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:B;src:url(barlow-semi-condensed-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:A;src:url(anek-600-malayalam.woff2) format('woff2');font-weight:600;unicode-range:U+0307,U+0323,U+0951-0952,U+0964-0965,U+0B83,U+0D00-0D7F,U+1CDA,U+1CF2,U+200C-200D,U+20B9,U+25CC,U+A830-A832}
@font-face{font-family:AL;src:url(anek-600-latin.woff2) format('woff2');font-weight:600}
:root{--g:#79B657;--g2:#5aa227;--dg:#007232;--ink:#0E0F12;--mu:#5f6670;--ln:#E4E7DF;--soft:#F2F7EE}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:G,A,sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
b{font-weight:700}
.gr{color:var(--g2)}
"""

# ================================================================== TARGET REPORT (A4)
RCSS = FONTS + r"""
@page{size:210mm 297mm;margin:0}
.r{position:relative;width:210mm;height:297mm;overflow:hidden;background:#fff;page-break-after:always;padding:50px 58px 60px}
.hd{display:flex;justify-content:space-between;align-items:center;font:700 11px B;letter-spacing:.2em;color:#a3a9ae;text-transform:uppercase}
.hd img{width:118px}
.ft{position:absolute;left:58px;right:58px;bottom:30px;display:flex;justify-content:space-between;font:600 11px B;letter-spacing:.1em;color:#a3a9ae;text-transform:uppercase}
.k{font:700 13px B;letter-spacing:.22em;color:var(--g2);text-transform:uppercase;margin-top:34px}
h1{font:700 38px/1.12 G;letter-spacing:-.01em;margin-top:8px}
h1 span{color:var(--g2)}
h2{font:700 20px/1.2 G;margin:24px 0 10px}
.sub{font:400 17px/1.5 G;color:var(--mu);margin-top:10px}
.kp{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:26px}
.kt{border:2px solid var(--ln);border-radius:22px;padding:18px 20px}
.kt .l{font:700 12px B;letter-spacing:.16em;color:var(--mu);text-transform:uppercase}
.kt .v{font:700 34px/1.05 G;margin-top:6px;white-space:nowrap}
.kt .s{font:400 15px/1.35 G;color:#3a3f45;margin-top:4px}
.kt.dk{background:var(--dg);border-color:var(--dg);color:#fff}.kt.dk .l,.kt.dk .s{color:#d9f0cb}
table.t{width:100%;border-collapse:separate;border-spacing:0;font:400 15px/1.35 G}
table.t th{font:700 11.5px B;letter-spacing:.12em;text-transform:uppercase;color:#fff;background:var(--dg);padding:10px 12px;text-align:left}
table.t th:first-child{border-top-left-radius:14px}table.t th:last-child{border-top-right-radius:14px}
table.t th.n,table.t td.n{text-align:right}
table.t td{padding:9px 12px;border-bottom:1.5px solid var(--ln);vertical-align:middle}
table.t td.n{font-weight:700;font-variant-numeric:tabular-nums;white-space:nowrap}
table.t td.hi{color:var(--dg);font-size:17px}
table.t tr.tot td{background:var(--soft);font-weight:700;border-bottom:0}
.box{border-radius:18px;background:var(--soft);padding:16px 20px;font:400 15px/1.55 G;color:#24292f}
.dark{border-radius:18px;background:var(--ink);color:#fff;padding:16px 20px;font:700 18px/1.45 G}
.dark span{color:#9ed27e}
.flow{display:flex;gap:8px;align-items:center;flex-wrap:wrap;font:700 15px B;color:var(--dg)}
.flow span{padding:8px 14px;border-radius:999px;background:var(--soft)}
.flow span.on{background:var(--dg);color:#fff}
.tiles{display:grid;gap:12px}
.tile{border:2px solid var(--ln);border-radius:18px;padding:14px 16px}
.tile .l{font:700 11.5px B;letter-spacing:.12em;color:var(--g2);text-transform:uppercase}
.tile h3{font:700 17px/1.25 G;margin-top:6px}
.tile p{font:400 14px/1.4 G;color:#3a3f45;margin-top:5px}
.tile .v{font:700 30px/1 G;margin-top:6px}
ol.dl{list-style:none;counter-reset:d}
ol.dl li{counter-increment:d;position:relative;padding:7px 0 7px 40px;border-bottom:1.5px solid var(--ln);font:400 15px/1.45 G;color:#24292f}
ol.dl li::before{content:counter(d);position:absolute;left:0;top:7px;width:26px;height:26px;border-radius:50%;background:var(--g);color:#fff;font:700 14px/26px G;text-align:center}
.note{font:600 12px/1.4 B;color:#8f959b;letter-spacing:.03em}
"""


def rpage(n, body):
    return (f'<div class="r" id="p{n}"><div class="hd"><span>Target report · January to June 2027</span><img src="logo.png"></div>{body}'
            f'<div class="ft"><span>SEEAKK · planning targets, not forecasts</span><span>{n} / 4</span></div></div>')


R = []
mx = max(r['mrr'] for r in ROWS)
bars = ''
for i, r in enumerate(ROWS):
    h = round(r['mrr'] / mx * 200)
    x = 18 + i * 110
    bars += (f'<div style="position:absolute;left:{x}px;bottom:58px;width:74px;height:{h}px;border-radius:12px 12px 4px 4px;background:{"var(--dg)" if i == 5 else "#9ccf7f"}"></div>'
             f'<div style="position:absolute;left:{x - 18}px;bottom:{66 + h}px;width:110px;text-align:center;font:700 19px G">{short(r["mrr"])}</div>'
             f'<div style="position:absolute;left:{x - 18}px;bottom:30px;width:110px;text-align:center;font:700 14px B;letter-spacing:.1em">{r["m"].upper()}</div>'
             f'<div style="position:absolute;left:{x - 18}px;bottom:8px;width:110px;text-align:center;font:400 13px G;color:var(--mu)">{r["total"]} companies</div>')
R.append(rpage(1, f'''<div class="k">Summary</div>
<h1>{ROWS[-1]["total"]} paying companies and<br><span>₹{inr(ROWS[-1]["mrr"])} a month by June.</span></h1>
<div class="sub">Revenue-based targets to cover our costs and grow. Price: ₹{PRICE} per user per month, after a 7-day free trial.</div>
<div class="kp">
  <div class="kt"><div class="l">January target</div><div class="v">{J["total"]} companies</div><div class="s">₹{inr(J["mrr"])} a month · {J["users"]} users</div></div>
  <div class="kt"><div class="l">March target</div><div class="v">{ROWS[2]["total"]} companies</div><div class="s">₹{inr(ROWS[2]["mrr"])} a month · {ROWS[2]["users"]} users</div></div>
  <div class="kt"><div class="l">June target</div><div class="v">{ROWS[-1]["total"]} companies</div><div class="s">₹{inr(ROWS[-1]["mrr"])} a month · {ROWS[-1]["users"]} users</div></div>
  <div class="kt dk"><div class="l">Yearly revenue rate by June</div><div class="v">₹{inr(ROWS[-1]["mrr"] * 12)}</div><div class="s">June’s monthly revenue × 12</div></div>
</div>
<h2>Monthly revenue target</h2>
<div style="position:relative;height:285px">{bars}</div>
<h2 style="margin-top:22px">How a lead becomes revenue</h2>
<div class="flow"><span>Lead</span>→<span>20-minute demo</span>→<span>7-day free trial</span>→<span class="on">Paying: ₹{PRICE} per user per month</span></div>'''))

t1 = ''.join(f'<tr><td><b>{r["m"]}</b></td><td style="font-size:14px;color:#3a3f45">{r["focus"]}</td><td class="n">{r["new"]}</td><td class="n">{r["total"]}</td><td class="n">{r["users"]}</td><td class="n hi">₹{inr(r["mrr"])}</td></tr>' for r in ROWS)
t2 = ''.join(f'<tr><td><b>{r["m"]}</b></td><td class="n">{r["leads"]}</td><td class="n">{r["demos"]}</td><td class="n">{r["trials"]}</td><td class="n hi">{r["new"]}</td></tr>' for r in ROWS)
S = {k: sum(r[k] for r in ROWS) for k in ('leads', 'demos', 'trials', 'new')}
R.append(rpage(2, f'''<div class="k">Month by month</div><h1>Companies, users <span>and revenue.</span></h1>
<h2>Revenue targets</h2>
<table class="t"><tr><th>Month</th><th>Focus</th><th class="n">New</th><th class="n">Total</th><th class="n">Users</th><th class="n">Revenue a month</th></tr>{t1}</table>
<h2>What it takes each month</h2>
<table class="t"><tr><th>Month</th><th class="n">Leads</th><th class="n">Demos</th><th class="n">Free trials</th><th class="n">New paying</th></tr>{t2}
<tr class="tot"><td>6 months</td><td class="n">{inr(S["leads"])}</td><td class="n">{S["demos"]}</td><td class="n">{S["trials"]}</td><td class="n">{S["new"]}</td></tr></table>
<div class="box" style="margin-top:22px"><b>Assumptions (illustrative, replaced with our real numbers every month end):</b> {USERS} users per paying company on average · 1 in 4 leads books a demo · 1 in 2 demos starts the free trial · 1 in 2 trials becomes a paying company.<br>
<b>If teams are smaller or bigger:</b> with 3 users per company, June revenue is ₹{inr(ROWS[-1]["total"] * 3 * PRICE)} a month; with 8 users, ₹{inr(ROWS[-1]["total"] * 8 * PRICE)}.</div>'''))

be = ''
for cost in (50000, 100000, 150000, 200000, 250000):
    users = cost // PRICE
    cos = math.ceil(users / USERS)
    month = next((r['m'] for r in ROWS if r['total'] >= cos), 'after June')
    be += f'<tr><td class="n" style="text-align:left">₹{inr(cost)}</td><td class="n">{users}</td><td class="n">{cos}</td><td class="n hi">{month}</td></tr>'
ads = ''.join(f'<td class="n">₹{inr(r["ads"])}</td>' for r in ROWS)
R.append(rpage(3, f'''<div class="k">Survival first</div><h1>When revenue <span>covers our costs.</span></h1>
<div class="dark" style="margin-top:22px">One paying company of {USERS} users = <span>₹{inr(PER_CO)} a month.</span> Every ₹10,000 of monthly costs needs {10000 // PER_CO} paying companies.</div>
<h2>Break-even: find our monthly costs in the first column</h2>
<table class="t"><tr><th>Monthly costs</th><th class="n">Users needed</th><th class="n">Companies needed</th><th class="n">Reached in</th></tr>{be}</table>
<h2>Team grows only when revenue pays for it</h2>
<div class="tiles" style="grid-template-columns:repeat(4,1fr)">
  <div class="tile"><div class="l">Now</div><h3>Co-founder</h3><p>Sales and content, with our current team.</p></div>
  <div class="tile"><div class="l">At {ROWS[1]["total"]} companies</div><h3>Part-time caller</h3><p>Books demos and runs trial check-ins. Target: {ROWS[1]["m"]}.</p></div>
  <div class="tile"><div class="l">At {ROWS[2]["total"]} companies</div><h3>Sales executive</h3><p>Gives demos so we can do 100+ a month. Target: {ROWS[2]["m"]}.</p></div>
  <div class="tile"><div class="l">At {ROWS[3]["total"]} companies</div><h3>Onboarding and support</h3><p>Sets up trials, keeps customers paying. Target: {ROWS[3]["m"]}.</p></div>
</div>
<h2>Meta ads budget (proposal, paid from revenue)</h2>
<table class="t"><tr>{"".join(f'<th class="n">{r["m"]}</th>' for r in ROWS)}</tr><tr>{ads}</tr></table>
<p class="note" style="margin-top:10px;font-size:13px">January: ₹500 a day from 18 January. Rule: ads keep growing only while one paying company costs less than ₹{inr(PER_CO * 3)} in ads (3 months of its payments) and a lead costs less than ₹300.</p>'''))

R.append(None)  # page 4 is built after the daily plan numbers below

# ================================================================== JANUARY DAILY PLAN (A5)
# (day, weekday, title, [actions], numbers, post)   numbers: talk, leads, demos  or  goal text
# Demos, trial calls and paying-customer targets are added automatically from the numbers and TRIAL_STARTS below.
DAYS = [
 (2, 'Sat', 'Call all your existing leads', [
   'Put every existing lead into SEEAKK with its source and stage',
   'Call every existing lead and book demos for Monday and Tuesday (M3)',
   'Set up your pipeline and a demo account with sample data (see SEEAKK set-up)'],
  dict(talk=20, leads=10, demos=0), 'Reel 012 “Deals stuck in a stage”, if not posted yet'),
 (3, 'Sun', 'Set up your content system', [
   'Record 3 demo videos: L1, L2, L3 (about 1 hour)',
   'Schedule this week’s 6 posts: Instagram and Facebook in Meta Business Suite, and LinkedIn',
   'Write your lists: 30 referrers and 50 businesses with 3 or more sales staff',
   'Agree the free trial rules and the referral reward with the founder'],
  dict(goal='Week 1 posts scheduled · lists ready'), 'Story poll: “What is the No. 1 reason your leads go cold?”'),
 (4, 'Mon', 'Referrers 1 to 10', [
   'Call referrers 1 to 10: ask each for 3 names (M1) and send M2 to forward',
   'Finish calling your existing leads',
   'Message 15 businesses from your list (M3)'],
  dict(talk=20, leads=8, demos=2), 'Animated reel A1 “No one owns the lead”'),
 (5, 'Tue', 'Referrers 11 to 20 + first trial', [
   'Call referrers 11 to 20 (M1, M2)',
   'Message 15 more businesses from your list (M3)'],
  dict(talk=20, leads=8, demos=2), 'Demo video L1 “SEEAKK in 60 seconds”'),
 (6, 'Wed', 'Referrers 21 to 30', [
   'Call referrers 21 to 30 (M1, M2)',
   'Message the last 20 businesses from your list (M3)'],
  dict(talk=20, leads=8, demos=2), 'Poster “8 signs your leads are leaking”'),
 (7, 'Thu', 'Call every new name', [
   'Call every name the referrers gave you within 24 hours (M3)',
   'Thank each referrer who helped'],
  dict(talk=20, leads=7, demos=2), 'Demo video L2 “A Meta lead reaches the right salesperson”'),
 (8, 'Fri', 'Follow up the week', [
   'Follow up everyone who has not replied (M6)',
   'Ask each demo: “Who else should see this?”'],
  dict(talk=20, leads=7, demos=2), 'Demo video L3 “Why SEEAKK asks for the next follow-up date”'),
 (9, 'Sat', 'Weekly review', [
   'Clear every pending follow-up in SEEAKK',
   'Weekly review: send this week’s numbers to the founder'],
  dict(talk=12, leads=4, demos=1), 'Story: behind the scenes of week 1'),
 (10, 'Sun', 'Record, schedule and rest', [
   'Record 3 demo videos: L4, L5, L6',
   'Get next week’s 2 reels and 1 poster ready, then schedule all 6 posts'],
  dict(goal='Week 2 posts scheduled'), ''),
 (11, 'Mon', 'Second round of names', [
   'Ask referrers who helped for 2 more names (M1)',
   'Call 10 new businesses (M3)'],
  dict(talk=20, leads=7, demos=2), 'Animated reel A2 “‘I’ll call next week’”'),
 (12, 'Tue', 'Your first payment', [
   'List 30 new businesses in your 2 best industries',
   'Announce Thursday’s Instagram Live in your stories'],
  dict(talk=20, leads=7, demos=2), 'Demo video L4 “Pending follow-ups come first”'),
 (13, 'Wed', 'Keep calling', [
   'Call 10 of the new businesses (M3)',
   'Write down the 3 questions people ask you most'],
  dict(talk=20, leads=6, demos=2), 'Poster “SEEAKK vs a traditional CRM”'),
 (14, 'Thu', 'Meta ads set-up + Instagram Live', [
   'Make a Meta lead form (name, phone, business, team size) and connect it to SEEAKK',
   '7:30 pm: Instagram Live for 20 minutes, ending with “DM DEMO”'],
  dict(talk=18, leads=6, demos=2), 'Demo video L5 “Turn a monthly target into daily work”'),
 (15, 'Fri', 'Ads ready', [
   'Make 3 ads from your best reels; get the founder’s OK for ₹500 a day',
   'Call 10 more new businesses (M3)'],
  dict(talk=18, leads=6, demos=2), 'Animated reel A3 “Targets remembered only at month end”'),
 (16, 'Sat', 'Weekly review', [
   'Give every lost lead a reason in SEEAKK',
   'Weekly review: send this week’s numbers to the founder'],
  dict(talk=10, leads=3, demos=1), 'Demo video L6 “Days in stage: where deals get stuck”'),
 (17, 'Sun', 'Record, schedule and rest', [
   'Record 3 demo videos: L7, L8, L9',
   'Get next week’s 2 reels and 1 poster ready, then schedule all 6 posts'],
  dict(goal='Week 3 posts scheduled'), ''),
 (18, 'Mon', 'Ads live + find partners', [
   'Meta ads go live at ₹500 a day: call every ad lead within 15 minutes',
   'List 10 partners: digital agencies, consultants, CA firms'],
  dict(talk=18, leads=6, demos=2), 'Animated reel A4 “The manager who chases updates all day”'),
 (19, 'Tue', 'Call partners', [
   'Call 5 partners (M7)'],
  dict(talk=18, leads=7, demos=2), 'Demo video L7 “Loss of Business: every lost lead, with a reason”'),
 (20, 'Wed', 'Meet partners', [
   'Meet 2 partners and show them the demo'],
  dict(talk=18, leads=7, demos=2), 'Poster “From monthly target to daily plan (illustrative)”'),
 (21, 'Thu', 'Ads check', [
   'Meta ads: is a lead costing under ₹300? Pause the weakest ad',
   'Call the other 5 partners (M7)'],
  dict(talk=18, leads=7, demos=2), 'Demo video L8 “Supervisor approvals”'),
 (22, 'Fri', 'Ask for names', [
   'Ask every paying customer for 2 names (M8)'],
  dict(talk=18, leads=7, demos=2), 'Animated reel A5 “When staff leave, the chats stay”'),
 (23, 'Sat', 'Weekly review', [
   'Send the partner kit to partners who said yes: company profile PDF, 3 videos, M2',
   'Weekly review: send this week’s numbers to the founder'],
  dict(talk=10, leads=5, demos=1), 'Demo video L9 “Ask the AI assistant for today’s report” (only if live)'),
 (24, 'Sun', 'Record, schedule and rest', [
   'Record 3 demo videos: L10, L11, L12',
   'Get next week’s 2 reels and 1 poster ready, then schedule all 6 posts'],
  dict(goal='Week 4 posts scheduled'), ''),
 (25, 'Mon', 'Close the month', [
   'Call every demo that has not started a trial yet (M6)'],
  dict(talk=18, leads=7, demos=2), 'Animated reel A6 “Revenue you can trust”'),
 (26, 'Tue', 'Republic Day: a light day', [
   'No demos today: polite WhatsApp follow-ups only'],
  dict(talk=8, leads=3, demos=0), 'Demo video L10 “Stage rules: key details before a lead moves”'),
 (27, 'Wed', 'Two trial decisions', [
   'Meta ads: keep only the ads that bring demos'],
  dict(talk=18, leads=7, demos=2), 'Poster “What happens in a 7-day free trial”'),
 (28, 'Thu', 'Learn from trial users', [
   'Ask every trial user what would make SEEAKK a must-have, and write it down'],
  dict(talk=18, leads=7, demos=2), 'Demo video L11 “Customer chats on the lead page” (only if live)'),
 (29, 'Fri', 'Customer number 10', [
   'Ask every paying customer for 2 names (M8)',
   'Update every lead’s stage in SEEAKK'],
  dict(talk=18, leads=6, demos=1), 'Animated reel A7 “Every action on record”'),
 (30, 'Sat', 'Month review', [
   f'Month review: leads, demos, trials, paying and revenue vs target ({J["leads"]} · {J["demos"]} · {J["trials"]} · {J["total"]} · ₹{inr(J["mrr"])})',
   'Find your best lead source and the top 3 reasons for lost leads',
   'Send the January report to the founder and set February targets'],
  dict(talk=8, leads=4, demos=0), 'Demo video L12 “The manager’s 5-minute morning review”'),
 (31, 'Sun', 'Plan February and rest', [
   'Record 3 videos and schedule February week 1 posts'],
  dict(goal='February week 1 ready'), ''),
]
assert [d[0] for d in DAYS] == list(range(2, 32))
WD = {d[0]: d[1] for d in DAYS}
WDN = {'Mon': 'Monday', 'Tue': 'Tuesday', 'Wed': 'Wednesday', 'Thu': 'Thursday', 'Fri': 'Friday', 'Sat': 'Saturday', 'Sun': 'Sunday'}

# 20 free trials, one a working day; the day-3 check-in and day-7 decision move off Sundays and Republic Day
TRIAL_STARTS = [5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 18, 19, 20, 21, 22, 23, 25, 27, 28, 29]
PAID = {12: 1, 13: 2, 15: 3, 18: 4, 20: 5, 21: 6, 25: 7, 27: 8, 28: 9, 29: 10}   # target: paying customer number N on this day


def workday(d):
    while d <= 31 and (WD.get(d) == 'Sun' or d == 26):
        d += 1
    return d


TRIALS = {n: dict(start=[], check=[], decide=[]) for n in range(2, 32)}
for i, s in enumerate(TRIAL_STARTS, 1):
    TRIALS[s]['start'].append(i)
    for key, off in (('check', 3), ('decide', 7)):
        d = workday(s + off)
        if d <= 31:
            TRIALS[d][key].append(i)
for d, n in PAID.items():
    assert TRIALS[d]['decide'], d

T = dict(talk=0, leads=0, demos=0)
for d in DAYS:
    for k in T:
        T[k] += d[4].get(k, 0)
assert (T['leads'], T['demos'], len(TRIAL_STARTS), len(PAID)) == (J['leads'], J['demos'], J['trials'], J['total']), T

WEEKS = [(2, 10, 'Week 1', 'Existing leads and referrers'), (11, 17, 'Week 2', 'Demos and first payments'),
         (18, 24, 'Week 3', 'Partners and Meta ads'), (25, 31, 'Week 4', 'Close the month')]
WK = []
for a, b, name, focus in WEEKS:
    ds = [d for d in DAYS if a <= d[0] <= b]
    WK.append(dict(a=a, b=b, name=name, focus=focus, leads=sum(d[4].get('leads', 0) for d in ds), demos=sum(d[4].get('demos', 0) for d in ds),
                   trials=sum(1 for s in TRIAL_STARTS if a <= s <= b), paid=sum(1 for p in PAID if a <= p <= b)))
WKSTART = {w['a']: w for w in WK}


def actions(d):
    n, nm = d[0], d[4]
    acts = list(d[3])
    if nm.get('demos'):
        k = nm['demos']
        acts.insert(0, f'Give {k} demo{"s" if k > 1 else ""} · send M4 within 1 hour of each')
    return acts


def trial_items(n):
    t = TRIALS[n]
    out = [('Start', f'#{i}', f'Start trial #{i}: 30-minute set-up call, every user logs in today') for i in t['start']]
    out += [('Day 3', f'#{i}', f'Trial #{i} day-3 check-in: show the owner their dashboard') for i in t['check']]
    out += [('Day 7', f'#{i}', f'Trial #{i} day-7 decision call: ask to continue at ₹{PRICE} per user per month (M5)') for i in t['decide']]
    return out


# ---------------------------------------------------------------- page 4 of the report (January)
wrows = ''.join(f'<tr><td style="white-space:nowrap"><b>{w["name"]}</b> <span style="font-size:13px;color:var(--mu)">{w["a"]}–{w["b"]} Jan</span></td><td>{w["focus"]}</td><td class="n">{w["leads"]}</td><td class="n">{w["demos"]}</td><td class="n">{w["trials"]}</td><td class="n hi">{w["paid"]}</td></tr>' for w in WK)
SOURCES = [('Existing leads + own list', 50), ('Referrals', 60), ('Instagram + LinkedIn', 15), ('Partners', 10), ('Meta ads from 18 Jan', 25)]
assert sum(s[1] for s in SOURCES) == J['leads']
R[3] = rpage(4, f'''<div class="k">January 2027</div><h1>{J["total"]} companies, <span>₹{inr(J["mrr"])} a month.</span></h1>
<h2>Week by week</h2>
<table class="t"><tr><th>Week</th><th>Focus</th><th class="n">Leads</th><th class="n">Demos</th><th class="n">Trials</th><th class="n">Paying</th></tr>{wrows}
<tr class="tot"><td>January</td><td></td><td class="n">{J["leads"]}</td><td class="n">{J["demos"]}</td><td class="n">{J["trials"]}</td><td class="n">{J["total"]}</td></tr></table>
<h2>Where the {J["leads"]} leads come from</h2>
<div class="tiles" style="grid-template-columns:repeat(5,1fr)">{"".join(f'<div class="tile" style="padding:12px 12px"><div class="v">{v}</div><p style="margin-top:6px">{k}</p></div>' for k, v in SOURCES)}</div>
<div class="box" style="margin-top:14px"><b>Every working day:</b> talk to 18–20 people · 2 demos · 1 free trial started · zero pending follow-ups by 6 pm · 1 post on Instagram, Facebook and LinkedIn (scheduled every Sunday).</div>
<h2>Decisions needed from the founder</h2>
<ol class="dl">
  <li><b>Free trial rules:</b> who gets the 7-day trial and how customers pay after it.</li>
  <li><b>Meta ads:</b> approve ₹500 a day from 18 January (about ₹7,000 in January).</li>
  <li><b>Referral reward</b> for each paying company a customer or partner brings (for example, one free month).</li>
  <li><b>Hiring:</b> the caller at {ROWS[1]["total"]} paying companies, sales executive at {ROWS[2]["total"]}, support at {ROWS[3]["total"]}.</li>
  <li><b>Demo features:</b> which are live for customers today (AI assistant? WhatsApp?).</li>
  <li><b>30 minutes every Saturday</b> to review the week’s numbers and revenue.</li>
</ol>''')
open('report.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>SEEAKK target report 2027</title><style>{RCSS}</style></head><body>{"".join(R)}</body></html>')

# ---------------------------------------------------------------- daily plan pages
PCSS = FONTS + r"""
@page{size:148mm 210mm;margin:0}
.p{position:relative;width:148mm;height:210mm;overflow:hidden;background:#fff;page-break-after:always;padding:32px 34px 30px}
.top{display:flex;justify-content:space-between;align-items:center;font:700 10.5px B;letter-spacing:.18em;color:#a3a9ae;text-transform:uppercase}
.top img{width:84px}
.k{font:700 11px B;letter-spacing:.2em;color:var(--g2);text-transform:uppercase}
h1{font:700 26px/1.15 G;letter-spacing:-.01em}
h1 span{color:var(--g2)}
h2{font:700 16px/1.2 G;margin:16px 0 7px}
p{font:400 14px/1.5 G;color:#2b3036}
.date{display:flex;align-items:flex-end;gap:12px;margin-top:20px}
.date b{font:700 60px/.9 G}
.date div{padding-bottom:5px}
.date .dw{font:700 15px B;letter-spacing:.16em;color:var(--g2);text-transform:uppercase}
.date .dn{font:600 12px B;letter-spacing:.08em;color:#a3a9ae;text-transform:uppercase;margin-top:2px}
.wkb{margin-top:14px;padding:9px 12px;border-radius:12px;background:var(--ink);color:#fff;font:700 12.5px/1.35 B;letter-spacing:.03em}
.wkb span{color:#9ed27e}
.ttl{font:700 23px/1.2 G;margin-top:12px}
.lbl{font:700 10.5px B;letter-spacing:.18em;color:#a3a9ae;text-transform:uppercase;margin:16px 0 7px}
.ck{list-style:none}
.ck li{display:flex;gap:12px;align-items:flex-start;font:400 15px/1.4 G;color:#1e2227;padding:8px 0;border-bottom:1.5px solid #EEF0EA}
.ck li::before{content:'';flex-shrink:0;width:19px;height:19px;border:2px solid #9aa0a6;border-radius:6px;margin-top:1px}
.ck a,.ln{color:var(--dg);font-weight:700;text-decoration:none;border-bottom:1.5px solid #bfe0aa}
.chips{display:flex;flex-wrap:wrap;gap:7px}
.chip{display:flex;align-items:center;gap:7px;padding:6px 11px 6px 6px;border-radius:999px;border:1.5px solid var(--ln);font:700 14px G;color:var(--ink);text-decoration:none}
.chip i{font-style:normal;padding:3px 8px;border-radius:999px;background:var(--soft);color:var(--dg);font:700 11px B;letter-spacing:.06em;text-transform:uppercase}
.chip.pay i{background:var(--dg);color:#fff}
.nums{display:flex;gap:8px}
.nm{flex:1;border-radius:14px;background:#F5F6F2;padding:9px 6px;text-align:center}
.nm b{display:block;font:700 25px/1 G}
.nm span{display:block;font:700 9.5px B;letter-spacing:.12em;color:#8f959b;text-transform:uppercase;margin-top:4px}
.nm.z b{color:#c3c7c0}
.nm.hi{background:var(--dg)}.nm.hi b,.nm.hi span{color:#fff}
.goal{border-radius:14px;background:var(--soft);padding:12px 15px;font:700 16px/1.35 G;color:var(--dg)}
.post{display:flex;gap:11px;align-items:center;border-radius:14px;border:1.5px solid var(--ln);padding:10px 13px;font:400 14px/1.4 G}
.post svg{flex-shrink:0}
.foot{position:absolute;left:34px;right:34px;bottom:22px;display:flex;justify-content:space-between;font:600 10.5px B;letter-spacing:.1em;color:#a3a9ae;text-transform:uppercase}
.foot a{color:var(--g2);text-decoration:none}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:5px;margin-top:10px}
.cal .h{font:700 10px B;letter-spacing:.12em;color:#a3a9ae;text-align:center;text-transform:uppercase}
.cal a,.cal i{display:block;height:40px;border-radius:11px;text-decoration:none;text-align:center;font:700 16px/40px G}
.cal a{background:var(--soft);color:var(--dg)}
.cal a.sun{background:#F5F6F2;color:#8f959b}
.cal a.w{background:var(--dg);color:#fff}
.cal i{font-style:normal;color:#d0d3cd}
.lk{display:grid;grid-template-columns:1fr 1fr;gap:7px;margin-top:8px}
.lk a{display:block;padding:9px 12px;border-radius:12px;border:1.5px solid var(--ln);font:700 13px G;color:var(--ink);text-decoration:none}
.lk a span{display:block;font:600 9.5px B;letter-spacing:.1em;color:#a3a9ae;text-transform:uppercase}
.row{display:flex;gap:12px;align-items:flex-start;padding:8px 0;border-bottom:1.5px solid #EEF0EA}
.row .tm{width:88px;flex-shrink:0;font:700 14px B;color:var(--dg)}
.row p{font-size:14px}
table.f{width:100%;border-collapse:collapse;font:400 13px G}
table.f th{font:700 9.5px B;letter-spacing:.12em;text-transform:uppercase;color:#8f959b;text-align:left;padding:5px 4px;border-bottom:2px solid var(--ln)}
table.f th.n,table.f td.n{text-align:right}
table.f td{padding:7px 4px;border-bottom:1.5px solid #EEF0EA}
table.f td.n{font-weight:700}
.msg{border:1.5px solid var(--ln);border-radius:16px;padding:11px 13px;margin-top:9px}
.msg h3{font:700 14px G}
.msg .en{font:400 12.3px/1.42 G;color:#2b3036;margin-top:4px}
.msg .ml{font:600 12.3px/1.55 A,AL,G;color:#1f3b12;margin-top:6px;padding:7px 10px;border-radius:10px;background:var(--soft)}
.sm{font:600 11px/1.4 B;color:#8f959b;letter-spacing:.04em}
"""
LOGO = '<img src="logo.png">'
PLAY = '<svg width="28" height="28" viewBox="0 0 30 30"><circle cx="15" cy="15" r="15" fill="#F2F7EE"/><path d="M12 9.5 L21 15 L12 20.5 Z" fill="#007232"/></svg>'
LINKS = [('SEEAKK set-up', 'demo'), ('weekly review', 'how'), ('Month review', 'how')]


def linkify(text):
    text = re.sub(r'\bM([1-9])\b', lambda m: f'<a href="#m{m.group(1)}">M{m.group(1)}</a>', text)
    for phrase, anchor in LINKS[:1]:
        text = text.replace(phrase, f'<a href="#{anchor}">{phrase}</a>')
    return text


def pg(body, top_left='January daily plan', anchor='', foot=True):
    a = f' id="{anchor}"' if anchor else ''
    f = '<div class="foot"><span>SEEAKK · January plan</span><a href="#cal">← Calendar</a></div>' if foot else ''
    return f'<div class="p"{a}><div class="top"><span>{top_left}</span>{LOGO}</div>{body}{f}</div>'


P = []
cal = ''.join(f'<div class="h">{d}</div>' for d in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
cal += '<i>28</i><i>29</i><i>30</i><i>31</i><i>1</i>'
for n in range(2, 32):
    c = 'sun' if WD[n] == 'Sun' else ('w' if n in PAID else '')
    cal += f'<a class="{c}" href="#d{n}">{n}</a>'
P.append(pg(f'''<div class="k" style="margin-top:16px">January 2027 · sales and content</div>
<h1 style="margin-top:5px">{J["total"]} companies, <span>₹{inr(J["mrr"])} a month.</span></h1>
<div class="nums" style="margin-top:12px"><div class="nm"><b>{J["leads"]}</b><span>Leads</span></div><div class="nm"><b>{J["demos"]}</b><span>Demos</span></div><div class="nm"><b>{J["trials"]}</b><span>Free trials</span></div><div class="nm hi"><b>{J["total"]}</b><span>Paying</span></div></div>
<div class="lbl" style="margin-top:14px">Tap today’s date</div>
<div class="cal">{cal}</div>
<p class="sm" style="margin-top:6px">Dark green: a paying-customer target that day. Grey: Sundays, record and schedule.</p>
<div class="lk">
 <a href="#how"><span>Start here</span>How my day works</a>
 <a href="#demo"><span>How to</span>20-minute demo + set-up</a>
 <a href="#trial"><span>How to</span>7-day free trial</a>
 <a href="#answers"><span>When they ask</span>Answers and price</a>
 <a href="#content"><span>Content</span>Posting on autopilot</a>
 <a href="#m1"><span>Copy and send</span>Messages M1–M9</a>
</div>''', anchor='cal', foot=False))

wtab = ''.join(f'<tr><td><b>{w["name"]}</b> · {w["a"]}–{w["b"]} Jan<br><span style="color:var(--mu)">{w["focus"]}</span></td><td class="n">{w["leads"]}</td><td class="n">{w["demos"]}</td><td class="n">{w["trials"]}</td><td class="n" style="color:var(--dg)">{w["paid"]}</td></tr>' for w in WK)
P.append(pg(f'''<div class="k" style="margin-top:16px">Start here</div><h1 style="margin-top:5px">How my day <span>works.</span></h1>
<div style="margin-top:8px">
 <div class="row"><div class="tm">9:30</div><p><b>Plan (15 min):</b> today’s page, the SEEAKK dashboard, pending follow-ups, trial calls.</p></div>
 <div class="row"><div class="tm">10:00–12:30</div><p><b>Calls and WhatsApp:</b> new leads first, then trial calls, then new people.</p></div>
 <div class="row"><div class="tm">12:30</div><p><b>Check today’s post is live.</b> Reply to comments and DMs.</p></div>
 <div class="row"><div class="tm">2:00–5:00</div><p><b>Demos and trial set-ups:</b> slots at 2:30, 3:30 and 4:30.</p></div>
 <div class="row" style="border:0"><div class="tm">5:00–6:00</div><p><b>Follow-ups.</b> Update every lead in SEEAKK. Zero pending by 6 pm.</p></div>
</div>
<h2>Saturday: weekly review (10 minutes)</h2>
<p>Send the founder 5 numbers from the SEEAKK dashboard: leads, demos, trials, paying companies, pending follow-ups. Plus one change for next week.</p>
<h2>Week targets</h2>
<table class="f"><tr><th>Week</th><th class="n">Leads</th><th class="n">Demos</th><th class="n">Trials</th><th class="n">Paying</th></tr>{wtab}</table>''', anchor='how'))

for d in DAYS:
    n, wd, title, _, nm, post = d
    band = ''
    if n in WKSTART:
        w = WKSTART[n]
        band = f'<div class="wkb">{w["name"]} starts: {w["focus"]} · <span>{w["leads"]} leads · {w["demos"]} demos · {w["trials"]} trials · {w["paid"]} paying</span></div>'
    lis = ''.join(f'<li><span>{linkify(a)}</span></li>' for a in actions(d))
    ti = trial_items(n)
    chips = ''.join(f'<a class="chip" href="#trial"><i>{k}</i>Trial {v}</a>' for k, v, _ in ti)
    if n in PAID:
        chips += f'<a class="chip pay" href="#m5"><i>Goal</i>Paying customer #{PAID[n]}</a>'
    trials = f'<div class="lbl">Trials today</div><div class="chips">{chips}</div>' if chips else ''
    if 'goal' in nm:
        numbers = f'<div class="goal">{nm["goal"]}</div>'
    else:
        numbers = '<div class="nums">' + ''.join(
            f'<div class="nm{" z" if not nm.get(k) else ""}"><b>{nm.get(k) or "–"}</b><span>{lab}</span></div>'
            for k, lab in [('talk', 'Talk to'), ('leads', 'New leads'), ('demos', 'Demos')]) + '</div>'
    postb = f'<div class="lbl">Post today · Instagram, Facebook, LinkedIn</div><div class="post">{PLAY}<span>{post}</span></div>' if post else ''
    P.append(pg(f'''<div class="date"><b>{n}</b><div><div class="dw">{WDN[wd]} · January</div><div class="dn">Day {n - 1} of 30</div></div></div>
{band}<div class="ttl">{title}</div>
<div class="lbl">Do today</div><ul class="ck">{lis}</ul>{trials}
<div class="lbl">Today’s numbers</div>{numbers}{postb}''', top_left=f'{wd} {n} January', anchor=f'd{n}'))

P.append(pg('''<div class="k" style="margin-top:16px">Toolkit</div><h1 style="margin-top:5px">The 20-minute <span>demo.</span></h1>
<div style="margin-top:8px">
 <div class="row"><div class="tm">0–3 min</div><p><b>Ask:</b> how many people handle enquiries, where leads come from, how follow-ups are tracked, what hurts most.</p></div>
 <div class="row"><div class="tm">3–13 min</div><p><b>Show only 3 features</b> that fix their pain: ad leads go cold → Meta import and auto-assign; forgotten follow-ups → mandatory follow-up; no visibility → dashboard.</p></div>
 <div class="row"><div class="tm">13–16 min</div><p><b>The manager’s view:</b> who is on track, who is falling behind, which leads need attention.</p></div>
 <div class="row" style="border:0"><div class="tm">16–20 min</div><p><b>Offer the 7-day free trial</b> and book the set-up call. Send M4 within 1 hour.</p></div>
</div>
<h2>SEEAKK set-up for your own sales</h2>
<p><b>Stages:</b> New → Contacted → Demo booked → Demo done → Free trial → Paying, or Loss of Business with a reason.<br>
<b>Sources:</b> Existing lead · Referral · My list · Instagram · LinkedIn · Partner · Meta ads.<br>
<b>Demo account:</b> sample names and numbers only. Show only features that are live for customers today.</p>''', top_left='Toolkit', anchor='demo'))

P.append(pg(f'''<div class="k" style="margin-top:16px">Toolkit</div><h1 style="margin-top:5px">The 7-day <span>free trial.</span></h1>
<h2>Good fit for a trial</h2>
<ul class="ck"><li><span>3 or more people handle enquiries</span></li><li><span>New enquiries every week</span></li><li><span>The owner or sales head joins the set-up and the day-7 call</span></li></ul>
<h2>The 7 days</h2>
 <div class="row"><div class="tm">Day 0</div><p><b>Set-up call (30 min):</b> users, stages, lead sources, targets, their current leads. Every user logs in today.</p></div>
 <div class="row"><div class="tm">Day 1</div><p><b>WhatsApp check:</b> has everyone logged in and added follow-ups?</p></div>
 <div class="row"><div class="tm">Day 3</div><p><b>Check-in call:</b> show the owner their dashboard: pending follow-ups, who is on track.</p></div>
 <div class="row" style="border:0"><div class="tm">Day 7</div><p><b>Decision call (M5):</b> continue at ₹{PRICE} per user per month. If not, record the reason in SEEAKK.</p></div>
<p class="sm" style="margin-top:8px">Trial numbers (#1 to #20) on the day pages are in the order you start them.</p>''', top_left='Toolkit', anchor='trial'))

P.append(pg(f'''<div class="k" style="margin-top:16px">Toolkit</div><h1 style="margin-top:5px">When they ask, <span>you answer.</span></h1>
<div style="margin-top:8px">
 <div class="row"><div class="tm" style="width:124px">“What’s the price?”</div><p>₹{PRICE} per user per month, after a 7-day free trial. A team of 5 is ₹{inr(PRICE * 5)} a month, about ₹{PRICE // 30} a day per person.</p></div>
 <div class="row"><div class="tm" style="width:124px">“We use Excel or a CRM.”</div><p>Keep what works. SEEAKK makes follow-ups happen, not only records them. We bring your leads in during the trial.</p></div>
 <div class="row"><div class="tm" style="width:124px">“My staff won’t use it.”</div><p>It’s built for that: the next follow-up needs a date, pending follow-ups come first, and you see who is on track.</p></div>
 <div class="row"><div class="tm" style="width:124px">“We’re too small.”</div><p>SEEAKK is built for teams of 3 to 30. With 3 users it’s ₹{inr(PRICE * 3)} a month.</p></div>
 <div class="row"><div class="tm" style="width:124px">“Not now, we’re busy.”</div><p>The trial is free for 7 days, and the set-up is one call that I do with you.</p></div>
 <div class="row" style="border:0"><div class="tm" style="width:124px">“Is there an app?”</div><p>Use it in any browser at seeakk.com, on a phone too. A mobile app is in development.</p></div>
</div>''', top_left='Toolkit', anchor='answers'))

P.append(pg('''<div class="k" style="margin-top:16px">Toolkit</div><h1 style="margin-top:5px">Posting on <span>autopilot.</span></h1>
<h2>Sunday, about 1.5 hours</h2>
 <div class="row"><div class="tm" style="width:22px">1</div><p><b>Record 3 demo videos</b> on the real SEEAKK screen.</p></div>
 <div class="row"><div class="tm" style="width:22px">2</div><p><b>Get 2 animated reels</b> (ask Claude) and <b>1 poster</b> (ChatGPT + the knowledge file).</p></div>
 <div class="row" style="border:0"><div class="tm" style="width:22px">3</div><p><b>Schedule all 6 posts:</b> Instagram and Facebook in Meta Business Suite, LinkedIn with its own scheduler.</p></div>
<h2>Every day, 10 minutes</h2>
<p>Check the post is live, reply to every comment and DM within 1 hour (M9), share it on your WhatsApp status.</p>
<h2>The week</h2>
<table class="f"><tr><th>Mon</th><th>Tue</th><th>Wed</th><th>Thu</th><th>Fri</th><th>Sat</th></tr>
<tr><td>Animated reel</td><td>Demo video</td><td>Poster</td><td>Demo video</td><td>Animated reel</td><td>Demo video</td></tr></table>
<h2>A demo video in 4 parts (60 seconds)</h2>
<p><b>0–3 s</b> the problem in one line · <b>3–40 s</b> one feature on the real screen · <b>40–55 s</b> what the manager gets · <b>55–60 s</b> “DM DEMO”. Sample data only; WhatsApp in words, no logos.</p>''', top_left='Toolkit', anchor='content'))

MSGS = [
 ('M1', 'Ask a referrer',
  'Hi [name], happy new year! I’ve launched SEEAKK, sales software that gives every lead an owner and a planned follow-up. I’m looking for business owners with 3 or more people handling enquiries. Who are 3 people you know who should see it?',
  'Hi [name], Happy New Year! ഞാൻ SEEAKK launch ചെയ്തു. ഓരോ lead-നും ഒരു owner-ഉം, ഓരോ follow-up-നും കൃത്യമായ date-ഉം time-ഉം ഉറപ്പാക്കുന്ന sales software ആണ്. 3-ഓ അതിൽ കൂടുതലോ staff enquiries handle ചെയ്യുന്ന business owners-നെയാണ് ഞാൻ നോക്കുന്നത്. ഇത് കാണേണ്ട 3 പേരെ പറഞ്ഞു തരാമോ?'),
 ('M2', 'A message the referrer forwards',
  'Introducing [your name] from SEEAKK, a sales execution platform with CRM built in: every lead gets an owner, every follow-up is planned, and you see your team’s performance at a glance. 7-day free trial. WhatsApp: +91 62381 01415',
  'SEEAKK-ലെ [your name]-നെ പരിചയപ്പെടുത്തുന്നു. CRM ഉൾപ്പെടെയുള്ള sales execution platform ആണ് SEEAKK. ഓരോ lead-നും owner, ഓരോ follow-up-ഉം plan ചെയ്തത്, team-ന്റെ performance ഒറ്റ നോട്ടത്തിൽ. 7 ദിവസം free trial. WhatsApp: +91 62381 01415'),
 ('M3', 'First message to a lead',
  'Hi [name], this is [you] from SEEAKK. How many people handle your enquiries, and how do you track their follow-ups today? SEEAKK is built for exactly that. Can I show you in 20 minutes: today at 4 pm or tomorrow at 11 am?',
  'Hi [name], SEEAKK-ൽ നിന്ന് [you] ആണ്. നിങ്ങളുടെ business-ൽ എത്ര പേരാണ് enquiries handle ചെയ്യുന്നത്? അവരുടെ follow-ups ഇപ്പോൾ എങ്ങനെയാണ് track ചെയ്യുന്നത്? ഇതിനു വേണ്ടി ഉണ്ടാക്കിയതാണ് SEEAKK. 20 മിനിറ്റിൽ കാണിച്ചു തരാം: ഇന്ന് 4 മണിക്കോ നാളെ 11 മണിക്കോ?'),
 ('M4', 'After the demo: start the free trial',
  'Thanks for your time today, [name]. What we saw: [their problem] → [SEEAKK feature]. Next step: a 7-day free trial for your team. I’ll set it up with you in one 30-minute call. Shall we start on [day, time]?',
  'ഇന്നത്തെ സമയത്തിന് നന്ദി, [name]. നമ്മൾ കണ്ടത്: [their problem] → [SEEAKK feature]. അടുത്ത step: നിങ്ങളുടെ team-ന് 7 ദിവസത്തെ free trial. 30 മിനിറ്റിന്റെ ഒരു call-ൽ ഞാൻ നിങ്ങളോടൊപ്പം setup ചെയ്യാം. [day, time]-ന് തുടങ്ങട്ടെ?'),
 ('M5', 'Trial day 7: continue',
  f'Hi [name], your 7-day free trial ends today. To keep going, SEEAKK is ₹{PRICE} per user per month: for your [n] users, that’s ₹[amount] a month. Shall I share the payment details so your team continues without a break?',
  f'Hi [name], നിങ്ങളുടെ 7 ദിവസത്തെ free trial ഇന്ന് കഴിയും. തുടരാൻ ഒരു user-ന് മാസം ₹{PRICE} ആണ്: നിങ്ങളുടെ [n] users-ന് മാസം ₹[amount]. Team-ന്റെ work മുടങ്ങാതെ തുടരാൻ payment details അയക്കട്ടെ?'),
 ('M6', 'No reply (2 days later, at most twice)',
  'Hi [name], just checking in. Shall we keep 20 minutes for the SEEAKK demo this week? Reply 1 for Thursday or 2 for Friday.',
  'Hi [name], ഒന്ന് ഓർമ്മിപ്പിക്കാൻ. ഈ ആഴ്ച SEEAKK demo-ക്ക് 20 മിനിറ്റ് മാറ്റി വെക്കട്ടെ? വ്യാഴാഴ്ചക്ക് 1, വെള്ളിയാഴ്ചക്ക് 2 എന്ന് reply ചെയ്താൽ മതി.'),
 ('M7', 'Partner pitch',
  'Your clients pay for leads, and many go cold because nobody follows up in time. SEEAKK gives every lead an owner and a planned follow-up, and Meta leads come in automatically. Let’s partner: you introduce clients, we set them up, and you earn [partner reward] for every paying customer.',
  'നിങ്ങളുടെ clients leads-ന് പണം മുടക്കുന്നുണ്ട്, പക്ഷേ സമയത്ത് follow-up ഇല്ലാതെ പല leads-ഉം cold ആകും. SEEAKK ഓരോ lead-നും owner-ഉം planned follow-up-ഉം നൽകുന്നു; Meta leads automatic ആയി വരും. നമുക്ക് partner ആകാം: നിങ്ങൾ clients-നെ introduce ചെയ്യൂ, setup ഞങ്ങൾ ചെയ്യാം, ഓരോ paying customer-നും [partner reward].'),
 ('M8', 'Ask a customer for names',
  'Glad SEEAKK is helping your team, [name]. Who are 2 business owners you know whose teams handle a lot of enquiries? I’ll take good care of them.',
  'SEEAKK നിങ്ങളുടെ team-ന് ഉപകാരപ്പെടുന്നതിൽ സന്തോഷം, [name]. ഒരുപാട് enquiries handle ചെയ്യുന്ന team ഉള്ള 2 business owners-നെ പറഞ്ഞു തരാമോ? ഞാൻ നന്നായി നോക്കിക്കോളാം.'),
 ('M9', 'Reply to “DEMO” on Instagram or LinkedIn',
  'Thanks for your message! Two quick questions: 1) What is your business? 2) How many people handle your enquiries? Then pick a time for a 20-minute demo: today at 4 pm or tomorrow at 11 am?',
  'Message-ന് നന്ദി! രണ്ട് ചോദ്യം: 1) നിങ്ങളുടെ business എന്താണ്? 2) എത്ര പേരാണ് enquiries handle ചെയ്യുന്നത്? എന്നിട്ട് 20 മിനിറ്റ് demo-ക്ക് ഒരു സമയം പറയൂ: ഇന്ന് 4 മണിക്കോ നാളെ 11 മണിക്കോ?'),
]
MTXT = {k: en for k, _, en, _ in MSGS}
for gi in range(0, 9, 3):
    head = ('<div class="k" style="margin-top:14px">Copy and send</div><h1 style="margin-top:4px">Messages, <span>English and Malayalam.</span></h1>'
            if gi == 0 else '<div style="height:6px"></div>')
    body = ''.join(f'<div class="msg" id="m{k[1]}"><h3><span class="gr">{k}</span> · {t}</h3><div class="en">{en}</div><div class="ml">{ml}</div></div>' for k, t, en, ml in MSGS[gi:gi + 3])
    P.append(pg(head + body, top_left='Messages'))

open('daily.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>SEEAKK January daily plan</title><style>{PCSS}</style></head><body>{"".join(P)}</body></html>')

# ---------------------------------------------------------------- bookmarks for both PDFs
NAMES = {'cal': 'Calendar', 'how': 'How my day works', 'demo': 'Toolkit: 20-minute demo and set-up', 'trial': 'Toolkit: 7-day free trial',
         'answers': 'Toolkit: answers and price', 'content': 'Toolkit: posting on autopilot', 'm1': 'Messages M1-M9'}
NAMES.update({f'd{n}': f'{wd} {n} Jan - {title}' for n, wd, title, *_ in DAYS})
TOC = []
for i, html in enumerate(P):
    m = re.search(r'<div class="p" id="(\w+)"', html) or re.search(r'<div class="msg" id="(m1)"', html)
    if m:
        TOC.append([2 if m.group(1).startswith('d') else 1, NAMES[m.group(1)], i + 1])
json.dump({'report': [[1, t, i + 1] for i, t in enumerate(['Summary', 'Month by month', 'Survival: break-even, team, ads', 'January'])],
           'daily': TOC}, open('bookmarks.json', 'w'), indent=1)

# ---------------------------------------------------------------- tasks for the project management import
DUE = lambda n: datetime(2027, 1, n, 12, 30, tzinfo=timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')   # 6:00 pm IST
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.') + f'{datetime.now(timezone.utc).microsecond // 1000:03d}Z'
MEDIUM = ('Record', 'schedule', 'Schedule', 'Instagram Live', 'Write down', 'stories', 'Update every', 'Thank')
tasks = []


def msg_note(text):
    refs = sorted(set(re.findall(r'\bM([1-9])\b', text)))
    return ''.join(f' Message M{r}: "{MTXT["M" + r]}"' for r in refs)


for d in DAYS:
    n, wd, title, _, nm, post = d
    acts = actions(d)
    for j, a in enumerate(acts):
        desc = a + '.'
        if j == 0 and 'goal' not in nm:
            desc += f' Today’s numbers: talk to {nm["talk"]} people · {nm["leads"]} new leads · {nm["demos"]} demos.'
        if j == 0 and 'goal' in nm:
            desc += f' Goal: {nm["goal"]}.'
        if 'Weekly review' in a or 'Month review' in a:
            w = next(w for w in WK if w['a'] <= n <= w['b'])
            desc += f' {w["name"]} target: {w["leads"]} leads · {w["demos"]} demos · {w["trials"]} trials · {w["paid"]} paying.'
            if 'Month review' in a:
                desc += f' January target: {J["leads"]} leads · {J["demos"]} demos · {J["trials"]} trials · {J["total"]} paying · ₹{inr(J["mrr"])} a month.'
        if 'SEEAKK set-up' in a:
            desc = desc.replace(' (see SEEAKK set-up)', '') + (' Stages: New → Contacted → Demo booked → Demo done → Free trial → Paying, or Loss of Business with a reason.'
                    ' Sources: Existing lead, Referral, My list, Instagram, LinkedIn, Partner, Meta ads. Demo account: sample names and numbers only.')
            a = a.replace(' (see SEEAKK set-up)', '')
        desc += msg_note(a)
        pr = 'MEDIUM' if any(k in a for k in MEDIUM) else 'HIGH'
        tasks.append((a, desc, pr, n))
    ti = trial_items(n)
    if ti:
        t = TRIALS[n]
        parts = [(lab, t[key]) for lab, key in (('start', 'start'), ('day-3 check-in', 'check'), ('day-7 decision', 'decide')) if t[key]]
        title_t = 'Trials: ' + ' · '.join(f'{lab} ' + ', '.join(f'#{i}' for i in ids) for lab, ids in parts)
        desc = ' · '.join(full for _, _, full in ti) + '.'
        if n in PAID:
            desc += f' Goal today: paying customer #{PAID[n]} of {J["total"]}.'
        if any(k == 'Day 7' for k, _, _ in ti):
            desc += msg_note('M5')
        tasks.append((title_t, desc, 'HIGH', n))
    if post:
        how = 'Post it today on Instagram, Facebook and LinkedIn.' if n == 2 else 'Scheduled on Sunday in Meta Business Suite (Instagram, Facebook) and on LinkedIn. Check it is live by 12:30 pm.'
        tasks.append((f'Post: {post}', how + ' Reply to every comment and DM within 1 hour, share it on WhatsApp status.' + msg_note('M9'), 'MEDIUM', n))

buf = io.StringIO()
wr = csv.writer(buf, quoting=csv.QUOTE_ALL, lineterminator='\n')
wr.writerow(['Task Number', 'Title', 'Description', 'Status', 'Priority', 'Assignee Email', 'Due Date', 'Created At'])
for i, (t, desc, pr, n) in enumerate(tasks, 5):   # tasks 1-4 already exist in the tool
    wr.writerow([str(i), t, desc, 'To Do', pr, '', DUE(n), NOW])
open('../SEEAKK-January-Tasks-Import.csv', 'w', encoding='utf-8', newline='').write(buf.getvalue().rstrip('\n'))
# quoted header like the template, which quotes only values
hdr, rest = open('../SEEAKK-January-Tasks-Import.csv', encoding='utf-8').read().split('\n', 1)
open('../SEEAKK-January-Tasks-Import.csv', 'w', encoding='utf-8', newline='').write(hdr.replace('"', '') + '\n' + rest)

print('report pages', len(R), '· daily pages', len(P), '· tasks', len(tasks), '· January', T, 'trials', len(TRIAL_STARTS), 'paying', len(PAID))
