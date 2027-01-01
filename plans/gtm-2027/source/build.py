# Builds plan.html for the SEEAKK 6-month go-to-market plan.
#   python3 build.py && node topdf.cjs plan.html ../SEEAKK-6-Month-Sales-and-Marketing-Plan.pdf
# The day-by-day section is paginated in the browser (see the script at the end of the page).
import html

E = html.escape
CSS = r"""
@font-face{font-family:G;src:url(glacial-indifference-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:G;src:url(glacial-indifference-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:B;src:url(barlow-semi-condensed-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:B;src:url(barlow-semi-condensed-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:A;src:url(anek-600-malayalam.woff2) format('woff2');font-weight:600;unicode-range:U+0307,U+0323,U+0951-0952,U+0964-0965,U+0B83,U+0D00-0D7F,U+1CDA,U+1CF2,U+200C-200D,U+20B9,U+25CC,U+A830-A832}
@font-face{font-family:A;src:url(anek-800-malayalam.woff2) format('woff2');font-weight:800;unicode-range:U+0307,U+0323,U+0951-0952,U+0964-0965,U+0B83,U+0D00-0D7F,U+1CDA,U+1CF2,U+200C-200D,U+20B9,U+25CC,U+A830-A832}
@font-face{font-family:AL;src:url(anek-600-latin.woff2) format('woff2');font-weight:600}
@page{size:A4;margin:0}
:root{--g:#79B657;--g2:#5aa227;--dg:#007232;--ink:#0E0F12;--mu:#5f6670;--ln:#E4E7DF;--soft:#F2F7EE;--red:#D9473B}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:G,A,sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{position:relative;width:210mm;height:297mm;overflow:hidden;background:#fff;page-break-after:always}
.in{position:absolute;left:46px;right:46px;top:104px;bottom:62px;overflow:hidden}
.logo{position:absolute;right:42px;top:30px;width:132px}
.hk{position:absolute;left:46px;top:40px;font:700 11px B;letter-spacing:.2em;color:#a3a9ae;text-transform:uppercase}
.kick{font:700 12px B;letter-spacing:.22em;color:var(--g2);text-transform:uppercase}
h1{font:700 31px/1.1 G;letter-spacing:-.01em}
h1 b,h2 b,h3 b{color:var(--g2)}
h2{font:700 20px/1.2 G;margin:18px 0 8px}
h3{font:700 15px/1.25 G}
p,li{font:400 13px/1.45 G,A;color:#2b3036}
ul{padding-left:16px}
li{margin:2px 0}
.ft{position:absolute;left:46px;right:46px;bottom:24px;display:flex;justify-content:space-between;font:600 10.5px B;letter-spacing:.08em;color:#9aa0a6;text-transform:uppercase}
.ft i{font-style:normal;color:var(--g2)}
.pan{background:var(--g);color:#fff;border-radius:26px}
.dark{background:var(--ink);color:#fff;border-radius:22px}
.chip{display:inline-block;padding:5px 11px;border-radius:999px;background:var(--soft);color:var(--dg);font:700 12px B;letter-spacing:.03em;margin:0 5px 6px 0}
.card{background:#fff;border:1.5px solid var(--ln);border-radius:18px;padding:13px 15px}
.soft{background:var(--soft);border-radius:18px;padding:13px 15px}
.note{font:600 10.5px/1.4 B;color:#8f959b;letter-spacing:.03em}
.num{width:26px;height:26px;border-radius:50%;background:var(--g);color:#fff;display:grid;place-items:center;font:700 13px G;flex-shrink:0}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:11px}
.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}
.row{display:flex;gap:10px;align-items:flex-start}
table.t{border-collapse:separate;border-spacing:0;width:100%;font:400 12.5px/1.35 G}
table.t th{font:700 11px B;letter-spacing:.08em;text-transform:uppercase;color:#fff;background:var(--dg);padding:8px 9px;text-align:left}
table.t th:first-child{border-top-left-radius:12px}table.t th:last-child{border-top-right-radius:12px}
table.t td{padding:7px 9px;border-bottom:1px solid var(--ln);vertical-align:top}
table.t tr:nth-child(even) td{background:#FAFBF8}
table.t td.n,table.t th.n{text-align:right;font-variant-numeric:tabular-nums}
table.t tr.tot td{font-weight:700;background:var(--soft);border-bottom:0}
.b{font-weight:700}.gr{color:var(--g2)}.dgc{color:var(--dg)}.mu{color:var(--mu)}
.o{display:inline-block;min-width:54px;text-align:center;padding:1px 6px;border-radius:6px;font:700 9.5px/15px B;letter-spacing:.08em;margin-right:6px;vertical-align:1px}
.o.you{background:var(--ink);color:#fff}.o.sales{background:var(--dg);color:#fff}.o.content{background:#DDEFD2;color:var(--dg)}.o.all{background:#E9EBE6;color:#3b4046}
/* day cards */
.wk{margin:2px 0 10px;padding:12px 16px;border-radius:18px;background:var(--ink);color:#fff}
.wk .k{font:700 11px B;letter-spacing:.2em;color:#9ed27e;text-transform:uppercase}
.wk .h{font:700 19px/1.2 G;margin-top:3px}
.wk .s{font:400 12.5px/1.4 G;color:#d6dad3;margin-top:4px}
.wk .c{margin-top:8px}.wk .c span{display:inline-block;padding:4px 10px;border-radius:999px;background:#25292f;color:#fff;font:700 11.5px B;letter-spacing:.03em;margin-right:5px}
.wk .c span b{color:#9ed27e}
.day{display:grid;grid-template-columns:58px 1fr 136px;gap:12px;border:1.5px solid var(--ln);border-radius:16px;padding:10px 12px;margin-bottom:8px}
.day.rest{background:#FAFBF8}
.dd{text-align:center;border-right:1.5px solid var(--ln);padding-right:8px}
.dd b{display:block;font:700 30px/1 G}
.dd span{display:block;font:700 11px B;letter-spacing:.14em;color:var(--g2);margin-top:3px}
.dd small{display:block;font:600 9.5px B;letter-spacing:.06em;color:#9aa0a6;margin-top:6px;text-transform:uppercase}
.dt{font:700 14.5px/1.25 G;display:flex;justify-content:space-between;gap:8px}
.dt i{font-style:normal;font:600 9.5px B;letter-spacing:.08em;color:#a3a9ae;white-space:nowrap;padding-top:2px}
.dt i::before{content:'';display:inline-block;width:10px;height:10px;border:1.5px solid #a3a9ae;border-radius:3px;margin-right:4px;vertical-align:-1px}
.day ul{list-style:none;padding:0;margin-top:4px}
.day li{font:400 11.6px/1.38 G;margin:3px 0;color:#2b3036}
.post{margin-top:6px;padding:5px 9px;border-radius:9px;background:var(--soft);font:400 11.4px/1.35 G;color:#1f3b12}
.post b{color:var(--dg);font-weight:700}
.dk{display:grid;grid-template-columns:1fr 1fr;gap:5px;align-content:start}
.kp{border-radius:9px;background:#F5F6F2;padding:5px 4px 4px;text-align:center}
.kp b{display:block;font:700 17px/1 G}
.kp span{display:block;font:700 8.5px B;letter-spacing:.1em;color:#8f959b;text-transform:uppercase;margin-top:2px}
.kp.z b{color:#c3c7c0}
.kp.hi{background:var(--dg)}.kp.hi b,.kp.hi span{color:#fff}
.sp{grid-column:1 / 3;border-radius:9px;background:var(--soft);padding:7px 8px;font:700 11px/1.35 G;color:var(--dg)}
.kh{grid-column:1 / 3;font:700 8.5px B;letter-spacing:.12em;color:#a3a9ae;text-transform:uppercase}
/* scripts */
.sc{border:1.5px solid var(--ln);border-radius:16px;padding:10px 13px;margin-bottom:8px}
.sc h3{font-size:13.5px}
.sc .en{font:400 11.6px/1.42 G;color:#2b3036;margin-top:4px}
.sc .ml{font:600 12px/1.55 A,AL,G;color:#1f3b12;margin-top:5px;padding:6px 9px;border-radius:9px;background:var(--soft)}
.ml{font-family:A,AL,G}
.flow{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.flow span{padding:6px 10px;border-radius:999px;background:var(--soft);color:var(--dg);font:700 12px B}
.flow em{font-style:normal;color:#a3a9ae;font:700 13px B}
.toc{display:grid;grid-template-columns:1fr 30px 1fr 30px;column-gap:14px;row-gap:4px;font:400 12.5px G}
.tight h2{margin:12px 0 6px}.tight table.t td{padding:5px 8px}.tight table.t th{padding:6px 8px}.tight .card{padding:10px 13px}.tight .soft{padding:10px 13px}
.toc a{color:var(--ink);text-decoration:none}
.toc span{text-align:right;font:700 12.5px B;color:var(--g2)}
.mc{border:1.5px solid var(--ln);border-radius:18px;padding:12px 15px;margin-bottom:10px}
.mc .top{display:flex;justify-content:space-between;align-items:flex-start;gap:10px}
.mc .mk{font:700 11px B;letter-spacing:.2em;color:var(--g2);text-transform:uppercase}
.mc .mt{font:700 18px/1.2 G;margin-top:2px}
.mc .mg{font:400 12.5px/1.4 G;color:var(--mu);margin-top:2px}
.mc .tg{display:flex;gap:5px;flex-shrink:0}
.mc .tg div{width:58px;border-radius:10px;background:#F5F6F2;text-align:center;padding:5px 2px}
.mc .tg div.hi{background:var(--dg);color:#fff}
.mc .tg b{display:block;font:700 16px/1 G}.mc .tg span{display:block;font:700 8px B;letter-spacing:.1em;text-transform:uppercase;margin-top:3px;opacity:.75}
.mc .bd{display:grid;grid-template-columns:1.25fr 1fr;gap:14px;margin-top:8px}
.mc li{font-size:12px;line-height:1.4;margin:1px 0}
.mc .kv{font:400 11.8px/1.4 G;color:#2b3036;margin-bottom:5px}
.mc .kv b{display:block;font:700 9.5px B;letter-spacing:.12em;color:#8f959b;text-transform:uppercase}
.mc .dn{margin-top:7px;padding:6px 10px;border-radius:10px;background:var(--soft);font:700 12px/1.35 G;color:var(--dg)}
.box{display:inline-block;width:100%;height:20px;border-bottom:1px solid #cfd3cb}
table.f td{height:23px}
"""

