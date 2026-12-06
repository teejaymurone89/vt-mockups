# Round 2: rest of Settings. Example data only.
from ui import *
def nglogo(dark=False,sz=16): return f'<span class="nglogo {"dk" if dark else "lt"}"><span class="mk">{ic("flame",18)}</span><span class="wm"><b>NORTHGATE</b><small>FIRE &amp; SECURITY</small></span></span>'
def card(inner,cls=''): return f'<section class="card {cls}">{inner}</section>'
def head(t,d,right=''): return f'<div class="row"><div class="l"><div class="t">{t}</div><div class="d">{d}</div></div><div class="r">{right}</div></div>'
def field(l,v,hint='',mono=False,ph=False):
    return f'<div class="field"><label>{l}</label><span class="inp{" mono" if mono else ""}{" ph0" if ph else ""}">{v}</span>{f"<span class=hint>{hint}</span>" if hint else ""}</div>'
def foot(note,*bs): return f'<div class="foot"><span class="n">{note}</span><div class="bs">{"".join(bs)}</div></div>'

# ---------- 11 Company and branding
def minimini(sb,acc,logo,sel=False):
    return (f'<div class="mini"><div class="msb" style="background:{sb}"><span class="lg">{logo}</span><i class="a"></i><i></i><i></i><i></i></div>'
            f'<div class="mmain"><div class="mtop"></div><div class="mbody"><b style="background:{sb}"></b><i></i><i></i><i style="border-color:{acc};border-width:2px"></i><i></i></div></div></div>')
def company(pad=False,dark=False):
    vt=minimini('#395064','#C2684D',WORDMARK.replace('<svg ','<svg style="width:54px;height:auto" '))
    co=minimini('#7A1F1F','#E08A1E','<span style="display:flex;align-items:center;gap:4px;color:#F5C16C;font-weight:700;font-size:11px;font-family:Open Sans,Arial">'+ic('flame',14)+'NORTHGATE</span>')
    choice=(f'<div class="choice"><div class="ch1"><div class="hd"><span class="rd"></span><span class="nm">VeraTracks default</span><span class="chip off">System, read only</span></div>{vt}<div class="ds">The standard VeraTracks logo and colors.</div></div>'
            f'<div class="ch1 sel"><div class="hd"><span class="rd"></span><span class="nm">Northgate company profile</span><span class="chip ok">In use</span></div>{co}<div class="ds">Your logos, icon and colors. Contact details stay in Company details.</div></div></div>')
    c1=card(head('Company details','Your name, address, phone and time zone. Shown on quotes, invoices and reports.',f'<span class="val">Northgate Fire &amp; Security</span>{btn("Edit","pencil",sm=True)}'))
    c2=card(head('Which branding to use','Pick one. The preview shows the app header and sidebar.')+choice)
    ups=(f'<div class="ups"><div class="up"><div class="lbl">Logo for light backgrounds</div><div class="pv w">{nglogo(False)}</div><div class="meta"><span>northgate-logo-light.svg, 18 KB</span><span class="sp"></span>{btn("Replace","upload",sm=True)}</div></div>'
         f'<div class="up"><div class="lbl">Logo for dark backgrounds</div><div class="pv d">{nglogo(True)}</div><div class="meta"><span>northgate-logo-dark.svg, 19 KB</span><span class="sp"></span>{btn("Replace","upload",sm=True)}</div></div></div>')
    c3=card(head('Logos','The light logo shows on white screens and PDFs. The dark logo shows on the navy sidebar and in dark mode.')+ups+foot('PNG, SVG or WebP. 2 MB each.'))
    def ic_(sz,lab,px,co_=True):
        return f'<div class="icn"><div class="sq co" style="width:{sz}px;height:{sz}px;font-size:{sz//2}px">N</div><b>{lab}</b>{px}</div>'
    icons=('<div class="icons">'+ic_(72,'App icon 512','512 px')+ic_(60,'App icon 192','192 px')+ic_(52,'Home Screen icon','180 px')+ic_(24,'Favicon','ICO or PNG')+f'<span class="sp"></span>{btn("Replace icons","upload")}</div>')
    c4=card(head('App icon and favicon','Used for the browser tab and Add to Home Screen on phones and iPads.')+icons)
    cols=[('Primary / navy','#7A1F1F'),('Accent / terracotta','#E08A1E'),('Icon V / peach','#F5C16C'),('Support / mist','#F4EDE4'),('Icon label / white','#FFFFFF')]
    sw=''.join(f'<div class="sw5"><div class="c" style="background:{h};{"border-bottom:1px solid #D8E0E6" if h=="#FFFFFF" else ""}"></div><div class="b"><b>{n}</b><span>{h}</span></div></div>' for n,h in cols)
    c5=card(head('Brand colors','Used for the sidebar, buttons and accents.',btn('Edit colors','pencil',sm=True))+f'<div class="swatches">{sw}</div>'+foot('Draft saved Dec 5, 3:40 PM.',btn('Save draft'),btn('Use company branding','check','pri')))
    c6=card(head('ID numbers','The prefix and next number for tickets, quotes and invoices.',f'<span class="val">T-1043, Q-2210, INV-5081</span>{btn("Edit","pencil",sm=True)}'))
    feats=[('Inspections','NFPA checklists and reports.',1),('Truck stock','Parts on each truck.',1),('Know your overhead','True cost on quotes.',0),('Task templates','Reusable task lists.',1)]
    ft=''.join(f'<div class="it"><div><div class="n">{n}</div><div class="dd">{d}</div></div>{toggle(bool(o))}</div>' for n,d,o in feats)
    c7=card(head('Features','Turn modules on or off for everyone.')+f'<div class="tgl hr">{ft}</div>')
    c8=card(head('Tech sign-in','Let techs sign in to the tech app with a username and password.',toggle(True)))
    c9=card(head('About and updates','Version 2026.12.1. You are up to date.',f'<span class="chip ok">Up to date</span>'))
    body=header('Company and branding','Your name, logos, colors and the features you use.')+f'<div class="stack">{c1}{c2}{c3}{c4}{c5}{c6}{c7}{c8}{c9}</div>'
    return page(body,pad,dark)

