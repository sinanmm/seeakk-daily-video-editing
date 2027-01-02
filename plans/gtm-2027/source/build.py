# Builds the two SEEAKK plan documents:
#   founder.html -> 16:9 slide deck to present the 6-month plan to the founder
#   daily.html   -> A5 January daily plan, one page per day, with a tappable calendar
# Run:  python3 build.py && node render.cjs && python3 bookmarks.py
import json
import re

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

# ------------------------------------------------------------------ shared numbers (planning targets)
MONTHS = [  # month, focus, key actions, leads, demos, pilots, new paying, total paying
    ('Jan', 'Network and first pilots', 'Call 30 referrers · 30 demos · 10 pilots · 2 Founding Customers', 120, 30, 10, 2, 2),
    ('Feb', 'Turn pilots into customers', 'Close pilots · referral reward · first 3 partners', 200, 40, 14, 6, 8),
    ('Mar', 'Proof and first ads', 'First customer story · Meta ads test · first helper joins', 300, 50, 18, 10, 18),
    ('Apr', 'Scale what works', 'More budget only on winning ads · sales executive · 5 partners', 450, 60, 22, 12, 30),
    ('May', 'Industry focus', 'Industry demos · 3 customer stories · support person', 600, 70, 25, 15, 45),
    ('Jun', 'Go international', 'English content · partner in a new market · written sales system', 750, 80, 28, 15, 60),
]
t = 0
for m in MONTHS:
    t += m[6]
    assert t == m[7]
assert t == 60

# ================================================================== FOUNDER DECK (1280 x 720)
DCSS = FONTS + r"""
@page{size:1280px 720px;margin:0}
.s{position:relative;width:1280px;height:720px;overflow:hidden;background:#fff;page-break-after:always;padding:64px 80px}
.s .lg{position:absolute;right:64px;top:50px;width:150px}
.s .pn{position:absolute;right:70px;bottom:36px;font:700 14px B;color:#a3a9ae;letter-spacing:.1em}
.s .ftl{position:absolute;left:80px;bottom:36px;font:600 13px B;color:#a3a9ae;letter-spacing:.12em;text-transform:uppercase}
.k{font:700 15px B;letter-spacing:.24em;color:var(--g2);text-transform:uppercase}
h1{font:700 46px/1.1 G;letter-spacing:-.01em;margin-top:10px}
h1 span{color:var(--g2)}
.sub{font:400 22px/1.45 G;color:var(--mu);margin-top:14px;max-width:960px}
.tiles{display:grid;gap:20px;margin-top:40px}
.tile{border:2px solid var(--ln);border-radius:26px;padding:24px 26px}
.tile h3{font:700 24px/1.2 G}
.tile p{font:400 18px/1.45 G;color:#3a3f45;margin-top:8px}
.tag{display:inline-block;padding:5px 12px;border-radius:999px;background:var(--soft);color:var(--dg);font:700 14px B;letter-spacing:.04em;margin-bottom:12px}
.big{font:700 64px/1 G}
.lab{font:700 15px B;letter-spacing:.16em;text-transform:uppercase;color:var(--mu);margin-top:8px}
.note{font:600 15px/1.4 B;color:#8f959b;letter-spacing:.03em}
table.m{width:100%;border-collapse:separate;border-spacing:0;margin-top:30px;font:400 19px/1.35 G}
table.m th{font:700 14px B;letter-spacing:.12em;text-transform:uppercase;color:#fff;background:var(--dg);padding:12px 16px;text-align:left}
table.m th:first-child{border-top-left-radius:16px}table.m th:last-child{border-top-right-radius:16px}
table.m td{padding:13px 16px;border-bottom:1.5px solid var(--ln);vertical-align:middle}
table.m td.n{text-align:right;font-weight:700;font-variant-numeric:tabular-nums}
table.m td.t{color:var(--dg);font-size:24px}
ul.d{list-style:none;margin-top:26px}
ul.d li{font:400 22px/1.4 G;color:#2b3036;padding:12px 0 12px 46px;position:relative;border-bottom:1.5px solid var(--ln)}
ul.d li::before{content:attr(data-n);position:absolute;left:0;top:11px;width:32px;height:32px;border-radius:50%;background:var(--g);color:#fff;font:700 17px/32px G;text-align:center}
"""


def slide(n, body):
    return (f'<div class="s"><img class="lg" src="logo.png">{body}'
            f'<div class="ftl">SEEAKK · Sales and marketing plan 2027</div><div class="pn">{n:02d}</div></div>')


S = []
S.append('''<div class="s" style="padding:0">
  <svg style="position:absolute;left:0;top:0" width="1280" height="720" viewBox="0 0 1280 720">
    <defs><linearGradient id="w1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C9E6B6"/><stop offset="1" stop-color="#79B657"/></linearGradient>
    <linearGradient id="w2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#79B657"/><stop offset="1" stop-color="#2f7d1f"/></linearGradient></defs>
    <path d="M1280 330 C 1150 380 1100 470 1010 530 C 920 590 830 600 760 650 C 730 675 715 700 708 720 H1280 Z" fill="url(#w1)" opacity=".6"/>
    <path d="M1280 450 C 1200 480 1160 550 1090 590 C 1010 635 950 650 900 690 C 885 702 878 712 874 720 H1280 Z" fill="url(#w2)"/>
  </svg>
  <img src="logo.png" style="position:absolute;left:80px;top:90px;width:300px">
  <div style="position:absolute;left:80px;top:230px;right:80px">
    <div class="k">Sales and marketing plan · January to June 2027</div>
    <div style="font:700 60px/1.08 G;margin-top:16px;letter-spacing:-.01em">60 paying companies<br><span style="color:var(--g2)">by 30 June 2027.</span></div>
    <div class="sub" style="max-width:720px">How we get there: referrals, Instagram videos, partners and, from March, Meta ads. Built for a one-person start that grows with revenue.</div>
  </div>
  <div style="position:absolute;left:80px;bottom:60px;font:600 15px/1.6 B;letter-spacing:.12em;color:#8a9097;text-transform:uppercase">Prepared by the co-founder, sales and marketing · January 2027</div>
</div>''')

S.append(slide(2, '''<div class="k">Where we start</div><h1>Product ready. <span>Now we need customers.</span></h1>
<div class="tiles" style="grid-template-columns:repeat(4,1fr)">
  <div class="tile"><div class="tag">Product</div><h3>Live on the web</h3><p>Customers log in at seeakk.com from any browser. Mobile app in development.</p></div>
  <div class="tile"><div class="tag">Team</div><h3>One person</h3><p>I run sales and content today. The plan adds help only when revenue pays for it.</p></div>
  <div class="tile"><div class="tag">Network</div><h3>Referrers and first leads</h3><p>People ready to introduce us to business owners, and a few leads already waiting.</p></div>
  <div class="tile"><div class="tag">Marketing</div><h3>Tools ready</h3><p>Company profile PDF, daily Instagram reels, and a knowledge file for posters.</p></div>
</div>
<div style="margin-top:34px;padding:22px 28px;border-radius:22px;background:var(--ink);color:#fff;font:700 24px/1.4 G">What is missing: <span style="color:#9ed27e">paying customers and a repeatable way to win them.</span> This plan builds both.</div>'''))

