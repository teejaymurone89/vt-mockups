from ui import *
AREAS=[
 ('company','Company and branding','building-2','Your company name, logo, colors and the features you use.'),
 ('users','Users and roles','users','People, roles and what each role can open.'),
 ('sched','Scheduling and time','calendar-clock','Business hours, visit lengths and how hours are shown.'),
 ('billing','Billing and quotes','receipt-text','Labor rates, markup, tax and payment terms.'),
 ('cust','Customers and sites','map-pin','Customer types, site defaults and inspection schedules.'),
 ('integ','Integrations','plug','QuickBooks, Google Maps and importing from other systems.'),
 ('tables','Tables and lists','table-2','Ticket types, priorities, statuses and other pick lists.'),
 ('notif','Notifications','bell','Emails, texts and alerts for your office and customers.'),
 ('acct','My account','user-round','Your profile, password, two-step sign-in and appearance.'),
]
def tiles(pad=False):
    out=''
    for k,t,i,d in AREAS:
        w=' wide' if (pad and k=='acct') else ''
        ext=k=='users'
        out+=(f'<a class="tile{w}"><span class="go{" ext" if ext else ""}">{ic("arrow-up-right" if ext else "chevron-right",20)}</span><div class="ti">{ic(i,24)}</div><div class="tt">{t}</div><div class="td">{d}</div>'
              +(f'<div class="xt">Opens in Admin {ic("arrow-up-right",14)}</div>' if ext else '')+'</a>')
    return f'<div class="tiles">{out}</div>'
def sbox(typed=None,big=True):
    if typed:
        f=f'<div class="fld typed">{typed}<span class="caret"></span></div><span class="clr">{ic("x",14)}</span>'
    else:
        f='<div class="fld">Search all settings</div>'
    return f'<div class="sbox"><span class="si">{ic("search",18)}</span>{f}</div>'

def home(pad=False,dark=False):
    body=(f'<div class="ph"><div class="grow"><h1>Settings</h1><div class="sub">Pick an area. Everything for it is on one page.</div></div></div>'
          f'<div style="max-width:{560 if not pad else 640}px">{sbox()}</div>{tiles(pad)}')
    return page(body,pad,dark)

# ---------- Scheduling and time
def timefmt(pad=False):
    opts=[('Hours and minutes','2:30',0),('Decimal hours','2.50',0),('Hours, minutes and seconds','2:30:00',0),('Tenths or quarter hours','2.5 / 2.50',1),('Total minutes','150 min',0)]
    o=''
    for n,e,s in opts:
        if s:
            o+=(f'<div><div class="opt sel"><span class="rd"></span><span class="on">{n}</span><span class="ex">{e}</span></div>'
                f'<div class="sub-round"><span class="muted">Round display to</span><span class="seg"><span>Tenth hour <small>6 min, 2.5</small></span><span class="on">Quarter hour <small>15 min, 2.50</small></span></span></div></div>')
        else:
            o+=f'<div class="opt"><span class="rd"></span><span class="on">{n}</span><span class="ex">{e}</span></div>'
    prev=(f'<div class="live"><i></i>Live preview</div><div class="prev" style="margin-top:0"><div class="big">Jordan Reyes worked <b>2.50 hrs</b> on T-1042 and clocked in at <b>8:05 AM</b>.</div>'
          '<table><thead><tr><th>Ticket</th><th>Clock in to out</th><th class="r" style="text-align:right">Hours</th></tr></thead><tbody>'
          '<tr><td>T-1042 Panel offline</td><td>8:05 AM to 10:35 AM</td><td class="r">2.50</td></tr>'
          '<tr><td>T-1038 Annual inspection</td><td>11:00 AM to 3:45 PM</td><td class="r">4.75</td></tr>'
          '<tr><td><b>Day total</b></td><td></td><td class="r">7.25</td></tr></tbody></table></div>')
    clock=(f'<div class="lbl">Clock times</div><span class="seg"><span class="on">12-hour <small>8:05 AM</small></span><span>24-hour <small>08:05</small></span></span>')
    card=(f'<section class="card open"><div class="row"><div class="l"><div class="t">Time display format</div><div class="d">How hours are written on timesheets, tickets, invoices and reports.</div></div>'
          f'<div class="r"><span class="chip ok">Quarter hours, 2.50</span>{btn("Close","chevron-up",sm=True)}</div></div>'
          f'<div class="tf"><div><div class="lbl">Show hours as</div><div class="opts">{o}</div></div>'
          f'<div>{clock}<div style="margin-top:26px">{prev}</div></div></div>'
          f'<div class="foot"><span class="n">Display only. Applies to the office and the tech app. Billing rounding is set separately below.</span><div class="bs">{btn("Cancel")}{btn("Save format","check","pri")}</div></div></section>')
    return card