FOOT = 'SEEAKK · 6-month sales and marketing plan'


def page(body, head='', sec=None, cls=''):
    s = f' data-sec="{sec}"' if sec else ''
    hk = f'<div class="hk">{head}</div>' if head else ''
    return (f'<div class="pg {cls}"{s}>{hk}<img class="logo" src="logo.png"><div class="in">{body}</div>'
            f'<div class="ft"><span>{FOOT}</span><span>Internal · planning targets, not forecasts &nbsp;·&nbsp; <i class="pn"></i></span></div></div>')


def ul(items, cls=''):
    return f'<ul class="{cls}">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


OWN = {'YOU': 'you', 'SALES': 'sales', 'CONTENT': 'content', 'ALL': 'all', 'YOU + CONTENT': 'all'}

# ------------------------------------------------------------------ Month 1, day by day
# targets: (leads, talks, demos, pilots, paid)  or a string for set-up / review days
W = [
 dict(k='Week 0 · Fri 1 – Sun 3 Jan', h='Set up: everything ready to sell',
      s='Three quiet holiday days to build what every later day depends on: your lists, the sales kit and the first videos.',
      days=[
  ('1', 'FRI', 'Set the target. Write your lists.', [
    ('YOU', 'Read this plan. Fix your price and the pilot terms for yourself (internal only, never posted).'),
    ('YOU', 'Write 30 <b>referrers</b>: friends, past clients, CAs, bankers, consultants, association members who know business owners.'),
    ('YOU', 'Write the <b>Warm list</b>: 50 businesses you know with 3+ people handling enquiries (best-fit industries).'),
    ('SALES', 'Set up SEEAKK for our own sales: stages and lead sources (see Sales process). Every SEEAKK lead lives here.')],
   'Reel 012 “Deals stuck in a stage” (ready) + a New Year story', '30 referrers and 50 warm prospects listed · pipeline set up'),
  ('2', 'SAT', 'Build the sales kit.', [
    ('YOU', 'Create the demo account with <b>sample names and numbers only</b>. Never show real customer data.'),
    ('YOU', 'Practise the 20-minute demo twice and time it (see Demo flow). Decide the Founding Customer offer.'),
    ('SALES', 'Save scripts S1–S10 as WhatsApp quick replies. Keep the company profile PDF ready to send.'),
    ('CONTENT', 'Instagram highlights: Demo · How it works · FAQ · Contact. Pin the 3 best reels.')],
   'Story poll: “What is the No. 1 reason your leads go cold?”', 'Demo practised 2× · scripts saved · profile ready'),
  ('3', 'SUN', 'Record videos. Brief the team.', [
    ('YOU + CONTENT', 'Record live-demo videos <b>L1–L6</b> in one sitting (see Video playbook).'),
    ('YOU', '45-minute team kickoff: the 6-month target, roles, the 9:30 huddle and the daily scorecard.'),
    ('CONTENT', 'Edit L1 and L2. Fill the 2-week post calendar.')],
   'Story question: “Business owners: what would you fix first this year?”', '6 videos recorded · team briefed'),
 ]),
 dict(k='Week 1 · Mon 4 – Sun 10 Jan', h='Referral launch',
      s='Call all 30 referrers and message the Warm list. Turn every introduction into a booked demo within 15 minutes.',
      days=[
  ('4', 'MON', 'Referral launch.', [
    ('YOU', 'Call referrers 1–10 (call, don’t text). Ask each for 3 introductions; send them S2 to forward.'),
    ('SALES', 'Message 20 people on the Warm list one by one (S3). No broadcast lists.'),
    ('SALES', 'Call every introduction within 15 minutes (S4). Offer two demo slots.'),
    ('CONTENT', 'Reply to every comment and DM within 1 hour (S10 for “DEMO”).')],
   'Animated reel A1 “No one owns the lead”', (8, 20, 0, 0, 0), 'Referrers called: 10'),
  ('5', 'TUE', 'Referrers 11–20. First demo.', [
    ('YOU', 'Call referrers 11–20. Give your first 20-minute demo.'),
    ('SALES', 'Call new introductions within 15 minutes. 20 more Warm-list messages.'),
    ('SALES', 'Confirm every booked demo (S5) and remind them 1 hour before.')],
   'Live demo L1 “SEEAKK in 60 seconds”', (8, 20, 1, 0, 0), 'Referrers called: 20'),
  ('6', 'WED', 'Referrers 21–30.', [
    ('YOU', 'Call referrers 21–30. 2 demos; send each the summary (S6) within 1 hour.'),
    ('SALES', 'Last 10 Warm-list messages. One polite follow-up to every no-reply (S7).')],
   'Tip T1 “The 15-minute rule for new leads” + carousel C1 “8 signs your leads are leaking”', (8, 20, 2, 0, 0), 'Referrers called: 30'),
  ('7', 'THU', 'Demo day.', [
    ('YOU', '2 demos. Ask everyone you demo: “Who else should see this?”'),
    ('SALES', 'Thank every referrer who gave an introduction (a personal message). Chase pending introductions.')],
   'Live demo L2 “A Meta lead reaches the right salesperson, automatically”', (6, 18, 2, 0, 0)),
  ('8', 'FRI', 'First pilot.', [
    ('YOU', '1 demo. Start <b>pilot #1</b> with a qualified team and do the Day-0 setup call the same day.'),
    ('SALES', 'Follow up every demo done this week: “What would stop you from starting the pilot?”')],
   'Live demo L3 “Why SEEAKK asks for the next follow-up date and time”', (6, 18, 1, 1, 0)),
  ('9', 'SAT', 'Week 1 review.', [
    ('YOU', '1 demo. 5 pm: 30-minute weekly review (see Tracking). Fix the scripts where people said no.'),
    ('SALES', 'Zero pending follow-ups before leaving. Pilot #1: day-1 check-in with their champion.'),
    ('CONTENT', 'Behind-the-scenes story of the week (real numbers only).')],
   'Live demo L4 “The salesperson’s morning: pending follow-ups first”', (4, 12, 1, 0, 0)),
  ('10', 'SUN', 'Rest. Then record.', [
    ('YOU + CONTENT', '2-hour batch: record L7–L10. Plan the week 2 posts.'),
    ('ALL', 'ElevenLabs voice credits renew today: back to 2 animated reels a week.')],
   'Stories only (a poll)', '4 videos recorded · week 2 planned'),
 ]),
 dict(k='Week 2 · Mon 11 – Sun 17 Jan', h='Demo week',
      s='Second round of introductions, the first direct calls to best-fit businesses, the first pilots and the first Instagram Live.',
      days=[
  ('11', 'MON', 'Round two.', [
    ('YOU', '2 demos. Start <b>pilot #2</b>.'),
    ('SALES', 'Ask referrers who gave introductions for round two. Build the <b>Direct list</b>: 30 businesses in your 2 best-fit industries.'),
    ('SALES', 'Pilot #1 day-3 check: is every salesperson adding follow-ups with dates?')],
   'Animated reel A2 “‘I’ll call next week’: a follow-up needs a date”', (6, 22, 2, 1, 0)),
  ('12', 'TUE', 'Direct calls start.', [
    ('YOU', '2 demos.'),
    ('SALES', '20 Direct-list calls (S4). Log every call and its outcome in SEEAKK.'),
    ('CONTENT', 'Announce Thursday’s Instagram Live in stories.')],
   'Live demo L5 “Turn a monthly target into daily work”', (6, 22, 2, 0, 0)),
  ('13', 'WED', 'Answer the objections.', [
    ('YOU', '1 demo. Start <b>pilot #3</b>. Write the top 5 objections you heard and your best answers.'),
    ('SALES', '20 Direct-list calls. Book demos for Thursday and Friday.')],
   'Tip T2 “‘Price’ is rarely the real reason you lost the deal” + carousel C2 “SEEAKK vs a traditional CRM”', (5, 22, 1, 1, 0)),
  ('14', 'THU', 'First Instagram Live.', [
    ('YOU', '1 demo. <b>7:30 pm Instagram Live #1</b> (20 min): show SEEAKK with sample data, answer questions, end with “DM DEMO”.'),
    ('ALL', 'Everyone posts the Live on their WhatsApp status. Content replies to DMs during the Live.')],
   'Live demo L6 “Days in stage: see where deals get stuck”', (6, 20, 1, 0, 0)),
  ('15', 'FRI', 'Pilot reviews.', [
    ('YOU', '2 demos. Start <b>pilot #4</b>. Pilot #1 day-7 review with the owner: look at their dashboard together.'),
    ('SALES', 'Follow up every open demo from weeks 1 and 2.')],
   'Animated reel A3 “Targets remembered only at month end”', (5, 20, 2, 1, 0)),
  ('16', 'SAT', 'Week 2 review.', [
    ('YOU', 'Weekly review: which source gives the most demos? Put more time there next week.'),
    ('SALES', 'Zero pending follow-ups. Every lost lead gets a Loss of Business reason.')],
   'Live demo L7 “Stage rules: key details before a lead moves forward”', (2, 10, 0, 0, 0)),
  ('17', 'SUN', 'Rest.', [
    ('CONTENT', 'Stories only. Plan the week 3 posts.')],
   'Stories only', 'Rest day'),
 ]),
 dict(k='Week 3 · Mon 18 – Sun 24 Jan', h='Pilots and partners',
      s='Keep every pilot active, and open the channel that scales: agencies and consultants who introduce their clients.',
      days=[
  ('18', 'MON', 'Build the partner list.', [
    ('YOU', '2 demos. Start <b>pilot #5</b>. List 20 partners: Meta-ads and digital agencies, lead generation agencies, consultants, sales trainers, CA firms, business associations.'),
    ('SALES', '20 Direct calls. Check in with every running pilot; pilot #2 day-7 review.')],
   'Animated reel A4 “The manager who spends all day chasing updates”', (5, 22, 2, 1, 0), 'Partners listed: 20'),
  ('19', 'TUE', 'Partner calls.', [
    ('YOU', '2 demos. Call partners 1–10 with the partner pitch (S8).'),
    ('SALES', '20 Direct calls. Ask every demo from last week for a decision.')],
   'Live demo L8 “Loss of Business: every lost lead, with a reason”', (6, 22, 2, 0, 0), 'Partners called: 10'),
  ('20', 'WED', 'Partner meetings.', [
    ('YOU', '1 demo. Start <b>pilot #6</b>. Meet 2 partners: show the demo, agree how introductions and rewards work.'),
    ('SALES', 'Call partners 11–20 to book meetings. Pilot #3 day-7 review.')],
   'Tip T3 “Stop sharing leads in a WhatsApp group” + carousel C3 “From monthly target to daily plan (illustrative)”', (5, 20, 1, 1, 0), 'Partner meetings: 2'),
  ('21', 'THU', 'Instagram Live #2.', [
    ('YOU', '2 demos. <b>7:30 pm Live #2</b>: “Follow-ups without chasing your team”.'),
    ('CONTENT', 'Promote the Live in stories and WhatsApp status. Reply to DMs.')],
   'Live demo L9 “Supervisor approvals: important changes get a second look”', (6, 20, 2, 0, 0)),
  ('22', 'FRI', 'Founding Customer offer.', [
    ('YOU', '1 demo. Start <b>pilot #7</b>. Pilot #1 day-14 review: present the Founding Customer offer.'),
    ('SALES', 'Ask every pilot user what helps and what confuses them. Share it with the product team.')],
   'Animated reel A5 “When staff leave, the chats stay”', (5, 20, 1, 1, 0)),
  ('23', 'SAT', 'Week 3 review.', [
    ('YOU', 'Weekly review. Partners who said yes get the partner kit: profile PDF, 3 demo videos, S2.'),
    ('SALES', 'Zero pending follow-ups. Every lost lead has a reason.')],
   'Live demo L10 “Ask the AI assistant for today’s report” (only if live for customers)', (3, 10, 0, 0, 0), 'Partner meetings: 3'),
  ('24', 'SUN', 'Rest. Then record.', [
    ('YOU + CONTENT', 'Record L11–L12 and 2 spare videos for February. Plan week 4.')],
   'Stories only', '4 videos recorded'),
 ]),
 dict(k='Week 4 · Mon 25 – Sun 31 Jan', h='Close and learn',
      s='The first paying customers, introductions from happy pilots, and a February plan built on your real numbers.',
      days=[
  ('25', 'MON', 'First paying customer.', [
    ('YOU', '2 demos. Start <b>pilot #8</b>. Close <b>Founding Customer #1</b> (the pilot team using SEEAKK daily): payment, then a welcome call.'),
    ('YOU', 'Pilot #2 day-14 review: present the Founding Customer offer.'),
    ('SALES', '20 calls. Follow up every partner.')],
   'Animated reel A6 “Revenue you can trust: approved closed deals”', (5, 20, 2, 1, 1)),
  ('26', 'TUE', 'Republic Day: a light day.', [
    ('ALL', 'No demos. Sales sends polite WhatsApp follow-ups only.'),
    ('YOU', 'Write down what customer #1 said, in their words. Use it publicly only with written permission.')],
   'Live demo L11 “Customer chats on the lead page” (only if live for customers)', (2, 8, 0, 0, 0)),
  ('27', 'WED', 'Pilot reviews.', [
    ('YOU', '2 demos. Start <b>pilot #9</b>. Pilot #3 day-14 review with the Founding Customer offer.'),
    ('SALES', '20 calls. Day-7 reviews for pilots #5 and #6.')],
   'Tip T4 “The 10-minute daily sales huddle” + carousel C4 “What happens in a 30-day pilot”', (5, 20, 2, 1, 0)),
  ('28', 'THU', 'Live #3. Customer #2.', [
    ('YOU', '2 demos. Close <b>Founding Customer #2</b>. <b>7:30 pm Live #3</b>: “Q&amp;A: set up your sales pipeline”.'),
    ('CONTENT', 'Promote the Live. Reply to DMs.')],
   'Live demo L12 “The manager’s 5-minute morning review”', (5, 20, 2, 0, 1)),
  ('29', 'FRI', 'Ask for introductions.', [
    ('YOU', '1 demo. Start <b>pilot #10</b>. Ask every pilot and customer for 2 introductions (S9).'),
    ('SALES', 'Update every stage in SEEAKK. Every lost lead gets a Loss of Business reason.')],
   'Animated reel A7 “Every action on record: who changed what”', (3, 18, 1, 1, 0)),
  ('30', 'SAT', 'Month 1 review.', [
    ('ALL', '90-minute review: target vs actual for every number, conversion rates, best lead source, top objections.'),
    ('YOU', 'Set February targets with your real conversion rates (the method on the 6-month target page).')],
   'Tip T5 “What we learned from 30 sales-team demos” (real learnings only)', 'Review done · February targets set'),
  ('31', 'SUN', 'Rest. Plan February.', [
    ('CONTENT', 'Content batch and post calendar for February week 1.')],
   'Stories only', 'February week 1 planned'),
 ]),
]