# ---------- 12 Customers and sites
def customers(pad=False,dark=False):
    rows=[row('Customer types and contact roles','The pick lists used on customer and contact forms. 6 types, 5 roles.',btn('Open in Tables and lists','chevron-right',sm=True,after=True)),
     row('Default customer type','Pre-filled when you add a customer.',picker('Commercial',190)),
     row('Default inspection schedule','How often new inspection plans repeat.',picker('Annually',190)),
     row('Remind the office before a test is due','Sends an alert this many days ahead.',picker('14 days',190)),
     row('Find site coordinates automatically','Looks up the map pin when you save an address.',f'<span class="chip ok">Maps key working</span>{toggle(True)}'),
     row('Warn about duplicate customers','Shows a warning when a name or address already exists.',toggle(True)),
     row('Require a billing contact','A customer cannot be saved without one.',toggle(False)),
     row('Who can see site access codes','Gate, lockbox and alarm codes. Every view is logged.',picker('Admin, Manager and assigned techs',270)),
     row('Customer notes','Show the customer&#8217;s notes on every ticket for that customer.',toggle(True))]
    body=header('Customers and sites','Defaults for new customers, sites and inspection plans.')+f'<div class="stack">{"".join(rows)}</div>'
    return page(body,pad,dark)

# ---------- 13 Integrations
PROV=[('Android phone gateway','Send from an Android phone you keep on and charged.','Free',0),('Textbelt','Simple API with one key.','Low',1),('Twilio','Widely used API with number and campaign tools.','Medium',2),
 ('Telnyx','Carrier network with its own numbers.','Medium',2),('Plivo','Voice and text API.','Medium',2),('Vonage','Global text API.','Medium',2),
 ('Bandwidth','Direct US carrier network.','Higher',3),('ClickSend','Text, email and mail in one account.','Higher',3),('Sinch','Global messaging with volume plans.','Higher',3)]