def sched(pad=False,dark=False,ro=False):
    fmt=timefmt(pad) if not ro else row('Time display format','How hours are written on timesheets, tickets, invoices and reports.',f'<span class="chip ok">Quarter hours, 2.50</span>')
    rows=[fmt,
     row('Round time for billing','How worked time is rounded when it is billed. Separate from how time is shown.',picker('Up to the next 15 minutes',250)),
     row('Business hours','When your office is open. Used for after-hours rates and the schedule.',f'<span class="val">Mon to Fri, 7:00 AM to 5:00 PM</span>'+('' if ro else btn("Edit","pencil",sm=True))),
     row('Week starts on','First day shown on timesheets and the schedule.',picker('Monday',170)),
     row('Default visit length','How long a new visit is booked for.',picker('2 hours',170)),
     row('Overtime starts after','Hours per week before time counts as overtime.',picker('40 hours a week',200)),
     row('Minimum billable time','The least you charge for one visit.',picker('1 hour',170)),
     row('Count travel time on timesheets','Add drive time between visits to a tech&#8217;s day.',toggle(True)),
     row('Clock-out reminder','Remind a tech 15 minutes after their last visit ends.',toggle(True)),
     row('Require location to clock in','Techs must share their location when they start the clock.',toggle(False)),
     row('Office activities','The labels staff log time to when not on a ticket. 7 activities.',btn('Open in Tables and lists','chevron-right',sm=True,after=True)),
    ]
    ban=(f'<div class="banner">{ic("lock",18)}<div><b>View only.</b> You are signed in as Office. Admins and Managers can change settings.</div></div>' if ro else '')
    body=header('Scheduling and time','Hours, visits and how time is shown.')+ban+f'<div class="stack{" ro" if ro else ""}">{"".join(rows)}</div>'
    return page(body,pad,dark,user=('SO','Sam Ortiz','Office') if ro else ('AM','Alex Morgan','Admin'))

# ---------- Tables and lists
def pill(p):
    k={'Emergency':'em','High':'hi','Normal':'no','Low':'lo'}[p];return f'<span class="pill {k}">{p}</span>'
def tbl(cols,rows):
    th=''.join(f'<th class="{c[1]}">{c[0]}</th>' for c in cols)
    return f'<table class="t"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table>'