def kp(v, lab, hi=False):
    if v == 0:
        return f'<div class="kp z"><b>–</b><span>{lab}</span></div>'
    return f'<div class="kp{" hi" if hi else ""}"><b>{v}</b><span>{lab}</span></div>'


def day_html(d):
    num, dow, title, tasks, post, tg = d[:6]
    extra = d[6] if len(d) > 6 else None
    lis = ''.join(f'<li><span class="o {OWN[o]}">{o}</span>{t}</li>' for o, t in tasks)
    if isinstance(tg, str):
        dk = f'<div class="kh">Today’s target</div><div class="sp">{tg}</div>'
        rest = ' rest' if tg == 'Rest day' else ''
    else:
        l, c, dm, p, pd = tg
        dk = ('<div class="kh">Today’s target</div>' + kp(l, 'Leads') + kp(c, 'Talks') + kp(dm, 'Demos') + kp(p, 'Pilots', True)
              + kp(pd, 'Paying', True) + (f'<div class="sp" style="grid-column:2/3;padding:4px 6px;font-size:10px">{extra}</div>' if extra else '<div></div>'))
        rest = ''
    dn = int(num)
    return (f'<div class="day{rest}"><div class="dd"><b>{num}</b><span>{dow}</span><small>Jan · Day {dn}</small></div>'
            f'<div class="dm"><div class="dt">{title}<i>Done</i></div><ul>{lis}</ul><div class="post"><b>Post:</b> {post}</div></div>'
            f'<div class="dk">{dk}</div></div>')


def wk_html(w):
    tot = [0] * 5
    for d in w['days']:
        if not isinstance(d[5], str):
            tot = [a + b for a, b in zip(tot, d[5])]
    chips = ''
    if any(tot):
        lab = ['leads', 'conversations', 'demos', 'pilots', 'paying']
        chips = '<div class="c">' + ''.join(f'<span><b>{v}</b> {lab[i]}</span>' for i, v in enumerate(tot) if v) + '</div>'
    return f'<div class="wk"><div class="k">{w["k"]}</div><div class="h">{w["h"]}</div><div class="s">{w["s"]}</div>{chips}</div>', tot


flow, month = [], [0] * 5
for w in W:
    h, tot = wk_html(w)
    month = [a + b for a, b in zip(month, tot)]
    flow.append(h)
    flow += [day_html(d) for d in w['days']]
assert month == [120, 424, 30, 10, 2], month

# ------------------------------------------------------------------ static pages
P = []

# 1 cover
P.append('''<div class="pg" data-sec="cover">
  <svg style="position:absolute;left:0;top:0" width="794" height="1123" viewBox="0 0 794 1123">
    <defs><linearGradient id="w1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C9E6B6"/><stop offset="1" stop-color="#79B657"/></linearGradient>
      <linearGradient id="w2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#79B657"/><stop offset="1" stop-color="#2f7d1f"/></linearGradient>
      <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="#C7CCC2"/></pattern></defs>
    <path d="M0 0 H330 C 260 60 180 70 120 150 C 70 215 40 240 0 250 Z" fill="url(#w1)" opacity=".55"/>
    <rect x="610" y="40" width="160" height="110" fill="url(#dots)"/>
    <rect x="24" y="930" width="140" height="120" fill="url(#dots)"/>
    <path d="M794 640 C 690 700 640 800 560 860 C 470 930 380 940 300 1010 C 250 1055 230 1100 220 1123 H794 Z" fill="url(#w1)" opacity=".6"/>
    <path d="M794 760 C 720 800 690 880 620 930 C 540 985 470 1000 420 1060 C 400 1085 392 1105 388 1123 H794 Z" fill="url(#w2)"/>
  </svg>
  <img src="logo.png" style="position:absolute;left:58px;top:230px;width:320px">
  <div style="position:absolute;left:58px;top:370px;right:58px">
    <div class="kick">Go-to-market plan · January to June 2027</div>
    <div style="font:700 46px/1.08 G;margin-top:14px;letter-spacing:-.01em">The 6-month plan to<br>take SEEAKK to market.</div>
    <p style="font-size:17px;margin-top:20px;max-width:600px">The 6-month target, the plan for every month, and a day-by-day plan for Month 1 with each day’s duties and targets. Built for a small team, referrals, Instagram videos and, from March, Meta ads.</p>
    <div style="margin-top:26px;display:inline-block;padding:12px 22px;border-radius:999px;background:var(--ink);color:#fff;font:700 16px G">Target: <span style="color:#9ed27e">60 paying companies</span> by 30 June 2027</div>
  </div>
  <div style="position:absolute;left:58px;top:850px;font:600 12px/1.6 B;letter-spacing:.12em;color:#8a9097;text-transform:uppercase">Internal document for the SEEAKK team · 1 January 2027<br>All numbers are planning targets, not forecasts</div>
</div>''')

