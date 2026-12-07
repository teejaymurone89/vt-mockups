from rep import *
import prof,biz,ops
G=lambda **k:k
BUS=[('Owner dashboard','layout-dashboard','KPI tiles and trends for the whole business.','Revenue $414.6k',True),
 ('Revenue trend and forecast','chart-line','Billed revenue by month and the next four months.','Next 3 months $375.6k',False),
 ('Recurring revenue','repeat','MRR, ARR, renewals in 30, 60 and 90 days, churn.','MRR $23.8k',False),
 ('Customer profitability and concentration','users','Who carries the business. Top 10 share.','Top 10 are 59.5%',False),
 ('Cash and AR','wallet','Aging, DSO, collected and unbilled completed work.','AR $186.4k',True),
 ('Backlog, sold not done','layers','Accepted work still to do and bill.','$212.3k, 46 jobs',False),
 ('Sales pipeline forecast','target','Weighted quotes and opportunities, win rate.','Weighted $109.8k',False),
 ('Revenue and gross profit per tech','user-round','What each tech brings in after labor and parts.','Profit $49.62/hr',False),
 ('Technician performance and profitability','medal','Profit per tech, and hours per job against the company average.','1 tech over target',False),
 ('Labor and overtime cost','percent','Labor and overtime as a share of revenue.','35.8% of revenue',False),
 ('Customer retention and lost accounts','user-check','Who stayed, who left, who is at risk.','92.4% kept',False)]
OPS=[('Time and people','Hours, travel and time changes.',[('Timesheets','clock','Hours by person, approvals, edit requests, miles.','4,037.75 hrs',True),('Tech utilization','gauge','Available, booked, worked and billable hours.','Worked 75.3%',False),('Timesheet exceptions','triangle-alert','Missed clock-outs, gaps, long days.','17 open',False),('Travel time and miles','route','Drive hours and GPS miles by tech.','7,191.7 mi',False),('Time edits audit','history','Who changed time entries and why.','38 edits',False)]),
 ('Jobs and tickets','How fast and how well work gets done.',[('Open tickets by age','hourglass','Open tickets in 0 to 7, 8 to 14, 15 to 30, 31+ days.','85 open, 9 over 30 d',False),('First-time fix rate and callbacks','wrench','How often the first visit fixes it.','86.4%',False)]),
 ('Inspections and compliance','What is due and what is wrong.',[('Inspections due and overdue','clipboard-check','Inspection plans in window or past due, by site.','11 overdue',False),('Open inspection deficiencies','file-warning','Problems found that are not fixed yet.','63 open',False)])]
def t1(t,i,d,mt,fav,sm=False):
    a,b=(mt.split(' ',1)+[''])[:2] if False else (mt,'')
    return (f'<div class="rt1{" sm" if sm else ""}"><div class="tp"><span class="ti2">{ic(i,21)}</span><div class="tt">{t}</div><span class="st{" on" if fav else ""}">{ic("star",18)}</span></div>'
            f'<div class="td">{d}</div><div class="mt">{ic("chart-no-axes-column",15)}<b>{mt}</b></div></div>')