GRIP=ic('grip-vertical',18)
def acts(): return f'<td class="act">{btn("","pencil","ib ghost")}{btn("","archive","ib ghost")}</td>'
def ttypes():
    data=[('Service call','Normal',214,1),('Inspection','Normal',168,1),('Installation','Normal',41,1),('Repair','High',97,1),('Monitoring issue','High',58,1),('Emergency call-out','Emergency',23,1),('Quote visit','Low',36,1),('Warranty return','Normal',0,0)]
    r=''
    for n,p,c,on in data:
        if n=='Repair':
            r+=(f'<tr class="edit"><td class="grip">{GRIP}</td><td><span class="inp focus">Repair or fault<span class="caret"></span></span></td><td>{picker("High",150)}</td><td class="num">{c}</td><td>{toggle(True)}</td>'
                f'<td class="act">{btn("","x","ib ghost")}{btn("","check","ib pri")}</td></tr>')
        else:
            r+=f'<tr class="{"dim" if not on else ""}"><td class="grip">{GRIP}</td><td><b>{n}</b></td><td>{pill(p)}</td><td class="num">{c}</td><td>{toggle(bool(on))}</td>{acts()}</tr>'
    r+=(f'<tr class="add"><td class="grip">{ic("plus",18)}</td><td><span class="inp ph0">New ticket type name</span></td><td>{picker("Normal",150)}</td><td class="num"></td><td></td><td class="act">{btn("Add","plus","sm pri")}</td></tr>')
    cols=[('','grip'),('Name',''),('Default priority',''),('Tickets','num'),('On',''),('','act')]
    return (f'<section class="card tc"><div class="ch"><div><div class="t">Ticket types</div><div class="d">The kinds of work you take on. Drag the handle to change the order in pick lists.</div></div>'
            f'<div>{btn("Add ticket type","plus","pri")}</div></div>{tbl(cols,r)}</section>')
LISTS=[('Priorities','flag',['Emergency','High','Normal','Low'],4),
 ('Ticket statuses','kanban',['New','Scheduled','In progress','Parts needed','On hold','Complete'],7),
 ('Task types','list-todo',['Test panel','Replace battery','Walk-through','Programming'],6),
 ('Work types and roles','hard-hat',['Fire alarm','Sprinkler','Intrusion','Access control','Video'],5),
 ('Inspection checklists','clipboard-check',['NFPA 72 annual','NFPA 25 quarterly','Extinguisher monthly'],8),
 ('Common parts','package',['12V 7Ah battery','Smoke detector','Horn strobe','Door contact'],42),
 ('Kits','boxes',['Panel replacement','Camera install','Door access'],6),
 ('Monitoring stations','radio-tower',['Central Dispatch West','Harbor Monitoring','Backup receiver'],3),
 ('Office activities','briefcase',['Admin','Training','Shop time','Estimating'],7),
 ('Customer types','building',['Commercial','Residential','Government','Education'],6),
 ('Contact roles','contact',['Owner','Facility manager','After-hours contact','Accounts payable'],5),
 ('Labor rate tiers','receipt-text',['Standard','After hours','Emergency call-out'],6)]
def lcards():
    out=''
    for n,i,items,c in LISTS:
        shown=items[:4];extra=c-len(shown)
        chips=''.join(f'<span class="chip">{x}</span>' for x in shown)+(f'<span class="chip off">+{extra} more</span>' if extra>0 else '')
        b=btn('Open in Billing and quotes','chevron-right',sm=True,after=True) if n=='Labor rate tiers' else btn('Edit list','pencil',sm=True)
        out+=(f'<section class="card lcard"><div class="hd"><span class="hi">{ic(i,20)}</span><div class="nm">{n}<span class="ct">{c} items</span></div></div>'
              f'<div class="chips">{chips}</div><div class="bt">{b}</div></section>')
    return f'<div class="lgrid">{out}</div>'
def tables(pad=False,dark=False):
    body=(header('Tables and lists','Pick lists and tables used across tickets, quotes and the schedule.')+ttypes()+
          '<div class="sechead"><h2>Other lists</h2><span>Choose Edit list to change one right here.</span></div>'+lcards())
    return page(body,pad,dark)