# 2 plan on one page
P.append(page(f'''
<div class="kick">The plan on one page</div>
<h1 style="margin-top:6px">One target, four engines, <b>one daily habit.</b></h1>
<div class="pan" style="margin-top:14px;padding:18px 24px;display:flex;justify-content:space-between;align-items:center">
  <div><div style="font:700 12px B;letter-spacing:.2em;text-transform:uppercase;opacity:.85">6-month target</div><div style="font:700 28px/1.1 G;margin-top:4px">60 paying companies<br>by 30 June 2027</div></div>
  <div style="text-align:right;font:700 13px/1.5 B;letter-spacing:.04em;white-space:nowrap">≈ 2,400 leads<br>≈ 330 demos<br>≈ 120 guided pilots</div>
</div>
<h2 style="margin-top:14px">The four engines</h2>
<div class="g2">
  <div class="card"><div class="row"><div class="num">1</div><div><h3>Referrals <span class="chip" style="margin:0 0 0 4px;padding:2px 8px;font-size:10.5px">from today</span></h3><p style="margin-top:3px">Your referrers and their introductions. The warmest leads and the fastest yes. Month 1 runs mostly on this.</p></div></div></div>
  <div class="card"><div class="row"><div class="num">2</div><div><h3>Instagram videos <span class="chip" style="margin:0 0 0 4px;padding:2px 8px;font-size:10.5px">from today</span></h3><p style="margin-top:3px">One post a day: animated explainer reels plus live software demos where you talk over the real screen. Weekly Instagram Live.</p></div></div></div>
  <div class="card"><div class="row"><div class="num">3</div><div><h3>Direct calls and partners <span class="chip" style="margin:0 0 0 4px;padding:2px 8px;font-size:10.5px">from week 2</span></h3><p style="margin-top:3px">Personal calls to best-fit businesses, and agencies or consultants who introduce their clients. This is the channel that scales.</p></div></div></div>
  <div class="card"><div class="row"><div class="num">4</div><div><h3>Meta ads <span class="chip" style="margin:0 0 0 4px;padding:2px 8px;font-size:10.5px">from March</span></h3><p style="margin-top:3px">Paid from revenue, not loans. Ad leads flow into SEEAKK automatically and get a call within 15 minutes.</p></div></div></div>
</div>
<h2>The growth loop</h2>
<div class="flow"><span>Referral · video · partner · ad</span><em>→</em><span>20-minute demo</span><em>→</em><span>Guided 30-day pilot</span><em>→</em><span>Paying customer</span><em>→</em><span>Story + introductions</span></div><p class="note" style="margin-top:5px">The loop repeats: every customer story and introduction brings the next leads.</p>
<h2>Seven rules that make it work</h2>
<div class="g2" style="row-gap:7px">
  <div class="row"><div class="num">1</div><p><b>Sell SEEAKK with SEEAKK.</b> Every lead, follow-up and lost reason goes into your own SEEAKK. It is also your best demo.</p></div>
  <div class="row"><div class="num">2</div><p><b>First call within 15 minutes</b> of every new lead, in working hours.</p></div>
  <div class="row"><div class="num">3</div><p><b>Every conversation ends with a next step and a date.</b> Zero pending follow-ups at day end.</p></div>
  <div class="row"><div class="num">4</div><p><b>One call to action everywhere:</b> DM “DEMO” or book a 20-minute demo.</p></div>
  <div class="row"><div class="num">5</div><p><b>Pilots only for qualified teams</b> (terms apply). Price is discussed in the demo, never posted.</p></div>
  <div class="row"><div class="num">6</div><p><b>Show only what is live</b> for customers today, with sample data in every demo and video.</p></div>
  <div class="row" style="grid-column:1/3"><div class="num">7</div><p><b>Numbers every day, review every Saturday, re-plan every month</b> with your real conversion rates.</p></div>
</div>
<h2>Contents</h2>
<div class="toc" id="toc"></div>
''', 'Overview', 'overview'))

# 3 target worked backwards
MROWS = [('Jan', 'Foundation and first pilots', 120, 30, 10, 2, 2), ('Feb', 'Convert pilots, make referrals a system', 200, 40, 14, 6, 8),
         ('Mar', 'Proof and the first ads test', 300, 50, 18, 10, 18), ('Apr', 'Scale what works', 450, 60, 22, 12, 30),
         ('May', 'Industry playbooks and team growth', 600, 70, 25, 15, 45), ('Jun', 'Systemise and go international', 750, 80, 28, 15, 60)]
assert sum(r[5] for r in MROWS) == 60 and MROWS[-1][6] == 60
cum = 0
for r in MROWS:
    cum += r[5]
    assert cum == r[6]
tr = ''.join(f'<tr><td class="b">{m}</td><td>{t}</td><td class="n">{l:,}</td><td class="n">{d}</td><td class="n">{p}</td><td class="n">{n}</td><td class="n b dgc">{c}</td></tr>' for m, t, l, d, p, n, c in MROWS)
tot = [sum(r[i] for r in MROWS) for i in (2, 3, 4, 5)]
tr += f'<tr class="tot"><td>Total</td><td></td><td class="n">{tot[0]:,}</td><td class="n">{tot[1]}</td><td class="n">{tot[2]}</td><td class="n">{tot[3]}</td><td class="n dgc">60</td></tr>'
P.append(page(f'''
<div class="kick">The 6-month target</div>
<h1 style="margin-top:6px">Start with the target, <b>work backwards.</b></h1>
<p style="margin-top:8px">The same reverse-engineering method SEEAKK teaches its customers, applied to SEEAKK’s own sales.</p>
<div class="g3" style="grid-template-columns:repeat(4,1fr);margin-top:14px">
  <div class="dark" style="padding:14px;text-align:center"><div style="font:700 30px G;color:#9ed27e">60</div><div style="font:700 11px B;letter-spacing:.1em;text-transform:uppercase">paying companies</div></div>
  <div class="soft" style="text-align:center"><div style="font:700 30px G">≈120</div><div style="font:700 11px B;letter-spacing:.1em;text-transform:uppercase;color:var(--mu)">guided pilots</div><div class="note" style="margin-top:3px">about 1 in 2 pilots buy</div></div>
  <div class="soft" style="text-align:center"><div style="font:700 30px G">≈330</div><div style="font:700 11px B;letter-spacing:.1em;text-transform:uppercase;color:var(--mu)">demos</div><div class="note" style="margin-top:3px">about 1 in 3 demos start a pilot</div></div>
  <div class="soft" style="text-align:center"><div style="font:700 30px G">≈2,400</div><div style="font:700 11px B;letter-spacing:.1em;text-transform:uppercase;color:var(--mu)">leads</div><div class="note" style="margin-top:3px">about 1 in 7 leads attends a demo</div></div>
</div>
<div class="note" style="margin-top:6px">Starting assumptions (illustrative). Warm referral leads convert better than ad leads, so the rate drops as ads grow.</div>
<h2>Month by month</h2>
<table class="t"><tr><th>Month</th><th>Theme</th><th class="n">Leads</th><th class="n">Demos</th><th class="n">Pilots</th><th class="n">New paying</th><th class="n">Total paying</th></tr>{tr}</table>
<p class="note" style="margin-top:6px">Pilots last 30 days, so most pilots started in one month become paying customers the next month.</p>
<div class="g2" style="margin-top:14px">
  <div class="card"><h3>What this means for a January working day</h3>{ul(['About <b>5 new leads</b>', 'About <b>20 real conversations</b> (calls or WhatsApp chats with a person)', '<b>1 to 2 demos</b>', 'A pilot started <b>every 2 to 3 days</b>'])}</div>
  <div class="card"><h3>Targets that protect growth</h3>{ul(['First call within <b>15 minutes</b>', '<b>Zero</b> pending follow-ups at day end', 'Keep at least <b>9 in 10</b> paying customers every month', '<b>2 introductions</b> from every happy customer'])}</div>
</div>
<div class="soft" style="margin-top:12px"><h3>Your revenue target</h3><p style="margin-top:3px"><b>Monthly revenue = paying companies × users per company × your price per user.</b> Example (illustrative): 60 companies × 8 users = 480 paid users. Put in your own price to get your June revenue target. Keep the price in this document only; it is never posted.</p></div>
<div class="card" style="margin-top:12px;border-color:#f0c8c3;background:#FFF8F6"><p><b>These are planning targets, not forecasts or guarantees.</b> On 30 January, replace the assumptions with your real conversion rates and re-plan February. Do the same at the end of every month.</p></div>
''', 'The 6-month target', 'target'))

# 4-5 month cards
MC = [
 ('Month 1 · January', 'Foundation and first pilots', 'Prove demand in your own network and build the daily selling habit.', MROWS[0],
  ['Work all 30 referrers and 50 warm prospects personally', 'Build the sales kit: demo account, 20-minute demo, scripts, profile PDF', 'Start 10 guided pilots with qualified teams; close 2 Founding Customers', 'Contact 20 possible partners and meet 3', 'Run SEEAKK’s own sales on SEEAKK'],
  '1 post a day, Monday to Saturday: 7 animated reels, 12 live demos, 5 tips, 4 carousels. 3 Instagram Lives.', 'You + Sales + Content', 'No ads. Save for March.', '10 pilots running and your real conversion rates known.'),
 ('Month 2 · February', 'Convert pilots, make referrals a system', 'Turn pilots into paying customers and make introductions happen every week.', MROWS[1],
  ['Day-7, 14 and 21 reviews for every pilot; close Founding Customers', 'A referral reward for customers and referrers (you set it)', '3 partners sending introductions', 'Webinar #1: “Sales execution for business owners” (45 min)', 'Founder on LinkedIn: 3 posts a week, reusing the reels'],
  'Same daily rhythm, English subtitles on every video, first customer feedback (written permission).', 'Add a part-time caller if Sales has more than 25 conversations a day.', 'Optional: boost your best reel with ₹3,000–5,000 to learn the ads tool.', '8 paying companies and 5+ introductions from customers.'),
 ('Month 3 · March', 'Proof and the first ads test', 'Show real proof, then learn what a customer costs from ads.', MROWS[2],
  ['First real customer story video (with written permission)', 'Meta lead-form ads; ad leads flow into SEEAKK automatically', 'Focus on the 2 industries that bought most: 1 reel and 1 carousel each, every week', 'Webinar #2; 5 active partners by month end'],
  'Daily posts, 1 customer story, industry posts.', 'Train Sales to run demos for small teams.', '₹15,000–20,000 test budget for the month.', 'You know your cost per lead, per demo and per paying customer from ads.'),
 ('Month 4 · April', 'Scale what works', 'Put money and time only into the channels that bring paying customers.', MROWS[3],
  ['Raise the budget on winning ads only; stop the rest', 'Retarget people who watched your videos or visited your profile', '5+ active partners, each with a partner kit', 'A second person gives demos; you review their recordings'],
  'Best ads become reels and the best reels become ads. 2 customer stories.', 'You + Sales + Content + a second demo-giver.', '₹30,000–40,000, only if the payback rule holds.', '30 paying companies and a second demo-giver.'),
 ('Month 5 · May', 'Industry playbooks and team growth', 'Make SEEAKK the obvious choice in your best industries.', MROWS[4],
  ['Industry demo accounts with sample data (for example real estate, study abroad, solar)', 'Industry ads and industry messages', 'Hire one sales and onboarding person, paid from revenue', '3 customer stories; a monthly webinar'],
  'Industry series: “SEEAKK for real estate”, “SEEAKK for study abroad” and so on.', 'Add an onboarding and support person.', '₹50,000–60,000, only if the payback rule holds.', '45 paying companies; you give fewer than half the demos.'),
 ('Month 6 · June', 'Systemise and go international', 'Growth runs without you on every call, and you test the next market.', MROWS[5],
  ['English videos and a small English ad test in one market where you have contacts', 'One partner in that market', 'An annual plan option for customers (your pricing decision)', 'Write the playbook: scripts, demo, pilot, onboarding', '6-month review; set the next 6-month target'],
  'English and Malayalam content; customer stories in English.', 'The team runs the daily plan; you lead partners, big deals and the Lives.', '₹60,000–80,000 split between the home market and the test market.', '60 paying companies and a written, repeatable sales system.'),
]