S.append(slide(3, '''<div class="k">The goal, worked backwards</div><h1>60 customers means <span>330 demos.</span></h1>
<div class="sub">The same reverse-engineering method SEEAKK teaches its customers, used on our own sales.</div>
<div style="display:flex;align-items:center;justify-content:space-between;margin-top:56px">
  <div style="text-align:center;width:230px"><div class="big">2,400</div><div class="lab">leads</div></div>
  <div style="text-align:center;font:700 16px B;color:var(--g2)">1 in 7<br><span style="font-size:34px">→</span><br>book a demo</div>
  <div style="text-align:center;width:230px"><div class="big">330</div><div class="lab">demos</div></div>
  <div style="text-align:center;font:700 16px B;color:var(--g2)">1 in 3<br><span style="font-size:34px">→</span><br>start a pilot</div>
  <div style="text-align:center;width:230px"><div class="big">120</div><div class="lab">30-day pilots</div></div>
  <div style="text-align:center;font:700 16px B;color:var(--g2)">1 in 2<br><span style="font-size:34px">→</span><br>buy</div>
  <div style="text-align:center;width:230px;padding:22px 0;border-radius:26px;background:var(--dg);color:#fff"><div class="big">60</div><div class="lab" style="color:#d9f0cb">paying companies</div></div>
</div>
<div class="note" style="margin-top:50px">Starting assumptions, illustrative. We replace them with our real numbers at the end of every month and re-plan.</div>'''))

bars = ''
for i, m in enumerate(MONTHS):
    h = round(m[7] / 60 * 300)
    x = 40 + i * 185
    bars += (f'<div style="position:absolute;left:{x}px;bottom:96px;width:120px;height:{h}px;border-radius:16px 16px 6px 6px;background:{"var(--dg)" if i == 5 else "#9ccf7f"}"></div>'
             f'<div style="position:absolute;left:{x}px;bottom:{106 + h}px;width:120px;text-align:center;font:700 32px G">{m[7]}</div>'
             f'<div style="position:absolute;left:{x - 20}px;bottom:52px;width:160px;text-align:center;font:700 18px B;letter-spacing:.08em">{m[0].upper()}</div>'
             f'<div style="position:absolute;left:{x - 25}px;bottom:10px;width:170px;text-align:center;font:400 15px/1.2 G;color:var(--mu)">{m[1]}</div>')
S.append(slide(4, f'''<div class="k">Six months at a glance</div><h1>Paying companies, <span>month by month.</span></h1>
<div style="position:relative;height:470px;margin-top:10px">{bars}</div>'''))

S.append(slide(5, '''<div class="k">How we win customers</div><h1>Four ways in, <span>started one at a time.</span></h1>
<div class="tiles" style="grid-template-columns:repeat(4,1fr)">
  <div class="tile"><div class="tag">From January</div><h3>1 · Referrals</h3><p>People we know introduce business owners. Warmest leads, fastest yes. January runs mostly on this.</p></div>
  <div class="tile"><div class="tag">From January</div><h3>2 · Instagram videos</h3><p>A post every day: animated reels and short videos of me showing the real software. Instagram Lives.</p></div>
  <div class="tile"><div class="tag">From 18 January</div><h3>3 · Partners</h3><p>Digital agencies, consultants and CA firms introduce their clients. One partner can bring many customers.</p></div>
  <div class="tile"><div class="tag">From March</div><h3>4 · Meta ads</h3><p>Paid from revenue. Ad leads flow into SEEAKK automatically and get a call within 15 minutes.</p></div>
</div>
<div style="margin-top:34px;display:flex;gap:12px;align-items:center;font:700 19px B;color:var(--dg);flex-wrap:wrap">
  <span style="padding:10px 18px;border-radius:999px;background:var(--soft)">Lead</span>→<span style="padding:10px 18px;border-radius:999px;background:var(--soft)">20-minute demo</span>→<span style="padding:10px 18px;border-radius:999px;background:var(--soft)">30-day pilot</span>→<span style="padding:10px 18px;border-radius:999px;background:var(--dg);color:#fff">Paying customer</span>→<span style="padding:10px 18px;border-radius:999px;background:var(--soft)">Introductions + story</span></div>'''))

rows = ''.join(f'<tr><td style="width:90px"><b>{m[0]}</b></td><td><b>{m[1]}</b></td><td style="color:#4a5058;font-size:17px">{m[2]}</td><td class="n">{m[6]}</td><td class="n t">{m[7]}</td></tr>' for m in MONTHS)
S.append(slide(6, f'''<div class="k">The month-by-month plan</div><h1>What happens <span>each month.</span></h1>
<table class="m"><tr><th>Month</th><th>Focus</th><th>Key actions</th><th style="text-align:right">New</th><th style="text-align:right">Total</th></tr>{rows}</table>'''))

S.append(slide(7, '''<div class="k">Growing the team</div><h1>Start alone, <span>add help from revenue.</span></h1>
<div class="tiles" style="grid-template-columns:repeat(4,1fr)">
  <div class="tile" style="background:var(--soft);border-color:var(--soft)"><div class="tag" style="background:#fff">January – February</div><h3>Me</h3><p>Sales, demos and content. Animated reels and posters made with AI tools, so I only record and post.</p></div>
  <div class="tile"><div class="tag">March</div><h3>+ Part-time caller<br>+ Freelance editor</h3><p>The caller phones new leads and books demos. The editor cuts my videos.</p></div>
  <div class="tile"><div class="tag">April</div><h3>+ Sales executive</h3><p>Gives demos, so we can handle 60 to 80 demos a month.</p></div>
  <div class="tile"><div class="tag">May</div><h3>+ Onboarding and support</h3><p>Sets up new customers and keeps them happy, so they stay and refer.</p></div>
</div>
<div style="margin-top:34px;padding:22px 28px;border-radius:22px;background:var(--ink);color:#fff;font:700 24px/1.4 G">Rule: <span style="color:#9ed27e">each person joins only when revenue covers the cost.</span> The target stays at 60.</div>'''))

S.append(slide(8, '''<div class="k">January · the first 30 days</div><h1>One page a day, <span>a few clear actions.</span></h1>
<div style="display:grid;grid-template-columns:1.1fr 1fr;gap:34px;margin-top:34px">
  <div>
    <table class="m" style="margin-top:0"><tr><th>Week</th><th>Focus</th></tr>
    <tr><td><b>2–3 Jan</b></td><td>Get ready: lists, demo account, first videos</td></tr>
    <tr><td><b>4–10 Jan</b></td><td>Referral week: call all 30 referrers</td></tr>
    <tr><td><b>11–17 Jan</b></td><td>Demo week + first Instagram Live</td></tr>
    <tr><td><b>18–24 Jan</b></td><td>Pilots and partners</td></tr>
    <tr><td><b>25–31 Jan</b></td><td>First customers + month review</td></tr></table>
  </div>
  <div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">
      <div class="tile" style="text-align:center;padding:18px"><div class="big" style="font-size:52px">120</div><div class="lab">leads</div></div>
      <div class="tile" style="text-align:center;padding:18px"><div class="big" style="font-size:52px">30</div><div class="lab">demos</div></div>
      <div class="tile" style="text-align:center;padding:18px"><div class="big" style="font-size:52px">10</div><div class="lab">pilots</div></div>
      <div class="tile" style="text-align:center;padding:18px;background:var(--dg);border-color:var(--dg);color:#fff"><div class="big" style="font-size:52px">2</div><div class="lab" style="color:#d9f0cb">paying</div></div>
    </div>
    <div style="margin-top:16px;padding:16px 20px;border-radius:20px;background:var(--soft);font:400 19px/1.5 G"><b>Every working day:</b> talk to 18–20 people · 1–2 demos · 1 post · zero pending follow-ups by 6 pm.</div>
  </div>
</div>'''))

S.append(slide(9, '''<div class="k">What I need from you</div><h1>Six decisions <span>to start strong.</span></h1>
<ul class="d">
  <li data-n="1"><b>Price and pilot terms.</b> Our price per user and who qualifies for the 30-day pilot. Never posted publicly.</li>
  <li data-n="2"><b>Founding Customer offer</b> for the first 25 companies (for example, setup done for them and the founding price held for 12 months).</li>
  <li data-n="3"><b>Ads budget from March:</b> ₹15,000–20,000 to test, more only when one customer costs less than 3 months of their payments.</li>
  <li data-n="4"><b>Hiring plan:</b> approval to add a caller and an editor in March, paid from revenue.</li>
  <li data-n="5"><b>Live features:</b> which features I can show in demos today (for example the AI assistant and WhatsApp).</li>
  <li data-n="6"><b>30 minutes every Saturday</b> to review the week’s numbers together.</li>
</ul>'''))

