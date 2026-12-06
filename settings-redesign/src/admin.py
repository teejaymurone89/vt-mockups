# Admin pages as they live in office main 5bf61a6f (resources/js/pages/admin/index.tsx), same simple style. Example data only.
from ui import *
from screens2 import card,head,field,foot
def ahead(t,sub): return header(t,sub,back=True,search=False).replace('Back to Settings','Back to Admin')
COL=['#395064','#A95840','#3f6a87','#6d28d9','#0e7490','#15803d','#b45309','#475569']
USERS=[('Alex Morgan','alex@northgate.example','Owner','',  'Admin','a',1),('Priya Nair','priya@northgate.example','Operations manager','','Manager','a',1),
 ('Sam Ortiz','sam@northgate.example','Dispatcher','','Office','a',1),('Dana Whitfield','dana@northgate.example','Account executive','','Sales','a',1),
 ('Jordan Reyes','jordan@northgate.example','Senior tech','Fire, Intrusion','Technician','a',1),('Marcus Lee','marcus@northgate.example','Tech','Fire, Access control','Technician','a',0),
 ('Elena Torres','elena@northgate.example','Tech','Video','Technician','i',0),('Chris Boyd','chris@northgate.example','Tech','Fire','Technician','x',0)]
ST={'a':('Active','st-a'),'i':('Invited','st-i'),'x':('Inactive','st-x')}
def ini(n): return ''.join(w[0] for w in n.split()[:2])
def users(pad=False,overlay=''):
    r=''
    for i,(n,e,t,sk,role,st,tf) in enumerate(USERS):
        s,k=ST[st]
        extra=f'<td>{t}<div class="skills">{sk or "No skills set"}</div></td>' if not pad else ''
        sub=f'<span class="e">{e}</span>' if not pad else f'<span class="e">{t}{", "+sk if sk else ""}</span>'
        act=btn('Edit','pencil',sm=True)+(' '+btn('Resend invite','mail',sm=True) if st=='i' else '')
        if pad and st=='i': act=btn('Edit','pencil',sm=True)+' '+btn('','mail','sm ib')
        r+=(f'<tr><td><div class="who"><span class="av" style="background:{COL[i]}">{ini(n)}</span><div><b>{n}</b>{sub}</div></div></td>{extra}'
            f'<td>{picker(role,126 if pad else 140)}</td><td><span class="chip {k}">{s}</span></td><td>{"On" if tf else "Off"}</td><td style="text-align:right;white-space:nowrap">{act}</td></tr>')
    cols=[('User','')]+([('Title and skills','')] if not pad else [])+[('Role',''),('Status',''),('2-step',''),('','')]
    tools=f'<div class="tools"><span class="muted">5 of 8 tech seats used</span><span class="sinp">{ic("search",15)}Search users</span>{btn("Invite user","user-plus","pri")}</div>'
    c=(f'<section class="card tc"><div class="ch"><div><div class="t">Users</div><div class="d">Everyone who can sign in. Edit changes name, role, skills and color.</div></div>{tools if not pad else ""}</div>'
       f'{"<div style=padding:12px 20px;border-bottom:1px solid var(--bd) class=tools>"+tools+"</div>" if pad else ""}'
       f'<table class="t ut"><thead><tr>{"".join(f"<th>{c[0]}</th>" for c in cols)}</tr></thead><tbody>{r}</tbody></table></section>')
    return page(ahead('Users','Everyone who can sign in to Northgate Fire &amp; Security.')+c,pad,active='Admin',overlay=overlay)

ROLES=[('Admin',1,'all tickets'),('Manager',1,'all tickets'),('Office',1,'all tickets'),('Sales',1,'ranked'),('Technician',4,'own tickets only')]
PAGES=[('Dashboard',0),('Customers',0),('Sites',0),('Contacts',0),('Tickets',0),('Tasks',0),('Schedule',0),('Agreements',0),('Settings',1),('Admin',1)]
ACC={'Admin':dict.fromkeys([p for p,_ in PAGES],'e'),
 'Manager':{**dict.fromkeys([p for p,_ in PAGES],'e'),'Admin':'v'},
 'Office':{**dict.fromkeys([p for p,_ in PAGES],'e'),'Admin':'n','Settings':'v'},
 'Sales':{**dict.fromkeys([p for p,_ in PAGES],'v'),'Customers':'e','Sites':'e','Contacts':'e','Agreements':'e','Admin':'n','Settings':'n'},
 'Technician':{**dict.fromkeys([p for p,_ in PAGES],'n'),'Tasks':'e','Tickets':'v','Schedule':'v','Sites':'v','Dashboard':'v'}}