def mcard(m):
    name, theme, goal, r, focus, content, team, ads, done = m
    tg = (f'<div class="tg"><div><b>{r[2]:,}</b><span>Leads</span></div><div><b>{r[3]}</b><span>Demos</span></div><div><b>{r[4]}</b><span>Pilots</span></div>'
          f'<div class="hi"><b>{r[5]}</b><span>New paying</span></div><div><b>{r[6]}</b><span>Total</span></div></div>')
    return (f'<div class="mc"><div class="top"><div><div class="mk">{name}</div><div class="mt">{theme}</div><div class="mg">{goal}</div></div>{tg}</div>'
            f'<div class="bd"><div>{ul(focus)}</div><div><div class="kv"><b>Content</b>{content}</div><div class="kv"><b>Team</b>{team}</div><div class="kv"><b>Ads</b>{ads}</div></div></div>'
            f'<div class="dn">Done when: {done}</div></div>')


P.append(page('<div class="kick">Month by month</div><h1 style="margin:6px 0 12px">Six months, <b>one step at a time.</b></h1>' + ''.join(mcard(m) for m in MC[:3]), 'Month-by-month plan', 'months'))
P.append(page(''.join(mcard(m) for m in MC[3:]) + '''
<div class="soft" style="margin-top:4px"><h3>The payback rule for ads</h3><p style="margin-top:3px">Spend more on ads only when the cost of winning one paying customer is less than <b>3 months</b> of that customer’s payments. If it is not, fix the ad, the form or the first call before adding money.</p></div>''', 'Month-by-month plan'))

# 6 team + rhythm
P.append(page(f'''
<div class="kick">Your team</div>
<h1 style="margin-top:6px">Who does what, <b>every day.</b></h1>
<p style="margin-top:8px">Three roles. If you have more people, split the Sales role; if you have only two, Sales also answers DMs and Content also books demos from DMs.</p>
<div class="g3" style="margin-top:12px">
  <div class="card"><span class="o you">YOU</span><h3 style="margin-top:6px">Founder</h3><p style="margin-top:3px">Referrers and partners, demos, closing, Instagram Lives, the weekly review.</p><div class="soft" style="margin-top:8px;padding:9px 11px">{ul(['<b>2</b> demos', '<b>3</b> referrer or partner touches', '<b>15 min</b> on DMs and comments'])}</div></div>
  <div class="card"><span class="o sales">SALES</span><h3 style="margin-top:6px">Sales and follow-up</h3><p style="margin-top:3px">First calls, WhatsApp, booking demos, confirmations, follow-ups, pilot check-ins.</p><div class="soft" style="margin-top:8px;padding:9px 11px">{ul(['<b>20+</b> real conversations', '<b>2</b> demos booked', 'First call in <b>15 min</b>', '<b>0</b> pending follow-ups at 6 pm'])}</div></div>
  <div class="card"><span class="o content">CONTENT</span><h3 style="margin-top:6px">Content and community</h3><p style="margin-top:3px">Shooting, editing, posting, stories, comments and DMs, the team’s WhatsApp status.</p><div class="soft" style="margin-top:8px;padding:9px 11px">{ul(['<b>1</b> post', '<b>3–5</b> stories', 'Every DM answered in <b>1 hour</b>', '<b>15</b> comments on target accounts'])}</div></div>
</div>
<h2>The daily rhythm (Monday to Saturday)</h2>
<table class="t">
<tr><th style="width:110px">Time</th><th>What happens</th><th style="width:130px">Who</th></tr>
<tr><td class="b">9:30 – 9:40</td><td><b>Huddle:</b> yesterday vs target, today’s targets, pending follow-ups must be zero. Look at the SEEAKK dashboard together.</td><td>Everyone</td></tr>
<tr><td class="b">9:40 – 12:30</td><td><b>Calling block:</b> new leads first, then due follow-ups, then outreach. You call referrers and partners.</td><td>Sales, You</td></tr>
<tr><td class="b">12:30 – 1:00</td><td><b>Post of the day goes live.</b> Reply to every comment in the first 30 minutes.</td><td>Content</td></tr>
<tr><td class="b">2:00 – 5:00</td><td><b>Demo slots:</b> 2:30, 3:30 and 4:30. Send the summary (S6) within 1 hour of each demo.</td><td>You</td></tr>
<tr><td class="b">5:00 – 6:00</td><td><b>Follow-ups and pilot check-ins.</b> Update every lead’s stage and next step in SEEAKK.</td><td>Sales</td></tr>
<tr><td class="b">6:00 – 6:15</td><td><b>Day end:</b> fill the scorecard, plan tomorrow’s calls and demos.</td><td>Everyone</td></tr>
<tr><td class="b">Evening</td><td>Stories. <b>Thursday 7:30 pm: Instagram Live</b> (from 14 January).</td><td>Content, You</td></tr>
</table>
<h2>The weekly rhythm</h2>
<div class="g3">
  <div class="soft"><h3>Monday</h3><p style="margin-top:3px">Plan the week’s targets by person. Set leads and calls targets in SEEAKK.</p></div>
  <div class="soft"><h3>Saturday, 5 pm</h3><p style="margin-top:3px">30-minute weekly review with the template on the Tracking page. One change for next week.</p></div>
  <div class="soft"><h3>Sunday</h3><p style="margin-top:3px">Rest. Every second Sunday: a 2-hour video recording batch.</p></div>
</div>
<p class="note" style="margin-top:10px">Post the reel between 12:30 and 1:30 pm or between 7 and 9 pm. After 4 weeks, check Instagram Insights and keep the time that works better.</p>
''', 'Team and rhythm', 'team'))

# 7 sales process
P.append(page(f'''
<div class="kick">The sales process</div>
<h1 style="margin-top:6px">From first call <b>to paying customer.</b></h1>
<div class="card" style="margin-top:12px"><h3>SEEAKK’s own pipeline in SEEAKK</h3>
<div class="flow" style="margin-top:8px"><span>New</span><em>→</em><span>Contacted</span><em>→</em><span>Demo booked</span><em>→</em><span>Demo done</span><em>→</em><span>Pilot</span><em>→</em><span style="background:var(--dg);color:#fff">Won</span><em>or</em><span style="background:#FBE9E7;color:#b23a2f">Loss of Business + reason</span></div>
<p style="margin-top:8px"><b>Lead sources:</b> Referral · Warm list · Direct · Instagram · Partner · Ads · Website. Tag every lead, so the monthly review shows which source brings paying customers.</p></div>
<div class="g2" style="margin-top:11px">
  <div class="card"><h3>The 20-minute demo</h3>
  <table class="t" style="margin-top:6px"><tr><td class="b" style="width:64px">0–3</td><td>Ask: team size, where leads come from, how follow-ups are tracked today, the one thing that hurts most.</td></tr>
  <tr><td class="b">3–13</td><td>Show only the <b>3 features</b> that solve their pain. Ad leads go cold → Meta import and auto-assign. Forgotten follow-ups → mandatory follow-up. No visibility → dashboard.</td></tr>
  <tr><td class="b">13–16</td><td>The manager’s view: who is on track, who is falling behind, which leads need attention.</td></tr>
  <tr><td class="b">16–20</td><td>If they qualify: offer the guided 30-day pilot and book the setup date. Send S6 within 1 hour.</td></tr></table></div>
  <div class="card"><h3>Who qualifies for a pilot (suggested terms)</h3>{ul(['3 or more people handle enquiries', 'New enquiries every week', 'The owner or sales head joins the setup and the reviews', 'One “champion” on their team who answers your check-ins', 'They agree to the day-7 and day-14 reviews'])}
  <h3 style="margin-top:9px">The guided 30-day pilot</h3>
  <table class="t" style="margin-top:5px"><tr><td class="b" style="width:74px;white-space:nowrap">Day 0</td><td>Setup call: users, stages, lead sources, targets; bring in current leads.</td></tr>
  <tr><td class="b" style="white-space:nowrap">Day 1–3</td><td>Daily check with the champion. Fix problems the same day.</td></tr>
  <tr><td class="b">Day 7</td><td>Review with the owner on their dashboard. Agree one improvement.</td></tr>
  <tr><td class="b">Day 14</td><td>Results so far + the Founding Customer offer.</td></tr>
  <tr><td class="b" style="white-space:nowrap">Day 21–30</td><td>Decision: paid start, or a recorded Loss of Business reason.</td></tr></table></div>
</div>
<h2>Answers to the objections you will hear</h2>
<table class="t">
<tr><th style="width:200px">They say</th><th>You answer</th></tr>
<tr><td class="b">“We already use Excel or a CRM.”</td><td>Keep what works. SEEAKK is about making follow-ups happen, not only recording them. We can bring your current leads in during the pilot.</td></tr>
<tr><td class="b">“My staff won’t use it.”</td><td>That is what it is built for: the next follow-up needs a date, pending follow-ups come first, and you see who is on track. It supports your team and your leadership.</td></tr>
<tr><td class="b">“What’s the price?”</td><td>It depends on your team size. Let me first show you whether it fits; I’ll share pricing at the end of the demo.</td></tr>
<tr><td class="b">“We’re too small.”</td><td>SEEAKK is built for teams of 3 to 30 people handling enquiries. Small teams feel every lost lead.</td></tr>
<tr><td class="b">“Not now, we’re busy.”</td><td>Busy weeks are when leads slip most. The pilot setup is one call, and we do it with you.</td></tr>
</table>
''', 'Sales process', 'sales', 'tight'))