def sms(pad=False):
    pl=''
    for n,d,t,k in PROV:
        s=' sel' if n=='Twilio' else ''
        pl+=f'<div class="pv1{s}"><span class="rd"></span><div class="x"><div class="n">{n}</div><div class="dd">{d}</div></div><span class="tier t{k}">{t}, estimate</span></div>'
    creds=(f'<div class="lbl">Twilio settings</div><div class="fgrid">{field("Account SID","AC3f9c0000000000000000",mono=True)}{field("Auth token","&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;",mono=True)}'
           f'{field("From number","+1 555 010 0142")}{field("Messaging Service SID","Optional",ph=True)}</div>')
    test=(f'<div class="lbl" style="margin-top:20px">Send test text</div><div class="testrow"><span class="inp">+1 555 010 0188</span>{btn("Send test text","send","pri")}</div>'
          f'<div class="okline">{ic("circle-check",18)}Test text delivered to +1 555 010 0188.</div>')
    a2p=(f'<div class="callout" style="margin-top:20px">{ic("info",18)}<div><b>US carriers require A2P 10DLC registration.</b> To text customers from a regular 10-digit US number, register your company and your text campaign with your provider. Unregistered texts can be blocked or delayed. Toll-free numbers are verified separately. Do this in your provider&#8217;s console before you turn texts on.</div></div>')
    return card(head('Text messages','Pick the service that sends visit reminders and alerts to customers.',f'<span class="chip ok">Twilio selected</span>')+
        f'<div class="tf"><div><div class="lbl" style="display:flex;align-items:center;justify-content:space-between;gap:10px">Provider, free to paid<span class="chip warn" style="text-transform:none;letter-spacing:0">Estimate, verify before build</span></div><div class="prov">{pl}</div><div class="d" style="color:var(--mu);font-size:12.5px;margin-top:10px">Cost tiers are relative estimates, not prices. Estimate, verify before build.</div></div><div>{creds}{test}{a2p}</div></div>'+
        foot('Credentials are hidden after you save.',btn('Cancel'),btn('Save provider','check','pri')),'open')
def csvcard():
    data=[('Customers','Name, type, billing address, contacts','Dec 1, 214 rows'),('Sites','Address, customer, access notes','Dec 1, 301 rows'),('Contacts','Name, role, phone, email','Nov 18, 486 rows'),('Parts and catalog','Part number, cost, price, vendor','Nov 18, 1,240 rows'),('Installed equipment','Site, device type, part, location','Never')]
    r=''
    for n,d,l in data:
        r+=(f'<tr class="csvr"><td><div class="nm">{n}</div><div class="sm">{d}</div></td><td class="sm">{l}</td>'
            f'<td style="text-align:right;white-space:nowrap">{btn("Template","download",sm=True)} {btn("Import","upload",sm=True)} {btn("Export","file-down",sm=True)}</td></tr>')
    return card(head('Import and export','Move records in and out with CSV files. Start with a template so the columns match.')+
        f'<table class="t"><thead><tr><th>Records</th><th>Last import</th><th></th></tr></thead><tbody>{r}</tbody></table>')
DTMAP=[('Manufacturer','Manufacturer',''),('Part Number','Part number',''),('Model','Name',''),('Category','Trade','Fire Alarm to Fire, Security to Intrusion'),
 ('Unit Cost','Cost',''),('Unit Price','Price',''),('Supplier','Vendor',''),('Labor Hours','Skip, do not import','')]