S.append(slide(10, '''<div class="k">How we track progress</div><h1>Numbers every day, <span>review every week.</span></h1>
<div class="tiles" style="grid-template-columns:repeat(3,1fr)">
  <div class="tile"><div class="tag">Every day</div><h3>SEEAKK dashboard</h3><p>We run our own sales in SEEAKK: every lead, follow-up and lost reason. It is also our best demo.</p></div>
  <div class="tile"><div class="tag">Every Saturday</div><h3>Five numbers</h3><p>Leads · demos · pilots · paying customers · pending follow-ups. Plus one thing to change next week.</p></div>
  <div class="tile"><div class="tag">Every month end</div><h3>Re-plan</h3><p>Replace the assumptions with our real numbers and set the next month’s targets. The 60 target stays.</p></div>
</div>
<div class="note" style="margin-top:40px;font-size:16px">All numbers in this plan are planning targets, not forecasts or guarantees.</div>'''))

open('founder.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>SEEAKK sales and marketing plan 2027</title><style>{DCSS}</style></head><body>{"".join(S)}</body></html>')

# ================================================================== JANUARY DAILY PLAN (A5)
# (day of month, weekday, title, [actions], numbers, post)   numbers: talk, leads, demos, pilot (#), customer (#) or goal text
DAYS = [
 (2, 'Sat', 'Get ready to sell', [
   'Write 30 people who can refer you: friends, past clients, CAs, consultants',
   'Write 50 businesses you know with 3 or more sales staff',
   'Set up SEEAKK for your own sales (see “My SEEAKK pipeline”)',
   'Make a demo account with sample names and numbers only',
   'Practise the 20-minute demo once'], dict(goal='30 referrers + 50 businesses listed'),
  'Reel 012 “Deals stuck in a stage”, if not posted yet'),
 (3, 'Sun', 'Record your first videos', [
   'Record 3 short demo videos: L1, L2, L3 (about 1 hour)',
   'Instagram highlights: Demo · How it works · FAQ · Contact',
   'Save the messages M1–M9 as WhatsApp quick replies',
   'Agree the price, pilot terms and Founding Customer offer with the founder'], dict(goal='3 videos recorded'),
  'Story poll: “What is the No. 1 reason your leads go cold?”'),
 (4, 'Mon', 'Call referrers 1 to 10', [
   'Call 10 referrers. Ask: “Who are 3 business owners I should meet?”',
   'Send each of them M2 to forward',
   'Message 15 businesses from your list, one by one (M3)',
   'Call every new lead within 15 minutes'], dict(talk=20, leads=8, demos=0),
  'Animated reel A1 “No one owns the lead”'),
 (5, 'Tue', 'Referrers 11 to 20 + first demo', [
   'Call referrers 11 to 20',
   'Give your first 20-minute demo',
   'Message 15 more businesses from your list',
   'Confirm tomorrow’s demos (M4)'], dict(talk=20, leads=8, demos=1),
  'Demo video L1 “SEEAKK in 60 seconds”'),
 (6, 'Wed', 'Referrers 21 to 30', [
   'Call referrers 21 to 30',
   '2 demos; send the summary (M5) within 1 hour of each',
   'Message the last 20 businesses from your list'], dict(talk=20, leads=8, demos=2),
  'Poster “8 signs your leads are leaking” (make it with ChatGPT)'),
 (7, 'Thu', 'Demo day', [
   '2 demos',
   'Ask each person: “Who else should see this?”',
   'Thank every referrer who gave you names',
   'Follow up everyone who has not replied (M6)'], dict(talk=18, leads=6, demos=2),
  'Demo video L2 “A Meta lead reaches the right salesperson”'),
 (8, 'Fri', 'Start your first pilot', [
   '1 demo',
   'Start pilot #1 with a qualified team: do the setup call today',
   'Follow up every demo you gave this week'], dict(talk=18, leads=6, demos=1, pilot=1),
  'Demo video L3 “Why SEEAKK asks for the next follow-up date”'),
 (9, 'Sat', 'Review your week', [
   '1 demo',
   'Clear every pending follow-up in SEEAKK',
   'Pilot #1: check that everyone has logged in',
   'Fill the weekly review page (10 minutes)'], dict(talk=12, leads=4, demos=1),
  'Story: behind the scenes of week 1'),
 (10, 'Sun', 'Record and rest', [
   'Record 3 demo videos: L4, L5, L6 (about 1 hour)',
   'Plan next week’s posts',
   'Rest'], dict(goal='3 videos recorded'), 'Stories only'),
 (11, 'Mon', 'Second round of names', [
   '2 demos',
   'Start pilot #2',
   'Ask referrers who helped for 2 more names',
   'Pilot #1: day-3 check-in call'], dict(talk=20, leads=6, demos=2, pilot=2),
  'Animated reel A2 “‘I’ll call next week’”'),
 (12, 'Tue', 'Call new businesses', [
   '2 demos',
   'List 30 new businesses in your 2 best industries',
   'Call 10 of them (M3)',
   'Announce Thursday’s Instagram Live in your story'], dict(talk=20, leads=6, demos=2),
  'Demo video L4 “Pending follow-ups come first”'),
 (13, 'Wed', 'Keep calling', [
   '1 demo',
   'Start pilot #3',
   'Call 10 more new businesses',
   'Write down the 3 questions people ask you most'], dict(talk=20, leads=5, demos=1, pilot=3),
  'Poster “SEEAKK vs a traditional CRM”'),
 (14, 'Thu', 'Your first Instagram Live', [
   '1 demo',
   '7:30 pm: Instagram Live for 20 minutes. Show SEEAKK with sample data, end with “DM DEMO”',
   'Put the Live on your WhatsApp status',
   'Reply to every DM after the Live (M9)'], dict(talk=18, leads=6, demos=1),
  'Demo video L5 “Turn a monthly target into daily work”'),
 (15, 'Fri', 'First pilot review', [
   '2 demos',
   'Start pilot #4',
   'Pilot #1: 7-day review with the owner, on their dashboard',
   'Call the last 10 new businesses'], dict(talk=18, leads=5, demos=2, pilot=4),
  'Animated reel A3 “Targets remembered only at month end”'),
 (16, 'Sat', 'Review your week', [
   'Clear every pending follow-up',
   'Give every lost lead a reason in SEEAKK',
   'Weekly review: which source gave the most demos?'], dict(talk=10, leads=2, demos=0),
  'Demo video L6 “Days in stage: where deals get stuck”'),
 (17, 'Sun', 'Record and rest', [
   'Record 3 demo videos: L7, L8, L9',
   'Plan next week’s posts',
   'Rest'], dict(goal='3 videos recorded'), 'Stories only'),
 (18, 'Mon', 'Find partners', [
   '2 demos',
   'Start pilot #5',
   'List 10 partners: digital agencies, consultants, CA firms',
   'Pilot #2: 7-day review'], dict(talk=18, leads=5, demos=2, pilot=5),
  'Animated reel A4 “The manager who chases updates all day”'),
 (19, 'Tue', 'Call partners', [
   '2 demos',
   'Call 5 partners (M7)',
   'Call 10 new businesses'], dict(talk=20, leads=6, demos=2),
  'Demo video L7 “Loss of Business: every lost lead, with a reason”'),
 (20, 'Wed', 'Meet partners', [
   '1 demo',
   'Start pilot #6',
   'Meet 2 partners and show them the demo',
   'Call the other 5 partners'], dict(talk=18, leads=5, demos=1, pilot=6),
  'Poster “From monthly target to daily plan (illustrative)”'),
 (21, 'Thu', 'Demo day', [
   '2 demos',
   'Call 10 new businesses',
   'Ask last week’s demos for a decision',
   'Pilot #3: 7-day review'], dict(talk=20, leads=6, demos=2),
  'Demo video L8 “Supervisor approvals”'),
 (22, 'Fri', 'Founding Customer offer', [
   '1 demo',
   'Start pilot #7',
   'Pilot #1: 14-day review. Offer the Founding Customer deal',
   'Pilot #4: 7-day review'], dict(talk=18, leads=5, demos=1, pilot=7),
  'Animated reel A5 “When staff leave, the chats stay”'),
 (23, 'Sat', 'Review your week', [
   'Clear every pending follow-up',
   'Send the partner kit to partners who said yes: profile PDF, 3 videos, M2',
   'Fill the weekly review page'], dict(talk=10, leads=3, demos=0),
  'Demo video L9 “Ask the AI assistant for today’s report” (only if live)'),
 (24, 'Sun', 'Record and rest', [
   'Record 3 demo videos: L10, L11, L12',
   'Plan next week’s posts',
   'Rest'], dict(goal='3 videos recorded'), 'Stories only'),
 (25, 'Mon', 'Your first customer', [
   '2 demos',
   'Start pilot #8',
   'Close Founding Customer #1 (pilot #1): payment, then a welcome call',
   'Pilot #2: 14-day review + Founding Customer offer'], dict(talk=18, leads=5, demos=2, pilot=8, customer=1),
  'Animated reel A6 “Revenue you can trust”'),
 (26, 'Tue', 'Republic Day: a light day', [
   'No demos today',
   'Send polite follow-ups on WhatsApp',
   'Write down what customer #1 said (share only with their permission)'], dict(talk=8, leads=2, demos=0),
  'Demo video L10 “Stage rules: key details before a lead moves”'),
 (27, 'Wed', 'Pilot reviews', [
   '2 demos',
   'Start pilot #9',
   'Pilot #3: 14-day review + Founding Customer offer',
   'Pilots #5 and #6: 7-day check-ins'], dict(talk=18, leads=5, demos=2, pilot=9),
  'Poster “What happens in a 30-day pilot”'),
 (28, 'Thu', 'Customer #2 + Instagram Live', [
   '2 demos',
   'Close Founding Customer #2',
   '7:30 pm: Instagram Live #2, “Set up your sales pipeline” (Q&amp;A)'], dict(talk=18, leads=5, demos=2, customer=2),
  'Demo video L11 “Customer chats on the lead page” (only if live)'),
 (29, 'Fri', 'Ask for names', [
   '1 demo',
   'Start pilot #10',
   'Ask every pilot and customer for 2 names (M8)',
   'Update every lead’s stage in SEEAKK'], dict(talk=18, leads=3, demos=1, pilot=10),
  'Animated reel A7 “Every action on record”'),
 (30, 'Sat', 'Month review', [
   'Fill the January scoreboard: target vs actual',
   'Find your best lead source and the 3 most common objections',
   'Set February targets with your real numbers',
   'Send the month report to the founder'], dict(goal='Review done · February targets set'),
  'Demo video L12 “The manager’s 5-minute morning review”'),
 (31, 'Sun', 'Plan February and rest', [
   'Record 3 videos for February week 1',
   'Plan February week 1 posts',
   'Rest'], dict(goal='February week 1 ready'), 'Stories only'),
]
TOT = dict(leads=0, demos=0, pilots=0, customers=0, talk=0)
for d in DAYS:
    n = d[4]
    TOT['leads'] += n.get('leads', 0); TOT['demos'] += n.get('demos', 0); TOT['talk'] += n.get('talk', 0)
    TOT['pilots'] += 1 if 'pilot' in n else 0; TOT['customers'] += 1 if 'customer' in n else 0