# 8 referrals and partners
P.append(page(f'''
<div class="kick">Referrals and partners</div>
<h1 style="margin-top:6px">Warm introductions now, <b>partners to scale.</b></h1>
<h2>The referral engine (Month 1)</h2>
<div class="g3" style="grid-template-columns:repeat(3,1fr);row-gap:9px">
  <div class="soft"><div class="row"><div class="num">1</div><p><b>List.</b> 30 referrers: people who know business owners with sales teams.</p></div></div>
  <div class="soft"><div class="row"><div class="num">2</div><p><b>Call, don’t text.</b> A call gets 3 names. A text gets “sure, will check”.</p></div></div>
  <div class="soft"><div class="row"><div class="num">3</div><p><b>Make it easy.</b> Send S2 so they can forward it in one tap.</p></div></div>
  <div class="soft"><div class="row"><div class="num">4</div><p><b>Speed.</b> Call every introduction within 15 minutes.</p></div></div>
  <div class="soft"><div class="row"><div class="num">5</div><p><b>Report back.</b> Tell the referrer when you met their contact.</p></div></div>
  <div class="soft"><div class="row"><div class="num">6</div><p><b>Thank.</b> A personal thank-you, and a reward after the first payment (you decide).</p></div></div>
</div>
<div class="card" style="margin-top:10px"><h3>Customer referrals</h3><p style="margin-top:3px">Ask at pilot day 14 and after the first paid month (S9). Target: <b>2 introductions from every happy customer.</b> From February, give customers a referral reward you can afford (for example, a free month for each introduction that becomes a customer).</p></div>
<h2>Partners: the channel that scales (from week 3)</h2>
<table class="t">
<tr><th style="width:210px">Partner type</th><th>Why they fit</th></tr>
<tr><td class="b">Meta-ads and digital agencies</td><td>Their clients already pay for leads. When leads go cold, the ads get the blame. SEEAKK protects their results.</td></tr>
<tr><td class="b">Lead generation agencies</td><td>They hand over leads every day and can use SEEAKK themselves.</td></tr>
<tr><td class="b">Business consultants, sales trainers</td><td>They tell owners to “follow up better”. SEEAKK turns their advice into a daily system.</td></tr>
<tr><td class="b">CA and accounting firms</td><td>Trusted by owners, and they see which businesses are growing.</td></tr>
<tr><td class="b">Business associations, networking groups</td><td>One talk reaches 30 to 100 owners at once.</td></tr>
</table>
<div class="g2" style="margin-top:10px">
  <div class="card"><h3>What partners get</h3>{ul(['A reward for every paying customer they introduce (for example, a share of the first year’s payments; you decide)', 'Happier clients, because their leads get followed up', 'Priority demo slots and a monthly update on their introductions'])}</div>
  <div class="card"><h3>Partner targets</h3>{ul(['January: 20 contacted, 3 meetings', 'February: 3 partners sending introductions', 'March: 5 active · April–May: 8 · June: 10', 'Partner kit: profile PDF, 3 demo videos, message S2'])}</div>
</div>
<div class="dark" style="margin-top:12px;padding:14px 18px"><div style="font:700 11px B;letter-spacing:.2em;color:#9ed27e;text-transform:uppercase">The Founding Customer offer · first 25 paying companies</div>
<p style="color:#e5e8e2;margin-top:5px">Ideas, you decide: setup and onboarding done with their team · a direct WhatsApp line to you · the founding price held for 12 months · early access to new features as they launch · their feedback shapes the product. <b style="color:#fff">Offer it in private conversations only. Never post a price.</b></p></div>
''', 'Referrals and partners', 'referrals', 'tight'))

# 9 video playbook
P.append(page(f'''
<div class="kick">Instagram and video playbook</div>
<h1 style="margin-top:6px">A post a day, <b>one idea per video.</b></h1>
<table class="t" style="margin-top:12px">
<tr><th>Format</th><th>What it is</th><th style="width:118px">How often</th></tr>
<tr><td class="b">Animated explainer reel</td><td>Motion-graphics reel with a Malayalam voice, made for you here (like Reels 006–012).</td><td>2 a week (Mon, Fri)</td></tr>
<tr><td class="b">Live software demo</td><td>You on camera plus the real SEEAKK screen, one feature in 60 to 75 seconds.</td><td>3 a week (Tue, Thu, Sat)</td></tr>
<tr><td class="b">Talking tip</td><td>You to camera, a sales tip with no product pitch. Builds trust.</td><td>1 a week (Wed)</td></tr>
<tr><td class="b">Carousel</td><td>A checklist or comparison people save and share.</td><td>1 a week (Wed)</td></tr>
<tr><td class="b">Instagram Live</td><td>20 minutes: a live demo with sample data and Q&amp;A.</td><td>Thu 7:30 pm</td></tr>
<tr><td class="b">Stories</td><td>3–5 frames: a poll, behind the scenes, the post of the day, a “DM DEMO” frame.</td><td>Every day</td></tr>
<tr><td class="b">Customer story</td><td>A real customer in their own words, with written permission.</td><td>From Feb–Mar</td></tr>
</table>
<h2>How to shoot a live software demo video</h2>
<div class="g2">
  <div class="card"><h3>The kit</h3>{ul(['Phone on a tripod at eye level, a clip-on mic, light from a window', 'Screen recording of the laptop at 1080p', 'The demo account with sample names and numbers only', 'Edit in 9:16: your face on top, the screen below; captions with the key words; zoom in on every click'])}</div>
  <div class="card"><h3>The 4 parts</h3>
  <table class="t" style="margin-top:5px"><tr><td class="b" style="width:70px;white-space:nowrap">0–3 s</td><td><b>Hook:</b> the problem in one line, to camera.</td></tr>
  <tr><td class="b" style="white-space:nowrap">3–40 s</td><td><b>Show:</b> one feature on the real screen.</td></tr>
  <tr><td class="b" style="white-space:nowrap">40–55 s</td><td><b>Result:</b> what the manager or salesperson gets.</td></tr>
  <tr><td class="b" style="white-space:nowrap">55–60 s</td><td><b>Ask:</b> “DM DEMO”.</td></tr></table></div>
</div>
<div class="g2" style="margin-top:10px">
  <div class="card"><h3>Hooks that stop the scroll</h3>
  <div class="ml" style="font-size:12px;line-height:1.5;margin-top:4px;color:#1f3b12">
  “നിങ്ങളുടെ salesperson ഇന്നലെ എത്ര follow-up മറന്നു?”<br>“Meta-യിൽ നിന്ന് lead വന്നിട്ട് ആദ്യ call എത്ര മിനിറ്റിൽ?”<br>“ഈ ഒരു screen നോക്കിയാൽ ആര് track-ൽ ആണെന്ന് അറിയാം.”<br>“Month end-ൽ target ഓർത്തിട്ട് കാര്യമില്ല.”<br>“Lead lost ആയാൽ ‘price’ എന്ന് മാത്രം എഴുതല്ലേ.”</div></div>
  <div class="card"><h3>Rules for every video</h3>{ul(['Show only features that are <b>live for customers today</b>', 'Sample data only; label example numbers “Illustrative”', 'One call to action: DM “DEMO”', 'No price, no guarantees, no WhatsApp logo (say it in words)', 'Supportive words: “plan”, “support”, never “force”'])}</div>
</div>
<h2>One video, six places</h2>
<div class="flow"><span>Instagram reel</span><em>→</em><span>Story with “DM DEMO”</span><em>→</em><span>WhatsApp status (whole team)</span><em>→</em><span>LinkedIn (you)</span><em>→</em><span>YouTube Shorts</span><em>→</em><span>Send to leads who asked about it</span></div>
<div class="soft" style="margin-top:10px"><p><b>When someone DMs “DEMO”:</b> reply within 1 hour with S10 → ask business type and team size → offer two slots → add them to SEEAKK with source “Instagram” → confirm with S5.</p></div>
''', 'Video playbook', 'video', 'tight'))

# 10 content calendar
posts = []
for w in W:
    for d in w['days']:
        posts.append((d[0], d[1], d[4]))
half = (len(posts) + 1) // 2


def crow(p):
    n, dw, txt = p
    return f'<tr><td class="b" style="width:56px;white-space:nowrap">{dw[:3].title()} {n}</td><td>{txt}</td></tr>'


P.append(page(f'''
<div class="kick">January content calendar</div>
<h1 style="margin-top:6px">Every post for Month 1, <b>planned.</b></h1>
<p style="margin-top:6px">A = animated reel (made here) · L = live software demo (you) · T = talking tip · C = carousel. Record L1–L6 on 3 Jan, L7–L10 on 10 Jan, L11–L12 and 2 spares on 24 Jan.</p>
<div class="g2" style="margin-top:10px;align-items:start">
  <table class="t" style="font-size:11.2px"><tr><th colspan="2">1 – {posts[half-1][0]} January</th></tr>{''.join(crow(p) for p in posts[:half])}</table>
  <table class="t" style="font-size:11.2px"><tr><th colspan="2">{posts[half][0]} – 31 January</th></tr>{''.join(crow(p) for p in posts[half:])}</table>
</div>
<p class="note" style="margin-top:8px">Animated reels use ElevenLabs voice credits: one fits before the monthly renewal on 10 January, then two a week. L10 and L11 show the AI assistant and customer chats: post them only if those features are live for customers by then; otherwise swap in a tip.</p>
''', 'Content calendar', 'calendar'))