LV={'e':('Edit','pencil'),'v':('View','eye'),'n':('None','minus')}
def lv(k,lock=False):
    t,i=LV[k];return f'<span class="lv {k}{" lock" if lock else ""}">{ic("lock",13) if lock else ic(i,13)}{t}</span>'
def roles(pad=False):
    rr=''.join(f'<div class="rr"><span class="nm">{n}</span><span class="d">Sees {b}</span><span class="muted">{c} {"user" if c==1 else "users"}</span></div>' for n,c,b in ROLES)
    c1=card(head('Roles','Five roles. Each one has a ticket board view and the page access below.')+f'<div class="hr">{rr}</div>')
    th=''.join(f'<th>{n}<small>{c} {"user" if c==1 else "users"}</small></th>' for n,c,b in ROLES)
    body=''
    groups=[('Work',['Dashboard','Customers','Sites','Contacts','Tickets','Tasks','Schedule','Agreements']),('Company',['Settings','Admin'])]
    for g,ps in groups:
        body+=f'<tr class="gh"><td colspan="6">{g}</td></tr>'
        for p in ps:
            cells=''
            for n,_,_ in ROLES:
                k=ACC[n][p];lock=(n=='Admin' and p=='Admin')
                cell=lv(k,lock)
                if n=='Office' and p=='Settings':
                    cell=(f'<div style="position:relative;display:inline-block">{lv(k)}<div class="menu" style="top:32px;left:-24px">'
                          f'<div>None{ic("minus",13)}</div><div class="on">View{ic("check",14)}</div><div>Edit{ic("pencil",13)}</div></div></div>')
                cells+=f'<td>{cell}</td>'
            body+=f'<tr><td><b>{p}</b></td>{cells}</tr>'
    leg=f'<div class="legend"><span class="lv e">{ic("pencil",13)}Edit</span>can see and change<span class="lv v">{ic("eye",13)}View</span>can see only<span class="lv n">{ic("minus",13)}None</span>page is hidden</div>'
    c2=card(f'<div class="ch" style="padding:16px 20px;border-bottom:1px solid var(--bd)"><div class="t" style="font-size:16px;font-weight:700;font-family:Open Sans,Arial">Page access by role</div><div class="d" style="color:var(--mu)">Click a cell to change it. Admin always keeps Admin access.</div></div>{leg}<table class="t mx"><thead><tr><th>Page</th>{th}</tr></thead><tbody>{body}</tbody></table>','tc')
    AB=[("View others&#8217; quotes",[1,1,1,1,0]),("Edit others&#8217; quotes",[1,1,1,0,0]),('Approve quote edits',[1,1,0,0,0]),('Manage issues',[1,1,0,0,0]),('Logs office activity',[1,1,1,1,0]),('Build Quick Quotes in the tech app',[1,1,0,0,1])]
    ab=''
    for n,v in AB:
        ab+=f'<tr><td><b>{n}</b></td>'+''.join(f'<td><span class="yn {"y" if x else "n"}">{ic("check",15,sw=3) if x else ic("minus",15)}</span></td>' for x in v)+'</tr>'
    c3=card(f'<div class="ch" style="padding:16px 20px;border-bottom:1px solid var(--bd)"><div class="t" style="font-size:16px;font-weight:700;font-family:Open Sans,Arial">Other abilities</div><div class="d" style="color:var(--mu)">Things a role can do beyond opening pages.</div></div><table class="t mx"><thead><tr><th>Ability</th>{"".join(f"<th>{n}</th>" for n,_,_ in ROLES)}</tr></thead><tbody>{ab}</tbody></table>','tc')
    c4=card(head('Temporary access grants','How long a one-time grant of extra access lasts before it expires.',f'<span class="inp num" style="min-width:70px;justify-content:center">24</span><span class="muted">hours</span>'))
    return page(ahead('Roles and permissions','What each role can open and do.')+f'<div class="stack">{c1}{c2}{c3}{c4}</div>',pad,active='Admin')