assert (TOT['leads'], TOT['demos'], TOT['pilots'], TOT['customers']) == (120, 30, 10, 2), TOT
assert [d[0] for d in DAYS] == list(range(2, 32))

WEEKS = {  # shown before these days
 4: ('Week 1', '4–10 January', 'Referral week', 'Call all 30 referrers and message your 50 businesses. Turn every name into a booked demo.', '40 leads · 7 demos · 1 pilot'),
 11: ('Week 2', '11–17 January', 'Demo week', 'Second round of names, calls to new businesses, the first pilots and your first Instagram Live.', '30 leads · 8 demos · 3 pilots'),
 18: ('Week 3', '18–24 January', 'Pilots and partners', 'Keep every pilot active and find partners who can introduce many customers.', '30 leads · 8 demos · 3 pilots'),
 25: ('Week 4', '25–31 January', 'First customers', 'Close your first 2 Founding Customers, ask for names, and review the month.', '20 leads · 7 demos · 3 pilots · 2 paying'),
}
WDN = {'Mon': 'Monday', 'Tue': 'Tuesday', 'Wed': 'Wednesday', 'Thu': 'Thursday', 'Fri': 'Friday', 'Sat': 'Saturday', 'Sun': 'Sunday'}

PCSS = FONTS + r"""
@page{size:148mm 210mm;margin:0}
.p{position:relative;width:148mm;height:210mm;overflow:hidden;background:#fff;page-break-after:always;padding:34px 34px 30px}
.top{display:flex;justify-content:space-between;align-items:center;font:700 10.5px B;letter-spacing:.18em;color:#a3a9ae;text-transform:uppercase}
.top img{width:84px}
.k{font:700 11px B;letter-spacing:.2em;color:var(--g2);text-transform:uppercase}
h1{font:700 27px/1.15 G;letter-spacing:-.01em}
h1 span{color:var(--g2)}
h2{font:700 17px/1.2 G;margin:18px 0 8px}
p{font:400 14px/1.5 G;color:#2b3036}
.date{display:flex;align-items:flex-end;gap:12px;margin-top:22px}
.date b{font:700 64px/.9 G}
.date div{padding-bottom:5px}
.date .dw{font:700 15px B;letter-spacing:.16em;color:var(--g2);text-transform:uppercase}
.date .dn{font:600 12px B;letter-spacing:.08em;color:#a3a9ae;text-transform:uppercase;margin-top:2px}
.ttl{font:700 24px/1.2 G;margin-top:14px}
.lbl{font:700 10.5px B;letter-spacing:.18em;color:#a3a9ae;text-transform:uppercase;margin:20px 0 8px}
.ck{list-style:none}
.ck li{display:flex;gap:12px;align-items:flex-start;font:400 15.5px/1.4 G;color:#1e2227;padding:9px 0;border-bottom:1.5px solid #EEF0EA}
.ck a{color:var(--dg);font-weight:700;text-decoration:none;border-bottom:1.5px solid #bfe0aa}
.ck li::before{content:'';flex-shrink:0;width:20px;height:20px;border:2px solid #9aa0a6;border-radius:6px;margin-top:1px}
.nums{display:flex;gap:8px}
.nm{flex:1;border-radius:14px;background:#F5F6F2;padding:9px 6px;text-align:center}
.nm b{display:block;font:700 26px/1 G}
.nm span{display:block;font:700 9.5px B;letter-spacing:.12em;color:#8f959b;text-transform:uppercase;margin-top:4px}
.nm.z b{color:#c3c7c0}
.nm.hi{background:var(--dg)}.nm.hi b,.nm.hi span{color:#fff}
.goal{border-radius:14px;background:var(--soft);padding:13px 15px;font:700 16px/1.35 G;color:var(--dg)}
.post{display:flex;gap:11px;align-items:center;border-radius:14px;border:1.5px solid var(--ln);padding:11px 13px;font:400 14px/1.4 G}
.post svg{flex-shrink:0}
.foot{position:absolute;left:34px;right:34px;bottom:24px;display:flex;justify-content:space-between;font:600 10.5px B;letter-spacing:.1em;color:#a3a9ae;text-transform:uppercase}
.foot a{color:var(--g2);text-decoration:none}
.wk{background:var(--ink);color:#fff}
.wk .top{color:#7d838a}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;margin-top:12px}
.cal .h{font:700 10px B;letter-spacing:.12em;color:#a3a9ae;text-align:center;text-transform:uppercase}
.cal a,.cal i{display:block;height:46px;border-radius:12px;text-decoration:none;text-align:center;font:700 17px/46px G}
.cal a{background:var(--soft);color:var(--dg)}
.cal a.sun{background:#F5F6F2;color:#8f959b}
.cal a.w{background:var(--dg);color:#fff}
.cal i{font-style:normal;color:#d0d3cd}
.lk{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}
.lk a{display:block;padding:11px 13px;border-radius:12px;border:1.5px solid var(--ln);font:700 13.5px G;color:var(--ink);text-decoration:none}
.lk a span{display:block;font:600 10px B;letter-spacing:.1em;color:#a3a9ae;text-transform:uppercase}
.row{display:flex;gap:12px;align-items:flex-start;padding:10px 0;border-bottom:1.5px solid #EEF0EA}
.row .tm{width:92px;flex-shrink:0;font:700 14px B;color:var(--dg)}
.row p{font-size:14.5px}
.st{display:flex;gap:12px;align-items:flex-start;padding:10px 0}
.st .n{flex-shrink:0;width:28px;height:28px;border-radius:50%;background:var(--g);color:#fff;font:700 14px/28px G;text-align:center}
.msg{border:1.5px solid var(--ln);border-radius:16px;padding:12px 14px;margin-top:10px}
.msg h3{font:700 14.5px G}
.msg .en{font:400 12.6px/1.45 G;color:#2b3036;margin-top:5px}
.msg .ml{font:600 12.8px/1.6 A,AL,G;color:#1f3b12;margin-top:7px;padding:8px 10px;border-radius:10px;background:var(--soft)}
table.f{width:100%;border-collapse:collapse;margin-top:6px;font:400 13.5px G}
table.f th{font:700 10px B;letter-spacing:.12em;text-transform:uppercase;color:#8f959b;text-align:left;padding:6px 4px;border-bottom:2px solid var(--ln)}
table.f td{padding:9px 4px;border-bottom:1.5px solid #EEF0EA}
table.f td.n{text-align:center;color:#8f959b}
.sm{font:600 11px/1.4 B;color:#8f959b;letter-spacing:.04em}
"""