# 11 meta ads
P.append(page(f'''
<div class="kick">Meta ads · from March</div>
<h1 style="margin-top:6px">Ads that feed SEEAKK, <b>paid from revenue.</b></h1>
<div class="g2" style="margin-top:12px">
  <div class="card"><h3>Start when all four are true</h3>{ul(['At least 5 paying customers', 'At least 1 in 3 demos starts a pilot', '10+ videos with good saves, shares or DMs', 'The ad money comes from revenue, not loans'])}</div>
  <div class="card"><h3>The setup</h3>{ul(['Meta lead ads with an instant form (higher-intent version)', 'Leads flow into SEEAKK automatically, get an owner and a first follow-up', 'Sales calls within 15 minutes, in working hours', 'Your ads are proof of your own product'])}</div>
</div>
<div class="card" style="margin-top:10px"><h3>The ad journey</h3><div class="flow" style="margin-top:7px"><span>Video ad</span><em>→</em><span>Instant form (3 questions)</span><em>→</em><span>SEEAKK: lead + owner</span><em>→</em><span>Call in 15 min</span><em>→</em><span>20-minute demo</span><em>→</em><span>Pilot</span></div>
<p style="margin-top:8px"><b>Form questions:</b> What is your business? · How many people handle enquiries? (1–2 · 3–10 · 11–30 · 30+) · Best time to call. Leads with 1–2 people get content and a call later, not a demo slot.</p></div>
<div class="g2" style="margin-top:10px">
  <div class="card"><h3>The first test (March)</h3>{ul(['1 campaign, 2 audiences, 3 ads each, equal budget, 7 days', 'Audience A: business owners and managers where you sell, with interests such as small business, entrepreneurship and sales', 'Audience B: your 2 best industries (for example real estate, education consulting)', 'Ads: your 3 best organic videos', 'Later: retarget people who watched half of a reel or engaged with your profile'])}</div>
  <div class="card"><h3>Budget by month</h3>
  <table class="t" style="margin-top:5px"><tr><td class="b">March</td><td class="n">₹15,000–20,000 (test)</td></tr><tr><td class="b">April</td><td class="n">₹30,000–40,000</td></tr><tr><td class="b">May</td><td class="n">₹50,000–60,000</td></tr><tr><td class="b">June</td><td class="n">₹60,000–80,000</td></tr></table>
  <p class="note" style="margin-top:5px">Raise the budget only if the payback rule holds: one paying customer must cost less than 3 months of their payments.</p></div>
</div>
<h2>Check every Monday, decide with these rules</h2>
<table class="t">
<tr><th>Number to check</th><th>Rule</th></tr>
<tr><td class="b">Cost per lead</td><td>Don’t judge a new ad before 3 days. Stop an ad that spends 3× your target cost per lead without a booked demo.</td></tr>
<tr><td class="b">Leads called within 15 minutes</td><td>Must be above 90%. If not, fix the calling before buying more leads.</td></tr>
<tr><td class="b">Cost per booked demo</td><td>Move money to the ads that bring demos, not just cheap leads.</td></tr>
<tr><td class="b">Demo show-up rate</td><td>Below 70%? Confirm with S5 and remind 1 hour before.</td></tr>
<tr><td class="b">Cost per paying customer</td><td>The payback rule. Raise budgets by 20–30% at a time, every 3–4 days.</td></tr>
</table>
<p class="note" style="margin-top:8px">The budgets are suggestions to plan cash, not predictions of results. Your real costs come from the March test.</p>
''', 'Meta ads plan', 'ads'))

# day-by-day intro page (the flow is paginated in the browser)
DAYFLOW = '<div id="flow" data-head="Month 1 · Day by day">' + ''.join(flow) + '</div>'
P.append(page(f'''
<div class="kick">Month 1 · Day by day</div>
<h1 style="margin-top:6px">Every day of January, <b>with its duty and its target.</b></h1>
<p style="margin-top:8px">Each day shows who does what (<span class="o you">YOU</span><span class="o sales">SALES</span><span class="o content">CONTENT</span><span class="o all">ALL</span>), the post of the day and the day’s targets. Tick “Done” at 6 pm. If you start later than 1 January, follow the day numbers, not the dates.</p>
<div class="g3" style="grid-template-columns:repeat(5,1fr);margin-top:14px">
  <div class="dark" style="padding:12px;text-align:center"><div style="font:700 26px G;color:#9ed27e">120</div><div style="font:700 10px B;letter-spacing:.1em;text-transform:uppercase">leads</div></div>
  <div class="soft" style="text-align:center"><div style="font:700 26px G">424</div><div style="font:700 10px B;letter-spacing:.1em;text-transform:uppercase;color:var(--mu)">conversations</div></div>
  <div class="soft" style="text-align:center"><div style="font:700 26px G">30</div><div style="font:700 10px B;letter-spacing:.1em;text-transform:uppercase;color:var(--mu)">demos</div></div>
  <div class="soft" style="text-align:center"><div style="font:700 26px G">10</div><div style="font:700 10px B;letter-spacing:.1em;text-transform:uppercase;color:var(--mu)">pilots</div></div>
  <div class="soft" style="text-align:center"><div style="font:700 26px G">2</div><div style="font:700 10px B;letter-spacing:.1em;text-transform:uppercase;color:var(--mu)">paying</div></div>
</div>
<h2>How to read the targets</h2>
<table class="t">
<tr><th style="width:120px">Target</th><th>Counts when</th></tr>
<tr><td class="b">Leads</td><td>A business owner or manager who was introduced to you or asked about SEEAKK, and is in SEEAKK with a name and number.</td></tr>
<tr><td class="b">Talks</td><td>A real conversation with a person (a call or a WhatsApp chat with replies). Unanswered messages don’t count.</td></tr>
<tr><td class="b">Demos</td><td>A 20-minute demo that actually happened, online or in person.</td></tr>
<tr><td class="b">Pilots</td><td>A qualified team that had its Day-0 setup call.</td></tr>
<tr><td class="b">Paying</td><td>A company that has paid.</td></tr>
</table>
<h2>The four weeks</h2>
<table class="t">
<tr><th>Week</th><th>Focus</th><th class="n">Leads</th><th class="n">Demos</th><th class="n">Pilots</th><th class="n">Paying</th></tr>
<tr><td class="b">0 · 1–3 Jan</td><td>Set up: lists, sales kit, first videos</td><td class="n">–</td><td class="n">–</td><td class="n">–</td><td class="n">–</td></tr>
<tr><td class="b">1 · 4–10 Jan</td><td>Referral launch</td><td class="n">40</td><td class="n">7</td><td class="n">1</td><td class="n">–</td></tr>
<tr><td class="b">2 · 11–17 Jan</td><td>Demo week, first Instagram Live</td><td class="n">30</td><td class="n">8</td><td class="n">3</td><td class="n">–</td></tr>
<tr><td class="b">3 · 18–24 Jan</td><td>Pilots and partners</td><td class="n">30</td><td class="n">8</td><td class="n">3</td><td class="n">–</td></tr>
<tr><td class="b">4 · 25–31 Jan</td><td>Close and learn</td><td class="n">20</td><td class="n">7</td><td class="n">3</td><td class="n">2</td></tr>
<tr class="tot"><td>Month 1</td><td></td><td class="n">120</td><td class="n">30</td><td class="n">10</td><td class="n">2</td></tr>
</table>
''', 'Month 1 · Day by day', 'daily') + DAYFLOW)