def audit():
    rows=[('Today, 9:41 AM','Sam Ortiz','Harbor View Medical Offices','Tickets','Changed T-1042 priority from Normal to High'),
     ('Today, 9:12 AM','System','','Billing','QuickBooks sync sent 6 invoices'),
     ('Today, 8:03 AM','Priya Nair','Lakeshore Montessori School','Quotes','Approved edits to Q-2208'),
     ('Yesterday, 4:52 PM','Alex Morgan','','Settings','Changed Default payment terms to Net 30'),
     ('Yesterday, 2:20 PM','Dana Whitfield','Riverside Credit Union','Customers','Added contact Lena Cho, Facility manager'),
     ('Yesterday, 11:05 AM','Alex Morgan','','Admin','Changed Marcus Lee role from Office to Technician'),
     ('Dec 4, 3:30 PM','Sam Ortiz','Oakmont Senior Living','Agreements','Renewed agreement A-0412 for 12 months'),
     ('Dec 4, 10:14 AM','Priya Nair','','Settings','Added labor rate tier After hours')]
    r=''.join(f'<tr><td class="muted" style="white-space:nowrap">{a}</td><td>{b}</td><td>{c or "-"}</td><td><span class="chip">{d}</span></td><td>{e}</td></tr>' for a,b,c,d,e in rows)
    c=(f'<section class="card tc"><div class="ch"><div><div class="t">Audit log</div><div class="d">Every change made in VeraTracks, newest first.</div></div><span class="sinp">{ic("search",15)}Search changes</span></div>'
       f'<table class="t"><thead><tr><th>When</th><th>Who</th><th>Customer</th><th>Area</th><th>Change</th></tr></thead><tbody>{r}</tbody></table></section>')
    return page(ahead('Audit log','Every change made in VeraTracks, newest first.')+c,active='Admin')
def approvals():
    rows=[('Jordan Reyes','Fri, Dec 4','Submitted','7 h 45 min','',1),('Marcus Lee','Fri, Dec 4','Submitted','8 h 10 min','Added 20 min travel',1),('Elena Torres','Thu, Dec 3','Submitted','6 h 30 min','',1),
          ('Jordan Reyes','Thu, Dec 3','Approved','8 h 00 min','',0),('Marcus Lee','Thu, Dec 3','Approved','7 h 55 min','',0),('Chris Boyd','Wed, Dec 2','Rejected','9 h 40 min','Overlaps another ticket',0)]
    r=''
    for u,d,s,t,n,a in rows:
        k={'Submitted':'st-i','Approved':'st-a','Rejected':'st-x'}[s]
        act=btn('Approve','check','sm pri')+' '+btn('Reject','x',sm=True) if a else ''
        r+=f'<tr><td><b>{u}</b></td><td>{d}</td><td><span class="chip {k}">{s}</span></td><td>{t}</td><td class="muted">{n or "-"}</td><td style="text-align:right;white-space:nowrap">{act}</td></tr>'
    c=(f'<section class="card tc"><div class="ch"><div><div class="t">Time approvals</div><div class="d">Approve or reject the days techs submit.</div></div><div class="cnts"><span class="chip st-i">Submitted 3</span><span class="chip st-a">Approved 12</span><span class="chip st-x">Rejected 1</span></div></div>'
       f'<table class="t"><thead><tr><th>User</th><th>Day</th><th>State</th><th>Total</th><th>Note</th><th></th></tr></thead><tbody>{r}</tbody></table></section>')
    return page(ahead('Approvals','Days techs have submitted for approval.')+c,active='Admin')

def dlg(kicker,title,body,foot_):
    return f'<div class="scrim"></div><div class="dlg"><div class="dh"><div><div class="k">{kicker}</div><h2>{title}</h2></div><span class="btn ib ghost" style="border:0">{ic("x",20)}</span></div><div class="db">{body}</div><div class="df">{foot_}</div></div>'