def dtools(open_=False):
    chips='<span class="chip off">Not connected</span><span class="chip warn">Requires D-Tools partner approval</span>'
    top=(f'<div class="int"><span class="hi">{ic("cable",24)}</span><div class="m"><div class="tt">D-Tools{chips}</div><div class="dd">Import product lists from D-Tools into your parts catalog. This company only, never shared.</div></div>'
         f'<div class="r">{btn("Set up mapping","table-2",sm=True) if not open_ else btn("Close","chevron-up",sm=True)}{btn("Connect D-Tools","plug","pri",sm=True)}</div></div>')
    if not open_: return card(top)
    r=''
    for d,v,n in DTMAP:
        skip=v.startswith('Skip')
        r+=(f'<tr><td><b>{d}</b></td><td style="width:40px;color:var(--mu)">{ic("arrow-right",18)}</td><td>{picker(v,230)}</td><td class="muted">{n or ("Not imported" if skip else "")}</td></tr>')
    note=(f'<div class="callout" style="margin:0 20px 20px">{ic("shield-check",18)}<div><b>This company only, never shared.</b> The mapping and every imported part stay in Northgate Fire &amp; Security&#8217;s catalog. Nothing is sent to other VeraTracks companies. <b>Requires D-Tools partner approval</b> before the connection can be turned on.</div></div>')
    return card(top+f'<div class="hr"></div><div class="row" style="min-height:0"><div class="l"><div class="t">Parts catalog mapping</div><div class="d">Match each D-Tools product field to a VeraTracks catalog field. Imported parts arrive as Pending review.</div></div><div class="r"><span class="chip warn">Requires D-Tools partner approval</span><span class="chip">This company only, never shared</span></div></div>'
        f'<table class="t"><thead><tr><th>D-Tools field</th><th></th><th>VeraTracks catalog field</th><th>Notes</th></tr></thead><tbody>{r}</tbody></table>'
        +note+foot('8 fields. Field names follow D-Tools product exports.',btn('Cancel'),btn('Save mapping','check','pri')),'open')
def integ(pad=False,dark=False,dt=False):
    def it(icon,t,d,chip,btns): return card(f'<div class="int"><span class="hi">{ic(icon,24)}</span><div class="m"><div class="tt">{t}{chip}</div><div class="dd">{d}</div></div><div class="r">{btns}</div></div>')
    qb=it('landmark','QuickBooks Online','Sends invoices and payments to your books. Connected to Northgate Fire &amp; Security. Last sync today, 9:12 AM.','<span class="chip ok">Connected</span>',btn('Sync now','refresh-cw',sm=True)+btn('Disconnect','unplug',sm=True))
    gm=it('map-pin','Google Maps','Powers site pins, routes and drive times. Key ending in 3f9.','<span class="chip ok">Key working</span>',btn('Test','check',sm=True)+btn('Replace key','pencil',sm=True))
    tx=it('message-square','Text messages','Sends visit reminders and alerts to customers.','<span class="chip ok">Twilio</span>',btn('Change provider','pencil',sm=True))
    rest=f'{tx}{csvcard()}' if dt else f'{sms(pad)}{csvcard()}'
    body=header('Integrations','Accounting, maps, design tools, texting and file import.')+f'<div class="stack">{qb}{gm}{dtools(dt)}{rest}</div>'
    return page(body,pad,dark)

# ---------- 14 Notifications
TONES=[('New work','New ticket assigned or added to today&#8217;s agenda.','Marimba',['Marimba','Vibraphone','Celesta','Kalimba','Tubular bells']),
 ('Good news','Quote approved, agreement signed, payment received.','Glockenspiel',['Glockenspiel','Marimba','Vibraphone','Harp','Piano']),
 ('Schedule changed','Ticket rescheduled, or its time or techs changed.','Kalimba',['Marimba','Kalimba','Nylon guitar','Vibraphone','Piano']),
 ('Cancelled','Ticket or visit cancelled.','Piano',['Piano','Marimba','Harp','Music box','Vibraphone']),
 ('Urgent','Emergency or same-day call, alarm trouble.','Tubular bells',['Tubular bells','Xylophone','Glockenspiel','Piano octaves','Steel drums']),
 ('Message','Office note or customer reply.','Marimba',['Marimba','Kalimba','Pizzicato','Music box','Harp']),
 ('Lunch coming up','Lunch is coming up or due now.','Flute and harp',[]),
 ('Lunch ending','Lunch break is ending.','Nylon guitar',[])]