def home(pad=False,dark=False,pop=False):
    p=''
    if pop:
        pre=[('Today',''),('Last 7 days',''),('Last 4 weeks',''),('Last 3 months','Sep 7 to Dec 6'),('This month',''),('Last month',''),('This quarter',''),('Year to date',''),('Last year','')]
        pl=''.join(f'<div class="pi{" on" if n=="Last 3 months" else ""}"><span>{n}</span><small>{s}</small></div>' for n,s in pre)
        d=['27','28','29','30','1','2','3','4','5','6','7','8','9','10','11','12','13','14','15','16','17','18','19','20','21','22','23','24','25','26']
        cal='<div class="cal">'+''.join(f'<b>{x}</b>' for x in 'SMTWTFS')+''.join(f'<span class="o">{x}</span>' for x in ['29','30','1','2','3','4','5'])
        cal+=''.join(f'<span class="{"ed" if x==7 else "in"}">{x}</span>' for x in range(6,13) ) if False else ''
        days=[('o',x) for x in (29,30)]+[('',x) for x in range(1,32)]
        cal='<div class="cal">'+''.join(f'<b>{x}</b>' for x in 'SMTWTFS')
        # December 2026 starts Tuesday: Sun Nov 29, Mon Nov 30
        cells=[('o',29),('o',30)]+[('ed' if x==1 else 'in' if x<6 else 'ed' if x==6 else '',x) for x in range(1,32)]
        cal+=''.join(f'<span class="{c}">{x}</span>' for c,x in cells[:35])+'</div>'
        p=(f'<div class="pop" style="right:0;top:48px;width:560px;display:flex;gap:14px;padding:10px"><div style="width:200px">{pl}</div><div style="padding:6px 6px 6px 0"><div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:8px"><b style="font-size:14px">December 2026</b><span class="muted" style="font-size:12.5px">Sep 7 to Dec 6</span></div>{cal}'
           f'<div style="display:flex;gap:8px;margin-top:12px"><span class="inp" style="min-width:0;flex:1">Sep 7, 2026</span><span class="inp" style="min-width:0;flex:1">Dec 6, 2026</span></div><div style="display:flex;justify-content:flex-end;gap:8px;margin-top:12px">{btn("Cancel",sm=True)}{btn("Apply","check","pri",sm=True)}</div></div></div>')
    top=(f'<div class="ph"><div class="grow"><h1>Reports</h1><div class="sub">Pick a report. Dates you choose here carry into every report.</div></div>'
         f'<div class="tools2">{badge()}<div style="position:relative">{daterange()}{p}</div>{btn("Schedule email","mail")}</div></div>')
    fav=[('Owner dashboard','layout-dashboard','Revenue $414.6k'),('Profitability','scale','Margin 39.0%'),('Cash and AR','wallet','AR $186.4k'),('Timesheets','clock','4,037.75 hrs')]
    fv='<div class="grp" style="margin-top:6px"><div class="gh"><h2>Favorites</h2><span>Starred reports. Tap the star on any report to add it.</span></div><div class="rtiles fav">'+''.join(f'<div class="rt1 sm"><div class="tp"><span class="ti2">{ic(i,21)}</span><div class="tt">{t}</div><span class="st on">{ic("star",18)}</span></div><div class="mt" style="border:0;padding-top:0">{ic("chart-no-axes-column",15)}<b>{m}</b></div></div>' for t,i,m in fav)+'</div></div>'
    flag=(f'<div class="flag"><div><span class="fi">{ic("scale",26)}</span><h2>Profitability</h2><p>Where the company makes its money. Revenue, labor, parts and gross profit by system type and by work type, with rate checks, upsell results and a commission planner.</p>'
          f'<div class="mini2"><div><b>$161,800</b><span>Gross profit</span></div><div><b>39.0%</b><span>Gross margin</span></div><div><b>3 tiers</b><span>Rates too low</span></div></div></div>'
          f'<div class="views">'+''.join(f'<div class="vw">{ic(i,19)}<div class="gw"><b>{t}</b><span>{d}</span></div>{ic("chevron-right",17,"muted")}</div>' for t,i,d in [('Overview','chart-column','System type, work type, heat map and ranked list'),('Service rate check','gauge','Effective billed $/hr against true cost'),('Upsell','trending-up','Revenue, margin and win rate by tech and salesperson'),('Commission planner','coins','What each sale can afford to pay')])+'</div></div>')
    bs=f'<div class="grp"><div class="gh"><h2>Business</h2><span>Owner-level reports. Admin and Manager only.</span></div><div class="rtiles">'+''.join(t1(*x) for x in BUS)+'</div></div>'
    os=''
    for g,d,items in OPS:
        os+=f'<div class="grp"><div class="gh"><h2>{g}</h2><span>{d}</span></div><div class="rtiles">'+''.join(t1(*x) for x in items)+'</div></div>'
    return page(top+fv+flag+bs+os,pad,dark)
def modal():
    h=cashar_page()
    ov=(f'<div class="ovl"></div><div class="mdl"><div class="mh"><h3>Schedule email</h3><span class="btn ib ghost" aria-label="Close">{ic("x",18)}</span></div><div class="mb">'
        f'<div class="fg"><label>Report</label><span class="pick" style="width:100%">Cash and AR{ic("chevron-down",16)}</span></div>'
        f'<div class="fg"><label>Send to</label><div class="rcp"><span class="ch2">Alex Morgan{ic("x",13)}</span><span class="ch2">Casey Brooks{ic("x",13)}</span><span class="ch2">Riley Chen{ic("x",13)}</span><span class="ph3">Add a company user</span></div></div>'
        f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px"><div class="fg"><label>How often</label><span class="seg"><span>Daily</span><span class="on">Weekly</span><span>Monthly</span></span></div><div class="fg"><label>Time</label><span class="pick" style="width:100%">7:00 AM{ic("chevron-down",16)}</span></div></div>'
        f'<div class="fg"><label>Day of the week</label><div class="daygrid"><span class="on">Mon</span><span>Tue</span><span>Wed</span><span>Thu</span><span>Fri</span><span>Sat</span><span>Sun</span></div></div>'
        f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px"><div class="fg"><label>Dates in each email</label><span class="pick" style="width:100%">Last 4 weeks{ic("chevron-down",16)}</span></div><div class="fg"><label>Attach</label><span class="seg"><span>CSV</span><span>PDF</span><span class="on">CSV and PDF</span></span></div></div>'
        f'<div class="banner" style="margin:0">{ic("calendar-clock",18)}<span>Next email: Monday, Dec 7, 2026 at 7:00 AM.</span></div>'
        f'</div><div class="mf">{btn("Cancel")}{btn("Schedule email","mail","pri")}</div></div>')
    return h.replace('</div></body></html>',ov+'</div></body></html>')
def cashar_page(): return biz.cashar()