def fl(l,v,hint='',ph=False): return f'<div class="fld"><span class="lbl2">{l}</span><span class="inp{" ph0" if ph else ""}">{v}</span>{f"<span class=hint style=font-size:12.5px>{hint}</span>" if hint else ""}</div>'
def edit_user():
    b=(fl('Name','Jordan Reyes')+f'<div class="fgrid">{fl("Short name","Jordan")}{fl("Initials","JR")}</div><div class="fgrid">{fl("Title","Senior tech")}{fl("Phone","+1 555 010 0142")}</div>'
       f'<div class="fgrid"><div class="fld"><span class="lbl2">Role</span>{picker("Technician")}</div><div class="fld"><span class="lbl2">Color</span><span class="inp"><span style="width:22px;height:22px;border-radius:6px;background:#4f7896;display:inline-block;margin-right:10px"></span>#4F7896</span></div></div>'
       f'<div class="cbl"><span class="cb on">{ic("check",14,sw=3)}</span>Field tech. Counts toward tech seats.</div>'
       +fl('Skills','Fire, Intrusion','Separate skills with commas.'))
    f_=btn('Deactivate user','user-x',sm=False)+'<span style="flex:1"></span>'+btn('Cancel')+btn('Save','check','pri')
    return users(overlay=dlg('Edit user','Edit Jordan Reyes',b,f_))
def invite_user():
    b=(f'<div class="fgrid">{fl("Name","Taylor Brooks")}{fl("Email","taylor@northgate.example")}</div><div class="fgrid"><div class="fld"><span class="lbl2">Role</span>{picker("Technician")}</div>{fl("Title","Tech")}</div>'
       f'<div class="cbl"><span class="cb on">{ic("check",14,sw=3)}</span>Field tech. Uses 1 of 8 tech seats (5 used).</div>'
       f'<div class="fld"><span class="hint" style="font-size:13px">Taylor gets an email with a link to set a password.</span></div>')
    return users(overlay=dlg('Invite user','Invite a user',b,btn('Cancel')+btn('Send invite','mail','pri')))

ATILES=[('Users','users','Invite people, change roles, skills and colors.','8 users, 5 of 8 tech seats used'),
 ('Roles and permissions','shield-check','What each role can open and do.','5 roles'),
 ('Audit log','history','Every change made in VeraTracks, newest first.','Last change today, 9:41 AM'),
 ('Approvals','clipboard-check','Approve or reject the days techs submit.','3 waiting')]
def home(pad=False):
    t=''
    for n,i,d,f in ATILES:
        chip=f'<span class="chip warn">{f}</span>' if f=='3 waiting' else f'<span class="chip">{f}</span>'
        t+=f'<a class="tile"><span class="go">{ic("chevron-right",20)}</span><div class="ti">{ic(i,24)}</div><div class="tt">{n}</div><div class="td">{d}</div><div style="margin-top:12px">{chip}</div></a>'
    body=(header('Admin','People, roles, the audit log and time approvals. Admins edit, Managers view.',back=False,search=False)+
          f'<div class="tiles" style="grid-template-columns:repeat(2,1fr)">{t}</div>')
    return page(body,pad,active='Admin')
def deactivate():
    b=('<div style="font-size:15px">Jordan will lose access right away. Nothing they did is deleted.</div>'
       '<ul style="margin:0;padding-left:20px;line-height:1.7;font-size:14px">'
       '<li>Signed out of the office app and the tech app on every device.</li>'
       '<li>Cannot sign in until someone reactivates them.</li>'
       '<li>Their tickets, time, notes and quotes stay as they are, under their name.</li>'
       '<li>Frees 1 tech seat (4 of 8 used after this).</li>'
       '<li>Open tickets assigned to Jordan (3) stay assigned. Reassign them on the Schedule.</li></ul>'
       '<div style="font-size:14px;color:#5b6b7b">You can reactivate Jordan later from Users.</div>')
    f_=btn('Cancel')+'<span class="btn" style="background:#b91c1c;border-color:#b91c1c;color:#fff">'+ic('user-x',16)+'Deactivate Jordan Reyes</span>'
    return users(overlay=dlg('Deactivate user','Deactivate Jordan Reyes?',b,f_))