PLAY=ic('play',15,sw=0).replace('stroke="currentColor"','stroke="none"').replace('fill="none"','fill="currentColor"')
def tones(pad=False):
    r=''
    for n,d,cur,opts in TONES:
        op=n=='Urgent'
        r+=(f'<tr style="{"background:var(--sel)" if op else ""}"><td><div class="tn">{n}</div><div class="ds">{d}</div></td><td>{picker(cur,170)}</td>'
            f'<td style="text-align:right;width:70px"><span class="play">{PLAY}</span></td></tr>')
        if op:
            ch=''
            for o in opts:
                k=' sel' if o==cur else ''
                now=' now' if o=='Xylophone' else ''
                inner=('<span class="bars"><i style="height:6px"></i><i style="height:14px"></i><i style="height:9px"></i></span>' if now else PLAY)
                ch+=f'<div class="tch{k}{now}"><span class="play ghost">{inner}</span>{o}</div>'
            r+=f'<tr><td colspan="3" style="padding:0;height:auto"><div class="tonebox"><div class="lbl">Urgent: 5 tones. Tap one to hear it, then choose.</div><div class="tchips">{ch}</div></div></td></tr>'
    return card(head('Alert tones','The sound for each kind of alert, set once for the whole company. Press play to hear a tone before you choose it.','<span class="chip">Company default only</span>')+
        f'<table class="t tones"><thead><tr><th>Alert</th><th>Tone</th><th></th></tr></thead><tbody>{r}</tbody></table>'+
        foot('Everyone hears these tones in the office and tech apps. There is no per-person tone setting.',btn('Reset to defaults'),btn('Save tones','check','pri')),'tc')
def notif(pad=False,dark=False):
    alerts=[('New ticket created','Tell the office when a ticket comes in.',1),('Quote accepted','Tell the owner when a customer says yes.',1),('Tech running late','Tell dispatch when a visit will start late.',1),('Payment received','Tell billing when an invoice is paid.',0)]
    al=''.join(f'<div class="it"><div><div class="n">{n}</div><div class="dd">{d}</div></div>{toggle(bool(o))}</div>' for n,d,o in alerts)
    rows=[row('Email sending','Emails come from Northgate Fire &amp; Security. Replies go to office@northgate.example.',f'<span class="chip ok">Verified</span>{btn("Edit","pencil",sm=True)}'),
     row('Send text messages to customers','Visit reminders and arrival texts. Provider is set up in Integrations.',f'<span class="chip">Twilio</span>{toggle(True)}'),
     row('Visit reminders to customers','When a customer is reminded about a visit.',picker('1 day before',170)),
     card(head('Alerts to the office','Pick what the office hears about.')+f'<div class="tgl hr">{al}</div>'),
     row('Alert wording','The text of each email and text. Use names like the customer and site.',btn('Edit wording','pencil',sm=True)),
     tones(pad)]
    body=header('Notifications','Emails, texts, alerts and alert sounds.')+f'<div class="stack">{"".join(rows)}</div>'
    return page(body,pad,dark)

# ---------- 15 My account
def account(pad=False,dark=False):
    def ap(nm,sel,left,right):
        return f'<div class="ap{" sel" if sel else ""}"><div class="pvw"><div class="l1" style="background:{left}"></div><div class="l1" style="background:{right}"></div></div><div class="nm"><span class="rd"></span>{nm}</div></div>'
    appr=f'<div class="appr">{ap("Light",0,"#E7EDF0","#E7EDF0")}{ap("Dark",0,"#17222c","#17222c")}{ap("Match my device",1,"#E7EDF0","#17222c")}</div>'
    c1=card(f'<div class="prof"><span class="bigav">AM</span><div class="l" style="flex:1"><div class="t" style="font-size:17px;font-weight:700">Alex Morgan</div><div class="d" style="color:var(--mu)">alex@northgate.example, +1 555 010 0110. Admin.</div></div>{btn("Edit profile","pencil",sm=True)}</div>')
    rows=[c1,row('Password','Last changed Oct 14. Use at least 12 characters.',btn('Change password','key-round',sm=True)),
     row('Two-step sign-in','Ask for a code from your phone when you sign in. 8 recovery codes left.',f'<span class="chip ok">On</span>{btn("Recovery codes","file-key",sm=True)}{btn("Manage","pencil",sm=True)}'),
     card(head('Appearance','Choose how VeraTracks looks for you. Only you see this.')+appr),
     row('Sign out on other devices','Ends every other session. You stay signed in here.',btn('Sign out others','log-out',sm=True))]
    body=header('My account','Your profile, password, two-step sign-in and appearance.')+f'<div class="stack">{"".join(rows)}</div>'
    return page(body,pad,dark)