LOGO = '<img src="logo.png">'
PLAY = '<svg width="30" height="30" viewBox="0 0 30 30"><circle cx="15" cy="15" r="15" fill="#F2F7EE"/><path d="M12 9.5 L21 15 L12 20.5 Z" fill="#007232"/></svg>'


def pg(body, top_left='January daily plan', anchor='', foot=True):
    a = f' id="{anchor}"' if anchor else ''
    f = '<div class="foot"><span>SEEAKK · January plan</span><a href="#cal">← Calendar</a></div>' if foot else ''
    return f'<div class="p"{a}><div class="top"><span>{top_left}</span>{LOGO}</div>{body}{f}</div>'


def nums(n):
    if 'goal' in n:
        return f'<div class="goal">{n["goal"]}</div>'
    h = ''.join(f'<div class="nm{" z" if n.get(k, 0) == 0 else ""}"><b>{n.get(k, 0) or "–"}</b><span>{lab}</span></div>'
                for k, lab in [('talk', 'Talk to'), ('leads', 'New leads'), ('demos', 'Demos')])
    if 'pilot' in n:
        h += f'<div class="nm hi"><b>#{n["pilot"]}</b><span>Pilot</span></div>'
    if 'customer' in n:
        h += f'<div class="nm hi"><b>#{n["customer"]}</b><span>Customer</span></div>'
    return f'<div class="nums">{h}</div>'


LINKS = [('weekly review page', 'review'), ('January scoreboard', 'score'), ('My SEEAKK pipeline', 'seeakk'), ('20-minute demo', 'demo')]


def linkify(text):
    text = re.sub(r'\bM([1-9])\b', lambda m: f'<a href="#m{m.group(1)}">M{m.group(1)}</a>', text)
    for phrase, anchor in LINKS:
        text = text.replace(phrase, f'<a href="#{anchor}">{phrase}</a>')
    return text


PAGES = []
TOC = []  # (level, title, page index) bookmarks for the daily plan
PAGES.append('''<div class="p" style="padding:0">
  <svg style="position:absolute;left:0;top:0" width="559" height="794" viewBox="0 0 559 794">
    <defs><linearGradient id="a1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C9E6B6"/><stop offset="1" stop-color="#79B657"/></linearGradient>
    <linearGradient id="a2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#79B657"/><stop offset="1" stop-color="#2f7d1f"/></linearGradient></defs>
    <path d="M559 470 C 480 510 450 580 390 620 C 330 660 270 670 220 710 C 195 730 185 760 180 794 H559 Z" fill="url(#a1)" opacity=".6"/>
    <path d="M559 560 C 505 585 480 630 430 660 C 380 690 340 700 305 735 C 290 750 284 770 281 794 H559 Z" fill="url(#a2)"/>
  </svg>
  <img src="logo.png" style="position:absolute;left:38px;top:60px;width:190px">
  <div style="position:absolute;left:38px;top:170px;right:38px">
    <div class="k">Sales and content · 2 to 31 January 2027</div>
    <div style="font:700 40px/1.08 G;margin-top:12px;letter-spacing:-.01em">My January<br><span style="color:var(--g2)">daily plan.</span></div>
    <p style="font-size:16px;margin-top:14px;max-width:420px">One page a day. Do the boxes, hit the numbers, tick them at 6 pm.</p>
    <div class="nums" style="margin-top:22px;max-width:420px">
      <div class="nm"><b>120</b><span>Leads</span></div><div class="nm"><b>30</b><span>Demos</span></div><div class="nm"><b>10</b><span>Pilots</span></div><div class="nm hi"><b>2</b><span>Paying</span></div>
    </div>
    <p class="sm" style="margin-top:10px;max-width:420px">Month 1 of the plan to reach 60 paying companies by 30 June 2027. Planning targets, not forecasts.</p>
    <a href="#cal" style="display:inline-block;margin-top:26px;padding:12px 20px;border-radius:999px;background:var(--ink);color:#fff;font:700 15px G;text-decoration:none">Open the calendar →</a>
  </div>
</div>''')

PAGES.append(pg('''<div class="k" style="margin-top:22px">Start here</div><h1 style="margin-top:6px">How to use <span>this plan.</span></h1>
<div style="margin-top:14px">
 <div class="st"><div class="n">1</div><p><b>9:30 am:</b> open the calendar and tap today’s date.</p></div>
 <div class="st"><div class="n">2</div><p><b>Do the boxes</b> in order. Most days have 3 or 4.</p></div>
 <div class="st"><div class="n">3</div><p><b>Hit today’s numbers:</b> people to talk to, new leads, demos.</p></div>
 <div class="st"><div class="n">4</div><p><b>Post today’s content</b> at lunchtime.</p></div>
 <div class="st"><div class="n">5</div><p><b>6 pm:</b> tick the boxes, update SEEAKK, zero pending follow-ups.</p></div>
</div>
<h2>Every week</h2>
<div class="st"><div class="n" style="background:var(--ink)">S</div><p><b>Saturday:</b> fill the weekly review page (10 minutes) and send the numbers to the founder.</p></div>
<div class="st"><div class="n" style="background:var(--ink)">S</div><p><b>Sunday:</b> record 3 short demo videos (about 1 hour), then rest.</p></div>
<h2>Words used in this plan</h2>
<p><b>Talk to:</b> a real conversation, on a call or a WhatsApp chat with replies. <b>Lead:</b> a business owner or manager who was introduced or asked about SEEAKK. <b>Pilot:</b> a guided 30-day trial for a qualified team (terms apply). <b>M1–M9:</b> ready messages at the back.</p>''', anchor='start'))