# ---------- Billing and quotes
def tiers():
    data=[('Standard','95.00','Weekdays, 7:00 AM to 5:00 PM',0,1),('After hours','142.50','Weeknights and weekends',0,1),('Emergency call-out','190.00','Tickets set to Emergency priority',0,1),
          ('Inspection','85.00','Inspection tickets',0,1),('Harbor Hospitals contract','78.00','Rate is set on each account',1,1),('Legacy 2024 rate','88.00','Not used for new tickets',0,0)]
    r=''
    for n,p,w,a,on in data:
        if n=='After hours':
            r+=(f'<tr class="edit"><td class="grip">{GRIP}</td><td><span class="inp focus">After hours<span class="caret"></span></span></td><td class="num"><span class="inp num focus">$142.50</span></td><td>{picker("Weeknights and weekends",230)}</td>'
                f'<td><span class="cb"></span></td><td>{toggle(True,False)}</td><td class="act">{btn("","x","ib ghost")}{btn("","check","ib pri")}</td></tr>')
            continue
        chk=f'<span class="cb on">{ic("check",14,sw=3)}</span>' if a else '<span class="cb"></span>'
        r+=f'<tr class="{"dim" if not on else ""}"><td class="grip">{GRIP}</td><td><b>{n}</b></td><td class="num">${p}</td><td>{w}</td><td>{chk}</td><td>{toggle(bool(on),False)}</td>{acts()}</tr>'
    r+=(f'<tr class="add"><td class="grip">{ic("plus",18)}</td><td><span class="inp ph0">New tier name</span></td><td class="num"><span class="inp num ph0">$0.00</span></td><td>{picker("Choose when it applies",230)}</td><td></td><td></td><td class="act">{btn("Add","plus","sm pri")}</td></tr>')
    cols=[('','grip'),('Tier',''),('$/hr','num'),('When it applies',''),('Account tier',''),('On',''),('','act')]
    return (f'<section class="card tc"><div class="ch"><div><div class="t">Labor rate tiers</div><div class="d">What you charge per hour. Drag the handle to set which rate is checked first.</div></div>'
            f'<div>{btn("Add rate tier","plus","pri")}</div></div>{tbl(cols,r)}</section>')
def billing(pad=False,dark=False):
    rows=[tiers(),
     row('Which rate applies','The rules that pick a tier for each ticket. 4 rules.',btn('Edit rules','pencil',sm=True)),
     row('Part markup','Added to your cost when you price parts.',f'<span class="val">Cost plus 35%</span>{btn("Edit","pencil",sm=True)}'),
     row('Default payment terms','Printed on new invoices and quotes.',picker('Net 30',170)),
     row('Sales tax','The rate used when a customer has none of their own.',f'<span class="val">Harbor County, 8.25%</span>{btn("Manage tax rates","pencil",sm=True)}'),
     row('Quote method','How your team builds a quote.',f'<span class="seg"><span class="on">Build in VeraTracks</span><span>Upload a spreadsheet</span></span>'),
     row('Quotes expire after','Customers see this date on every quote.',picker('30 days',170)),
     row('Know your overhead','Show true cost and margin next to each quote line.',toggle(False)),
    ]
    body=header('Billing and quotes','Rates, markup, tax and payment terms.')+f'<div class="stack">{"".join(rows)}</div>'
    return page(body,pad,dark)

# ---------- Search results
def hl(t,w): 
    i=t.lower().find(w.lower());return t if i<0 else t[:i]+'<mark>'+t[i:i+len(w)]+'</mark>'+t[i+len(w):]
def search(pad=False,dark=False):
    q='clock'
    rs=[('Time display format','option &#8220;'+hl('12/24-hour clock',q)+'&#8221;','Scheduling and time','How hours are written on timesheets, tickets, invoices and reports.','Quarter hours, 2.50','calendar-clock','Also found by: hours format, decimal, minutes'),
        ('Clock-out reminder','the name','Scheduling and time','Remind a tech 15 minutes after their last visit ends.','On','calendar-clock',''),
        ('Require location to clock in','the name','Scheduling and time','Techs must share their location when they start the clock.','Off','calendar-clock','')]
    out=''
    for t,m,a,d,v,i,_ in rs:
        out+=(f'<section class="card res"><span class="hi">{ic(i,22)}</span><div class="m"><div class="tt"><span>{hl(t,q)}</span><span class="chip area">{a}</span></div>'
              f'<div class="dd">{d}</div><span class="mt">{ic("search",13)} matched: <b>{m}</b></span></div>'
              f'<div class="rv"><span class="val">{v}</span>{ic("chevron-right",20,"muted")}</div></section>')
    body=(f'<div class="ph"><div class="grow"><h1>Settings</h1><div class="sub">Pick an area. Everything for it is on one page.</div></div></div>'
          f'<div style="max-width:560px">{sbox(q)}</div><div class="rcount">3 settings match &#8220;{q}&#8221;</div><div class="stack">{out}</div>')
    return page(body,pad,dark)