# scripts
SC = [
 ('S1', 'Asking a referrer (on a call, in your own words)',
  'Hi &lt;name&gt;, happy new year! I’ve launched SEEAKK, sales software that gives every lead an owner and a planned follow-up, so a manager can see what the team is really doing. I’m looking for business owners with 3 or more people handling enquiries. Who are 3 people you know who should see this? I’ll send you a short message you can forward.',
  'Hi &lt;name&gt;, Happy New Year! ഞാൻ SEEAKK launch ചെയ്തു. ഓരോ lead-നും ഒരു owner-ഉം, ഓരോ follow-up-നും കൃത്യമായ date-ഉം time-ഉം ഉറപ്പാക്കുന്ന sales software ആണ്. Team ശരിക്കും എന്താണ് ചെയ്യുന്നത് എന്ന് manager-ന് കാണാം. 3-ഓ അതിൽ കൂടുതലോ staff enquiries handle ചെയ്യുന്ന business owners-നെയാണ് ഞാൻ നോക്കുന്നത്. ഇത് കാണേണ്ട 3 പേരെ പറഞ്ഞു തരാമോ? Forward ചെയ്യാൻ ഒരു ചെറിയ message ഞാൻ അയക്കാം.'),
 ('S2', 'A message the referrer forwards',
  'Introducing &lt;your name&gt; from SEEAKK. SEEAKK is a sales execution platform with CRM built in: every lead gets an owner, every follow-up is planned, and you see your team’s performance at a glance. Worth a 20-minute demo. WhatsApp: +91 62381 01415',
  'SEEAKK-ലെ &lt;your name&gt;-നെ പരിചയപ്പെടുത്തുന്നു. SEEAKK ഒരു sales execution platform ആണ്, CRM ഉൾപ്പെടെ. ഓരോ lead-നും owner, ഓരോ follow-up-ഉം plan ചെയ്തത്, team-ന്റെ performance ഒറ്റ നോട്ടത്തിൽ. 20 മിനിറ്റ് demo കാണാൻ WhatsApp ചെയ്യൂ: +91 62381 01415'),
 ('S3', 'Warm list: someone you know',
  'Hi &lt;name&gt;, how is business? I’ve started SEEAKK, software that helps sales teams plan their follow-ups and complete them on time. Your team handles a lot of enquiries, so I’d love to show you in 20 minutes and hear what you think. Is tomorrow 11 am or 4 pm better?',
  'Hi &lt;name&gt;, business എങ്ങനെ പോകുന്നു? ഞാൻ SEEAKK എന്നൊരു software തുടങ്ങി. Sales team-ന് follow-ups plan ചെയ്യാനും സമയത്ത് ചെയ്തു തീർക്കാനും സഹായിക്കുന്നതാണ്. നിങ്ങളുടെ team-ന് ഒരുപാട് enquiries വരുന്നതല്ലേ, 20 മിനിറ്റിൽ ഒന്ന് കാണിച്ചു തരാം, അഭിപ്രായം പറയണം. നാളെ 11 മണിക്കോ 4 മണിക്കോ?'),
 ('S4', 'First call to a new lead (within 15 minutes)',
  'Hi &lt;name&gt;, this is &lt;you&gt; from SEEAKK. &lt;Referrer&gt; told me you run a sales team. Two quick questions: how many people handle your enquiries, and how do you track their follow-ups today? … That is exactly what SEEAKK is built for. Can I show you in 20 minutes: today at 4 pm or tomorrow at 11 am?',
  'Hi &lt;name&gt;, SEEAKK-ൽ നിന്ന് &lt;you&gt; ആണ്. &lt;Referrer&gt; പറഞ്ഞു നിങ്ങൾക്ക് ഒരു sales team ഉണ്ടെന്ന്. രണ്ട് ചെറിയ ചോദ്യം: എത്ര പേരാണ് enquiries handle ചെയ്യുന്നത്? ഇപ്പോൾ അവരുടെ follow-ups എങ്ങനെയാണ് track ചെയ്യുന്നത്? … ഇതിനു വേണ്ടി ഉണ്ടാക്കിയതാണ് SEEAKK. 20 മിനിറ്റിൽ കാണിച്ചു തരാം: ഇന്ന് 4 മണിക്കോ നാളെ 11 മണിക്കോ?'),
 ('S5', 'Demo confirmation (send again 1 hour before)',
  'Confirmed: SEEAKK demo on &lt;day&gt; at &lt;time&gt;, 20 minutes, Google Meet: &lt;link&gt;. Please bring your sales head if you can. See you then!',
  'Confirm ചെയ്തു: SEEAKK demo, &lt;day&gt; &lt;time&gt;, 20 മിനിറ്റ്, Google Meet: &lt;link&gt;. പറ്റുമെങ്കിൽ sales head-നെയും കൂട്ടണേ. കാണാം!'),
 ('S6', 'After the demo (within 1 hour)',
  'Thanks for your time today, &lt;name&gt;. What we saw: &lt;their problem&gt; → &lt;SEEAKK feature&gt;. Next step: a guided 30-day pilot for your team (for qualified teams, terms apply). We set it up together in one call. Shall I block &lt;day, time&gt;?',
  'ഇന്നത്തെ സമയത്തിന് നന്ദി, &lt;name&gt;. നമ്മൾ കണ്ടത്: &lt;their problem&gt; → &lt;SEEAKK feature&gt;. അടുത്ത step: നിങ്ങളുടെ team-ന് ഒരു guided 30-day pilot (qualified teams-ന്, terms apply). Setup ഒറ്റ call-ൽ നമ്മൾ ഒരുമിച്ച് ചെയ്യും. &lt;day, time&gt; block ചെയ്യട്ടെ?'),
 ('S7', 'No reply (2 days later; at most 2 follow-ups)',
  'Hi &lt;name&gt;, just checking in. Shall we keep 20 minutes for the SEEAKK demo this week? Reply 1 for Thursday or 2 for Friday.',
  'Hi &lt;name&gt;, ഒന്ന് ഓർമ്മിപ്പിക്കാൻ. ഈ ആഴ്ച SEEAKK demo-ക്ക് 20 മിനിറ്റ് മാറ്റി വെക്കട്ടെ? വ്യാഴാഴ്ചക്ക് 1, വെള്ളിയാഴ്ചക്ക് 2 എന്ന് reply ചെയ്താൽ മതി.'),
 ('S8', 'Partner pitch (agencies, consultants)',
  'Your clients pay for leads. Many of those leads go cold because nobody follows up in time, and then the ads get the blame. SEEAKK gives every lead an owner and a planned follow-up, and Meta leads come in automatically. Let’s partner: you introduce clients, we set them up, and you earn &lt;partner reward&gt; for every paying customer.',
  'നിങ്ങളുടെ clients leads-ന് വേണ്ടി പണം മുടക്കുന്നുണ്ട്. പക്ഷേ സമയത്ത് follow-up ഇല്ലാത്തതു കൊണ്ട് പല leads-ഉം cold ആകും, കുറ്റം ads-ന് ആകും. SEEAKK ഓരോ lead-നും owner-ഉം planned follow-up-ഉം നൽകുന്നു; Meta leads automatic ആയി വരും. നമുക്ക് partner ആകാം: നിങ്ങൾ clients-നെ introduce ചെയ്യൂ, setup ഞങ്ങൾ ചെയ്യാം, ഓരോ paying customer-നും &lt;partner reward&gt;.'),
 ('S9', 'Asking a happy pilot or customer for introductions',
  'Glad SEEAKK is helping your team, &lt;name&gt;. Who are 2 business owners you know whose teams handle a lot of enquiries? I’ll take good care of them.',
  'SEEAKK നിങ്ങളുടെ team-ന് ഉപകാരപ്പെടുന്നതിൽ സന്തോഷം, &lt;name&gt;. ഒരുപാട് enquiries handle ചെയ്യുന്ന team ഉള്ള, നിങ്ങൾക്ക് അറിയാവുന്ന 2 business owners ആരൊക്കെയാണ്? ഞാൻ നന്നായി നോക്കിക്കോളാം.'),
 ('S10', 'Reply to “DEMO” on Instagram (within 1 hour)',
  'Thanks for your message! Two quick questions so we show you the right things: 1) What is your business? 2) How many people handle your enquiries? Then pick a time: today at 4 pm or tomorrow at 11 am?',
  'Message-ന് നന്ദി! ശരിയായ കാര്യങ്ങൾ കാണിക്കാൻ രണ്ട് ചോദ്യം: 1) നിങ്ങളുടെ business എന്താണ്? 2) എത്ര പേരാണ് enquiries handle ചെയ്യുന്നത്? എന്നിട്ട് ഒരു സമയം പറയൂ: ഇന്ന് 4 മണിക്കോ നാളെ 11 മണിക്കോ?'),
]
sc_html = ''.join(f'<div class="sc"><h3><span class="gr">{k}</span> · {t}</h3><div class="en">{en}</div><div class="ml">{ml}</div></div>' for k, t, en, ml in SC)
SCFLOW = ('<div id="flow2" data-head="Scripts">'
          '<div><div class="kick">Scripts</div><h1 style="margin:6px 0 6px">Ready-to-send messages, <b>English and Malayalam.</b></h1>'
          '<p style="margin-bottom:10px">Save them as WhatsApp quick replies. Change the words to sound like you; keep the structure: one question, two time options.</p></div>'
          + sc_html + '</div>')

# tracking page
TRK = page(f'''
<div class="kick">Tracking</div>
<h1 style="margin-top:6px">Measure daily, <b>review weekly.</b></h1>
<p style="margin-top:6px">Set leads and calls targets for each person in SEEAKK’s target management and check them in the 9:30 huddle. Use these sheets for the rest. Print one per week.</p>
<h2>Daily scorecard</h2>
<table class="t f"><tr><th>Role</th><th>Number</th><th class="n">Target</th><th>Mon</th><th>Tue</th><th>Wed</th><th>Thu</th><th>Fri</th><th>Sat</th></tr>
<tr><td class="b">You</td><td>Demos done</td><td class="n">2</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="b">You</td><td>Referrer or partner touches</td><td class="n">3</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="b">Sales</td><td>Real conversations</td><td class="n">20</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="b">Sales</td><td>Demos booked</td><td class="n">2</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="b">Sales</td><td>New leads called within 15 min</td><td class="n">all</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="b">Sales</td><td>Pending follow-ups at 6 pm</td><td class="n">0</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="b">Content</td><td>Post live / stories</td><td class="n">1 / 3–5</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="b">Content</td><td>DMs answered within 1 hour</td><td class="n">all</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
<h2>Weekly review · Saturday, 30 minutes</h2>
<table class="t f"><tr><th>Number</th><th class="n">Target</th><th class="n">Actual</th><th>Number</th><th class="n">Target</th><th class="n">Actual</th></tr>
<tr><td>Leads: referral / warm / direct</td><td></td><td></td><td>Demos done</td><td></td><td></td></tr>
<tr><td>Leads: Instagram / partner / ads</td><td></td><td></td><td>Show-up rate (done ÷ booked)</td><td></td><td></td></tr>
<tr><td>Real conversations</td><td></td><td></td><td>Pilots started</td><td></td><td></td></tr>
<tr><td>Demos booked</td><td></td><td></td><td>Paying customers</td><td></td><td></td></tr>
<tr><td>Lost leads + top reason</td><td></td><td></td><td>Introductions received</td><td></td><td></td></tr>
</table>
<div class="g3" style="margin-top:10px"><div class="card"><h3>What worked?</h3><div style="height:26px"></div></div><div class="card"><h3>What didn’t?</h3><div style="height:26px"></div></div><div class="card"><h3>One change for next week</h3><div style="height:26px"></div></div></div>
<h2>6-month scoreboard</h2>
<table class="t f"><tr><th>Month</th><th class="n">Leads T / A</th><th class="n">Demos T / A</th><th class="n">Pilots T / A</th><th class="n">Paying T / A</th><th class="n">Total paying</th></tr>
{''.join(f'<tr><td class="b">{m}</td><td class="n">{l:,} / ____</td><td class="n">{d} / ____</td><td class="n">{p} / ____</td><td class="n">{n} / ____</td><td class="n">{c} / ____</td></tr>' for m, t, l, d, p, n, c in MROWS)}
</table>
''', 'Tracking', 'tracking', 'tight')

body = ''.join(P) + SCFLOW + TRK

JS = r"""
<script>
function mkPage(head){const pg=document.createElement('div');pg.className='pg';
 pg.innerHTML=`<div class="hk">${head}</div><img class="logo" src="logo.png"><div class="in"></div><div class="ft"><span>__FOOT__</span><span>Internal · planning targets, not forecasts &nbsp;·&nbsp; <i class="pn"></i></span></div>`;return pg;}
function paginate(id,sec){const flow=document.getElementById(id);const head=flow.dataset.head;const blocks=[...flow.children];
 let pg=mkPage(head);if(sec)pg.dataset.sec=sec;flow.before(pg);let inn=pg.querySelector('.in');
 for(let i=0;i<blocks.length;i++){const b=blocks[i];inn.appendChild(b);
  if(inn.scrollHeight>inn.clientHeight+1){inn.removeChild(b);const prev=inn.lastElementChild;
   const np=mkPage(head);pg.after(np);pg=np;const ni=pg.querySelector('.in');
   if(prev&&prev.classList.contains('wk')){ni.appendChild(prev);} ni.appendChild(b);inn=ni;}}
 flow.remove();}
window.LAYOUT=async()=>{await document.fonts.ready;
 // the day-by-day flow continues after its intro page
 const fl=document.getElementById('flow');const intro=fl.previousElementSibling;intro.after(fl);
 paginate('flow',null);paginate('flow2','scripts');
 const pages=[...document.querySelectorAll('.pg')];pages.forEach((p,i)=>{const n=p.querySelector('.pn');if(n)n.textContent=String(i+1).padStart(2,'0');});
 const T=[['overview','The plan on one page'],['target','The 6-month target, worked backwards'],['months','Month-by-month plan'],['team','Your team and the daily rhythm'],['sales','The sales process and objections'],['referrals','Referrals, partners and the Founding Customer offer'],['video','Instagram and video playbook'],['calendar','January content calendar'],['ads','Meta ads plan (from March)'],['daily','Month 1, day by day'],['scripts','Scripts in English and Malayalam'],['tracking','Tracking sheets']];
 document.getElementById('toc').innerHTML=T.map(([k,t])=>{const i=pages.findIndex(p=>p.dataset.sec===k);return `<a>${t}</a><span>${String(i+1).padStart(2,'0')}</span>`}).join('');
 const over=pages.map((p,i)=>{const n=p.querySelector('.in');return n&&n.scrollHeight>n.clientHeight+1?(i+1)+":"+(n.scrollHeight-n.clientHeight):0}).filter(Boolean);
 return {pages:pages.length,over};};
</script>
""".replace('__FOOT__', FOOT)

open('plan.html', 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>SEEAKK 6-month sales and marketing plan</title><style>{CSS}</style></head><body>{body}{JS}</body></html>')
print('plan.html written; month 1 totals', month)