PAGES.append(pg('''<div class="k" style="margin-top:22px">My day</div><h1 style="margin-top:6px">One person, <span>one simple routine.</span></h1>
<div style="margin-top:14px">
 <div class="row"><div class="tm">9:30</div><p><b>Plan (15 min).</b> Today’s page, the SEEAKK dashboard, pending follow-ups.</p></div>
 <div class="row"><div class="tm">10:00–12:30</div><p><b>Calls and WhatsApp.</b> New leads first, then follow-ups, then new people.</p></div>
 <div class="row"><div class="tm">12:30</div><p><b>Post today’s content.</b> Reply to comments and DMs.</p></div>
 <div class="row"><div class="tm">2:00–5:00</div><p><b>Demos and pilot calls.</b> Slots at 2:30, 3:30 and 4:30.</p></div>
 <div class="row"><div class="tm">5:00–6:00</div><p><b>Follow-ups.</b> Update every lead in SEEAKK. Tick today’s page.</p></div>
 <div class="row" style="border:0"><div class="tm">Evening</div><p><b>15 minutes:</b> stories and DMs.</p></div>
</div>
<h2>My numbers, every working day</h2>
<div class="nums"><div class="nm"><b>18–20</b><span>Talk to</span></div><div class="nm"><b>1–2</b><span>Demos</span></div><div class="nm"><b>1</b><span>Post</span></div><div class="nm hi"><b>0</b><span>Pending</span></div></div>
<h2>Three rules</h2>
<div class="st" style="padding:5px 0"><div class="n">1</div><p>Call every new lead <b>within 15 minutes.</b></p></div>
<div class="st" style="padding:5px 0"><div class="n">2</div><p>Every conversation ends with <b>a next step and a date.</b></p></div>
<div class="st" style="padding:5px 0"><div class="n">3</div><p>Run your own sales <b>in SEEAKK.</b> It is also your best demo.</p></div>''', anchor='myday'))