from screens2 import company,customers,integ,notif,account
import admin as AD
SCREENS=[
 ('01-settings-home',lambda:home(),1280,800,'Settings home'),
 ('02-scheduling-and-time-format-open',lambda:sched(),1280,800,'Scheduling and time, time format open'),
 ('03-tables-and-lists-ticket-types',lambda:tables(),1280,800,'Tables and lists, ticket types'),
 ('04-billing-and-quotes-rate-tiers',lambda:billing(),1280,800,'Billing and quotes, rate tiers'),
 ('05-search-results-clock',lambda:search(),1280,800,'Search results for clock'),
 ('06-settings-home-dark',lambda:home(dark=True),1280,800,'Settings home, dark'),
 ('07-scheduling-and-time-dark',lambda:sched(dark=True),1280,800,'Scheduling and time, dark'),
 ('08-ipad-settings-home',lambda:home(pad=True),1024,1366,'iPad: Settings home'),
 ('09-ipad-scheduling-and-time',lambda:sched(pad=True),1024,1366,'iPad: Scheduling and time'),
 ('10-ipad-tables-and-lists',lambda:tables(pad=True),1024,1366,'iPad: Tables and lists'),
 ('11-company-and-branding',lambda:company(),1280,800,'Company and branding'),
 ('12-customers-and-sites',lambda:customers(),1280,800,'Customers and sites'),
 ('13-integrations',lambda:integ(),1280,800,'Integrations'),
 ('14-notifications-alert-tones',lambda:notif(),1280,800,'Notifications and alert tones'),
 ('15-my-account',lambda:account(),1280,800,'My account'),
 ('16-notifications-dark',lambda:notif(dark=True),1280,800,'Notifications, dark'),
 ('17-ipad-company-and-branding',lambda:company(pad=True),1024,1366,'iPad: Company and branding'),
 ('18-ipad-integrations',lambda:integ(pad=True),1024,1366,'iPad: Integrations'),
 ('19-ipad-notifications',lambda:notif(pad=True),1024,1366,'iPad: Notifications'),
 ('20-scheduling-and-time-read-only',lambda:sched(ro=True),1280,800,'Scheduling and time, view only role'),
 ('21-integrations-dtools-mapping',lambda:integ(dt=True),1280,800,'Integrations, D-Tools catalog mapping'),
 ('admin-00-admin-home',lambda:AD.home(),1280,800,'Admin home'),
 ('admin-00b-ipad-admin-home',lambda:AD.home(pad=True),1024,1366,'iPad: Admin home'),
 ('admin-01-users',lambda:AD.users(),1280,800,'Admin: Users'),
 ('admin-02-roles-and-permissions',lambda:AD.roles(),1280,800,'Admin: Roles and permissions'),
 ('admin-03-audit-log',lambda:AD.audit(),1280,800,'Admin: Audit log'),
 ('admin-04-approvals',lambda:AD.approvals(),1280,800,'Admin: Time approvals'),
 ('admin-05-edit-user',lambda:AD.edit_user(),1280,800,'Admin: Edit user'),
 ('admin-06-invite-user',lambda:AD.invite_user(),1280,800,'Admin: Invite user'),
 ('admin-07-ipad-users',lambda:AD.users(pad=True),1024,1366,'iPad Admin: Users'),
 ('admin-08-ipad-roles-and-permissions',lambda:AD.roles(pad=True),1024,1366,'iPad Admin: Roles and permissions'),
 ('admin-09-deactivate-confirm',lambda:AD.deactivate(),1280,800,'Admin: Deactivate user confirm'),
]
if __name__=='__main__':
    for n,f,w,h,t in SCREENS: open(f'{HERE}/{n}.html','w').write(f())
    print('built',len(SCREENS))