cal = ''.join(f'<div class="h">{d}</div>' for d in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
cal += '<i>28</i><i>29</i><i>30</i><i>31</i><i>1</i>'
for n in range(2, 32):
    wd = (n + 3) % 7  # Monday = 0 (1 January 2027 is a Friday)
    c = 'sun' if wd == 6 else ('w' if n in (25, 28) else '')
    cal += f'<a class="{c}" href="#d{n}">{n}</a>'
PAGES.append(pg(f'''<div class="k" style="margin-top:22px">January 2027</div><h1 style="margin-top:6px">Tap a date <span>to open its page.</span></h1>
<div class="cal">{cal}</div>
<p class="sm" style="margin-top:8px">Dark green: the days you close your first 2 customers (25 and 28 January). Grey: Sundays, record and rest.</p>
<h2>Toolkit</h2>
<div class="lk">
 <a href="#myday"><span>Every day</span>My day and my numbers</a>
 <a href="#demo"><span>How to</span>Give a 20-minute demo</a>
 <a href="#pilot"><span>How to</span>Run a 30-day pilot</a>
 <a href="#answers"><span>When they ask</span>Answers to questions</a>
 <a href="#videos"><span>Content</span>Videos and posting</a>
 <a href="#seeakk"><span>Set up</span>My SEEAKK pipeline</a>
 <a href="#msgs"><span>Copy and send</span>Messages M1–M9</a>
 <a href="#review"><span>Every Saturday</span>Weekly review</a>
</div>''', anchor='cal', foot=False))

for n, wd, title, acts, nm, post in DAYS:
    if n in WEEKS:
        w = WEEKS[n]
        PAGES.append(f'''<div class="p wk" id="w{n}"><div class="top"><span>{w[1]}</span><img src="logo.png" style="filter:brightness(0) invert(1);opacity:.85"></div>
<div style="margin-top:150px"><div class="k" style="color:#9ed27e">{w[0]} · {w[1]}</div>
<div style="font:700 44px/1.08 G;margin-top:10px">{w[2]}</div>
<p style="color:#d6dad3;font-size:17px;margin-top:14px">{w[3]}</p>
<div style="margin-top:26px;display:inline-block;padding:10px 18px;border-radius:999px;background:#25292f;font:700 14px B;letter-spacing:.04em;color:#9ed27e">This week: {w[4]}</div></div>
<div class="foot" style="color:#7d838a"><span>SEEAKK · January plan</span><a href="#cal" style="color:#9ed27e">← Calendar</a></div></div>''')
    lis = ''.join(f'<li><span>{linkify(a)}</span></li>' for a in acts)
    PAGES.append(pg(f'''<div class="date"><b>{n}</b><div><div class="dw">{WDN[wd]} · January</div><div class="dn">Day {n - 1} of 30</div></div></div>
<div class="ttl">{title}</div>
<div class="lbl">Do today</div><ul class="ck">{lis}</ul>
<div class="lbl">Today’s numbers</div>{nums(nm)}
<div class="lbl">Post today</div><div class="post">{PLAY}<span>{post}</span></div>''', top_left=f'{wd} {n} January', anchor=f'd{n}'))

PAGES.append(pg('''<div class="k" style="margin-top:22px">Toolkit</div><h1 style="margin-top:6px">The 20-minute <span>demo.</span></h1>
<div style="margin-top:12px">
 <div class="row"><div class="tm">0–3 min</div><p><b>Ask.</b> How many people handle enquiries? Where do leads come from? How are follow-ups tracked today? What hurts most?</p></div>
 <div class="row"><div class="tm">3–13 min</div><p><b>Show only 3 features</b> that fix their pain. Ad leads go cold → Meta import and auto-assign. Forgotten follow-ups → mandatory follow-up. No visibility → dashboard.</p></div>
 <div class="row"><div class="tm">13–16 min</div><p><b>The manager’s view:</b> who is on track, who is falling behind, which leads need attention.</p></div>
 <div class="row" style="border:0"><div class="tm">16–20 min</div><p><b>If they qualify,</b> offer the guided 30-day pilot and book the setup date. Send M5 within 1 hour.</p></div>
</div>
<h2>Before every demo</h2>
<p>Use the demo account with sample data only. Show only features that are live for customers today. Share the price at the end of the demo, never in posts.</p>''', top_left='Toolkit', anchor='demo'))

PAGES.append(pg('''<div class="k" style="margin-top:22px">Toolkit</div><h1 style="margin-top:6px">The guided <span>30-day pilot.</span></h1>
<h2>Who qualifies (agree the terms with the founder)</h2>
<ul class="ck"><li>3 or more people handle enquiries</li><li>New enquiries every week</li><li>The owner or sales head joins the setup and the reviews</li><li>One person on their team answers your check-ins</li></ul>
<h2>The 30 days</h2>
 <div class="row"><div class="tm">Day 0</div><p><b>Setup call:</b> users, stages, lead sources, targets. Bring in their current leads.</p></div>
 <div class="row"><div class="tm">Day 1–3</div><p><b>Daily check.</b> Fix problems the same day.</p></div>
 <div class="row"><div class="tm">Day 7</div><p><b>Review with the owner</b> on their dashboard.</p></div>
 <div class="row"><div class="tm">Day 14</div><p><b>Results so far</b> + the Founding Customer offer.</p></div>
 <div class="row" style="border:0"><div class="tm">Day 21–30</div><p><b>Decision:</b> they start paying, or you record the reason in SEEAKK.</p></div>''', top_left='Toolkit', anchor='pilot'))

PAGES.append(pg('''<div class="k" style="margin-top:22px">Toolkit</div><h1 style="margin-top:6px">When they ask, <span>you answer.</span></h1>
<div style="margin-top:10px">
 <div class="row"><div class="tm" style="width:130px">“We use Excel or a CRM.”</div><p>Keep what works. SEEAKK makes follow-ups happen, not only records them. We can bring your leads in during the pilot.</p></div>
 <div class="row"><div class="tm" style="width:130px">“My staff won’t use it.”</div><p>That is what it is built for: the next follow-up needs a date, pending follow-ups come first, and you see who is on track.</p></div>
 <div class="row"><div class="tm" style="width:130px">“What’s the price?”</div><p>It depends on your team size. Let me first show you if it fits; I’ll share pricing at the end.</p></div>
 <div class="row"><div class="tm" style="width:130px">“We’re too small.”</div><p>SEEAKK is built for teams of 3 to 30 people. Small teams feel every lost lead.</p></div>
 <div class="row"><div class="tm" style="width:130px">“Not now, we’re busy.”</div><p>Busy weeks are when leads slip most. Setup is one call, and I do it with you.</p></div>
 <div class="row" style="border:0"><div class="tm" style="width:130px">“Is there an app?”</div><p>You can use it in any browser at seeakk.com, on a phone too. A mobile app is in development.</p></div>
</div>''', top_left='Toolkit', anchor='answers'))

PAGES.append(pg('''<div class="k" style="margin-top:22px">Toolkit</div><h1 style="margin-top:6px">Videos and <span>posting.</span></h1>
<h2>Your week of posts</h2>
<table class="f"><tr><th>Day</th><th>Post</th><th>Who makes it</th></tr>
<tr><td><b>Mon</b></td><td>Animated reel</td><td>Made for you (ask Claude)</td></tr>
<tr><td><b>Tue</b></td><td>Demo video</td><td>You, recorded on Sunday</td></tr>
<tr><td><b>Wed</b></td><td>Poster</td><td>ChatGPT + knowledge file</td></tr>
<tr><td><b>Thu</b></td><td>Demo video</td><td>You, recorded on Sunday</td></tr>
<tr><td><b>Fri</b></td><td>Animated reel</td><td>Made for you (ask Claude)</td></tr>
<tr><td><b>Sat</b></td><td>Demo video or story</td><td>You</td></tr></table>
<h2>Record a demo video in 4 parts (60 seconds)</h2>
 <div class="row"><div class="tm">0–3 s</div><p><b>Hook:</b> the problem in one line, looking at the camera.</p></div>
 <div class="row"><div class="tm">3–40 s</div><p><b>Show</b> one feature on the real SEEAKK screen.</p></div>
 <div class="row"><div class="tm">40–55 s</div><p><b>Result:</b> what the manager or salesperson gets.</p></div>
 <div class="row" style="border:0"><div class="tm">55–60 s</div><p><b>Ask:</b> “DM DEMO”.</p></div>
<p style="margin-top:6px;font-size:13px">Sample data only. No price. Say WhatsApp in words, never show its logo. Put every video on your WhatsApp status too.</p>''', top_left='Toolkit', anchor='videos'))

PAGES.append(pg('''<div class="k" style="margin-top:22px">Toolkit</div><h1 style="margin-top:6px">My SEEAKK <span>pipeline.</span></h1>
<p style="margin-top:10px">Run SEEAKK’s own sales inside SEEAKK. Every lead, follow-up and lost reason goes in.</p>
<h2>Stages</h2>
<div class="st"><div class="n">1</div><p><b>New</b> → <b>Contacted</b> → <b>Demo booked</b> → <b>Demo done</b> → <b>Pilot</b> → <b>Won</b></p></div>
<div class="st"><div class="n">2</div><p>Or <b>Loss of Business</b>, always with a reason.</p></div>
<h2>Lead sources</h2>
<p>Referral · My list · New business · Instagram · Partner · Ads · Website</p>
<h2>Targets in SEEAKK</h2>
<p>Set your own daily leads and calls targets. Check them at 9:30 every morning.</p>''', top_left='Toolkit', anchor='seeakk'))

MSGS = [
 ('M1', 'Ask a referrer (on a call)',
  'Hi &lt;name&gt;, happy new year! I’ve launched SEEAKK, sales software that gives every lead an owner and a planned follow-up. I’m looking for business owners with 3 or more people handling enquiries. Who are 3 people you know who should see this?',
  'Hi &lt;name&gt;, Happy New Year! ഞാൻ SEEAKK launch ചെയ്തു. ഓരോ lead-നും ഒരു owner-ഉം, ഓരോ follow-up-നും കൃത്യമായ date-ഉം time-ഉം ഉറപ്പാക്കുന്ന sales software ആണ്. 3-ഓ അതിൽ കൂടുതലോ staff enquiries handle ചെയ്യുന്ന business owners-നെയാണ് ഞാൻ നോക്കുന്നത്. ഇത് കാണേണ്ട 3 പേരെ പറഞ്ഞു തരാമോ?'),
 ('M2', 'A message the referrer forwards',
  'Introducing &lt;your name&gt; from SEEAKK, a sales execution platform with CRM built in: every lead gets an owner, every follow-up is planned, and you see your team’s performance at a glance. Worth a 20-minute demo. WhatsApp: +91 62381 01415',
  'SEEAKK-ലെ &lt;your name&gt;-നെ പരിചയപ്പെടുത്തുന്നു. CRM ഉൾപ്പെടെയുള്ള sales execution platform ആണ് SEEAKK. ഓരോ lead-നും owner, ഓരോ follow-up-ഉം plan ചെയ്തത്, team-ന്റെ performance ഒറ്റ നോട്ടത്തിൽ. 20 മിനിറ്റ് demo കാണാൻ WhatsApp ചെയ്യൂ: +91 62381 01415'),
 ('M3', 'First message or call to a business',
  'Hi &lt;name&gt;, this is &lt;you&gt; from SEEAKK. How many people handle your enquiries, and how do you track their follow-ups today? SEEAKK is built for exactly that. Can I show you in 20 minutes: today at 4 pm or tomorrow at 11 am?',
  'Hi &lt;name&gt;, SEEAKK-ൽ നിന്ന് &lt;you&gt; ആണ്. നിങ്ങളുടെ business-ൽ എത്ര പേരാണ് enquiries handle ചെയ്യുന്നത്? അവരുടെ follow-ups ഇപ്പോൾ എങ്ങനെയാണ് track ചെയ്യുന്നത്? ഇതിനു വേണ്ടി ഉണ്ടാക്കിയതാണ് SEEAKK. 20 മിനിറ്റിൽ കാണിച്ചു തരാം: ഇന്ന് 4 മണിക്കോ നാളെ 11 മണിക്കോ?'),
 ('M4', 'Demo confirmation (send again 1 hour before)',
  'Confirmed: SEEAKK demo on &lt;day&gt; at &lt;time&gt;, 20 minutes, Google Meet: &lt;link&gt;. Please bring your sales head if you can.',
  'Confirm ചെയ്തു: SEEAKK demo, &lt;day&gt; &lt;time&gt;, 20 മിനിറ്റ്, Google Meet: &lt;link&gt;. പറ്റുമെങ്കിൽ sales head-നെയും കൂട്ടണേ.'),
 ('M5', 'After the demo (within 1 hour)',
  'Thanks for your time today, &lt;name&gt;. What we saw: &lt;their problem&gt; → &lt;SEEAKK feature&gt;. Next step: a guided 30-day pilot for your team (for qualified teams, terms apply). We set it up together in one call. Shall I block &lt;day, time&gt;?',
  'ഇന്നത്തെ സമയത്തിന് നന്ദി, &lt;name&gt;. നമ്മൾ കണ്ടത്: &lt;their problem&gt; → &lt;SEEAKK feature&gt;. അടുത്ത step: നിങ്ങളുടെ team-ന് ഒരു guided 30-day pilot (qualified teams-ന്, terms apply). Setup ഒറ്റ call-ൽ നമ്മൾ ഒരുമിച്ച് ചെയ്യും. &lt;day, time&gt; block ചെയ്യട്ടെ?'),
 ('M6', 'No reply (2 days later, at most twice)',
  'Hi &lt;name&gt;, just checking in. Shall we keep 20 minutes for the SEEAKK demo this week? Reply 1 for Thursday or 2 for Friday.',
  'Hi &lt;name&gt;, ഒന്ന് ഓർമ്മിപ്പിക്കാൻ. ഈ ആഴ്ച SEEAKK demo-ക്ക് 20 മിനിറ്റ് മാറ്റി വെക്കട്ടെ? വ്യാഴാഴ്ചക്ക് 1, വെള്ളിയാഴ്ചക്ക് 2 എന്ന് reply ചെയ്താൽ മതി.'),
 ('M7', 'Partner pitch (agencies, consultants)',
  'Your clients pay for leads, and many go cold because nobody follows up in time. SEEAKK gives every lead an owner and a planned follow-up, and Meta leads come in automatically. Let’s partner: you introduce clients, we set them up, and you earn &lt;partner reward&gt; for every paying customer.',
  'നിങ്ങളുടെ clients leads-ന് പണം മുടക്കുന്നുണ്ട്, പക്ഷേ സമയത്ത് follow-up ഇല്ലാതെ പല leads-ഉം cold ആകും. SEEAKK ഓരോ lead-നും owner-ഉം planned follow-up-ഉം നൽകുന്നു; Meta leads automatic ആയി വരും. നമുക്ക് partner ആകാം: നിങ്ങൾ clients-നെ introduce ചെയ്യൂ, setup ഞങ്ങൾ ചെയ്യാം, ഓരോ paying customer-നും &lt;partner reward&gt;.'),
 ('M8', 'Ask a happy customer for names',
  'Glad SEEAKK is helping your team, &lt;name&gt;. Who are 2 business owners you know whose teams handle a lot of enquiries? I’ll take good care of them.',
  'SEEAKK നിങ്ങളുടെ team-ന് ഉപകാരപ്പെടുന്നതിൽ സന്തോഷം, &lt;name&gt;. ഒരുപാട് enquiries handle ചെയ്യുന്ന team ഉള്ള 2 business owners-നെ പറഞ്ഞു തരാമോ? ഞാൻ നന്നായി നോക്കിക്കോളാം.'),
 ('M9', 'Reply to “DEMO” on Instagram (within 1 hour)',
  'Thanks for your message! Two quick questions: 1) What is your business? 2) How many people handle your enquiries? Then pick a time: today at 4 pm or tomorrow at 11 am?',
  'Message-ന് നന്ദി! രണ്ട് ചോദ്യം: 1) നിങ്ങളുടെ business എന്താണ്? 2) എത്ര പേരാണ് enquiries handle ചെയ്യുന്നത്? എന്നിട്ട് ഒരു സമയം പറയൂ: ഇന്ന് 4 മണിക്കോ നാളെ 11 മണിക്കോ?'),
]
for gi, g in enumerate([MSGS[0:2], MSGS[2:4], MSGS[4:6], MSGS[6:8], MSGS[8:9]]):
    head = ('<div class="k" style="margin-top:22px">Copy and send</div><h1 style="margin-top:6px">Messages, <span>English and Malayalam.</span></h1>'
            if gi == 0 else '<div style="height:14px"></div>')
    body = ''.join(f'<div class="msg" id="m{k[1]}"><h3><span class="gr">{k}</span> · {t}</h3><div class="en">{en}</div><div class="ml">{ml}</div></div>' for k, t, en, ml in g)
    PAGES.append(pg(head + body, top_left='Messages', anchor='msgs' if gi == 0 else ''))

PAGES.append(pg('''<div class="k" style="margin-top:22px">Every Saturday · 10 minutes</div><h1 style="margin-top:6px">Weekly <span>review.</span></h1>
<table class="f" style="margin-top:12px"><tr><th>Number</th><th style="text-align:center">Target</th><th style="text-align:center">Actual</th></tr>
<tr><td>New leads</td><td class="n"></td><td class="n"></td></tr><tr><td>People talked to</td><td class="n"></td><td class="n"></td></tr>
<tr><td>Demos done</td><td class="n"></td><td class="n"></td></tr><tr><td>Pilots started</td><td class="n"></td><td class="n"></td></tr>
<tr><td>Paying customers</td><td class="n"></td><td class="n"></td></tr><tr><td>Pending follow-ups on Saturday</td><td class="n">0</td><td class="n"></td></tr>
<tr><td>Best lead source this week</td><td class="n"></td><td class="n"></td></tr></table>
<h2>What worked?</h2><div style="height:40px;border-bottom:1.5px solid #EEF0EA"></div>
<h2>What didn’t?</h2><div style="height:40px;border-bottom:1.5px solid #EEF0EA"></div>
<h2>One change for next week</h2><div style="height:40px;border-bottom:1.5px solid #EEF0EA"></div>
<p style="margin-top:12px;font-size:13px">Send these numbers to the founder every Saturday. Weekly targets are on each week’s first page.</p>''', top_left='Weekly review', anchor='review'))

PAGES.append(pg('''<div class="k" style="margin-top:22px">30 January</div><h1 style="margin-top:6px">January <span>scoreboard.</span></h1>
<table class="f" style="margin-top:12px"><tr><th>Number</th><th style="text-align:center">Target</th><th style="text-align:center">Actual</th></tr>
<tr><td>New leads</td><td class="n">120</td><td class="n"></td></tr><tr><td>Demos done</td><td class="n">30</td><td class="n"></td></tr>
<tr><td>Pilots started</td><td class="n">10</td><td class="n"></td></tr><tr><td>Paying customers</td><td class="n">2</td><td class="n"></td></tr>
<tr><td>Partners met</td><td class="n">2</td><td class="n"></td></tr><tr><td>Posts published</td><td class="n">26</td><td class="n"></td></tr></table>
<h2>Your real rates (for February’s plan)</h2>
<table class="f"><tr><td>Leads that booked a demo</td><td class="n">___ in ___</td></tr><tr><td>Demos that started a pilot</td><td class="n">___ in ___</td></tr>
<tr><td>Pilots that paid</td><td class="n">___ in ___</td></tr><tr><td>Best lead source</td><td class="n">__________</td></tr></table>
<h2>The 6-month goal stays</h2>
<div class="nums"><div class="nm"><b>2</b><span>Jan</span></div><div class="nm"><b>8</b><span>Feb</span></div><div class="nm"><b>18</b><span>Mar</span></div><div class="nm"><b>30</b><span>Apr</span></div><div class="nm"><b>45</b><span>May</span></div><div class="nm hi"><b>60</b><span>Jun</span></div></div>
<p class="sm" style="margin-top:6px">Total paying companies at each month end. Planning targets, not forecasts.</p>''', top_left='Scoreboard', anchor='score'))

open('daily.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>SEEAKK January daily plan</title><style>{PCSS}</style></head><body>{"".join(PAGES)}</body></html>')
NAMES = {'start': 'How to use this plan', 'myday': 'My day and my numbers', 'cal': 'Calendar', 'demo': 'Toolkit: 20-minute demo',
         'pilot': 'Toolkit: 30-day pilot', 'answers': 'Toolkit: answers to questions', 'videos': 'Toolkit: videos and posting',
         'seeakk': 'Toolkit: my SEEAKK pipeline', 'msgs': 'Messages M1-M9', 'review': 'Weekly review', 'score': 'January scoreboard'}
NAMES.update({f'w{n}': f'{w[0]}: {w[2]} ({w[1]})' for n, w in WEEKS.items()})
NAMES.update({f'd{n}': f'{wd} {n} Jan - {title}' for n, wd, title, *_ in DAYS})
TOC = [[1, 'Cover', 0]]
for i, html in enumerate(PAGES):
    m = re.match(r'<div class="p[^"]*" id="(\w+)"', html)
    if m:
        TOC.append([2 if m.group(1).startswith('d') else 1, NAMES[m.group(1)], i])
SLIDE_TITLES = ['Title: 60 paying companies by 30 June 2027', 'Where we start', 'The goal, worked backwards', 'Six months at a glance',
                'How we win customers', 'The month-by-month plan', 'Growing the team', 'January: the first 30 days', 'What I need from you',
                'How we track progress']
assert len(SLIDE_TITLES) == len(S)
json.dump({'founder': [[1, t, i + 1] for i, t in enumerate(SLIDE_TITLES)], 'daily': [[l, t, p + 1] for l, t, p in TOC]}, open('bookmarks.json', 'w'), indent=1)
print('founder slides', len(S), '· daily pages', len(PAGES), '· January totals', TOT)
