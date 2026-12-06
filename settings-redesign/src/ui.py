# Shared pieces for the Settings redesign mockups. Example data only (Northgate Fire & Security).
# Tokens: office repo resources/css/vt-mockup.css (:root), vt-sidebar.css (nav), vt-shell.css (.dark .content palette).
import os,re
LUC='/workspace/lucide/node_modules/lucide-static/icons/'
_cache={}
def ic(n,s=18,cls='',sw=2):
    if n not in _cache:
        t=open(LUC+n+'.svg').read();_cache[n]=re.search(r'<svg[^>]*>(.*)</svg>',t,re.S).group(1).strip()
    return f'<svg class="ic {cls}" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_cache[n]}</svg>'
HERE=os.path.dirname(os.path.abspath(__file__))
WORDMARK=re.sub(r'<title>.*?</title>','',open(HERE+'/assets/white.svg').read(),flags=re.S)
APPICON='assets/app-icon.svg'

CSS='''
@font-face{font-family:"Open Sans";font-weight:700;src:local("Open Sans Bold"),local("Open Sans")}
:root{--vera-navy:#395064;--terra:#C2684D;--peach:#F7B58C;--mist:#E7EDF0;--sb:#395064;--sb2:#2f4456;
 --bg:#E7EDF0;--card:#fff;--bd:#E3E9EE;--bd2:#D8E0E6;--tx:#0f172a;--mu:#5b6b7b;--pri:#24394B;--onpri:#fff;--soft:#E7EDF0;--soft2:#F3F6F8;--icb:#E7EDF0;--icc:#395064;
 --ok:#16a34a;--track:#c3ced7;--sel:#EEF4F8;--selbd:#395064;--mkbg:#FBE3D3;--mkc:#7a3a22;--sub:#475b6c}
.dark{--bg:#17222c;--card:#21303d;--bd:#31475a;--bd2:#3d5469;--tx:#e7edf0;--mu:#a9bac7;--pri:#F7B58C;--onpri:#1b2b38;--soft:#2a3b4a;--soft2:#1c2935;--icb:#2f4356;--icc:#F7B58C;
 --track:#5a7289;--sel:#2a3d4e;--selbd:#F7B58C;--mkbg:#5b3a2a;--mkc:#ffd8bf;--sub:#c3d0da}
*{box-sizing:border-box}html,body{margin:0}
body{font-family:Arial,Helvetica,sans-serif;font-size:13.5px;line-height:1.45;color:#0f172a;background:#E7EDF0;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:"Open Sans",Arial,sans-serif;margin:0}
.app{display:grid;min-height:100vh;position:relative}
.app.desk{grid-template-columns:232px 1fr}.app.pad{grid-template-columns:76px 1fr}
.sidebar{background:var(--sb);color:#dce5ec;display:flex;flex-direction:column;color-scheme:light}
.brand{padding:18px 16px 12px}.brand svg{display:block;width:150px;height:auto}
.nav{padding:6px 10px;flex:1}
.nav a{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:8px;color:#dce5ec;font-weight:500;margin-bottom:2px}
.nav a .chev{margin-left:auto;opacity:.8}
.nav a.active{background:#2b3d4d;color:#fff;box-shadow:inset 3px 0 0 var(--peach)}
.sb-foot{border-top:1px solid #4b6378;padding:12px 16px;color:#b4c3cf;font-size:12px}
.pad .brand{padding:14px 0 10px;display:flex;justify-content:center}.pad .brand img{width:40px;height:40px;border-radius:9px;display:block}
.pad .nav{padding:6px 6px}.pad .nav a{flex-direction:column;gap:3px;padding:9px 2px;font-size:11px;text-align:center;justify-content:center}
.pad .nav a.active{box-shadow:inset 3px 0 0 var(--peach)}
.main{display:flex;flex-direction:column;min-width:0}
.topbar{height:58px;background:#fff;border-bottom:1px solid #e2e8f0;display:flex;align-items:center;gap:16px;padding:0 22px;flex-shrink:0;color:#0f172a;color-scheme:light}
.pad .topbar{padding:0 16px}
.gs{position:relative;flex:1;max-width:520px}.gs .si{position:absolute;left:11px;top:9px;color:#64748b}
.gs .fake{display:block;width:100%;padding:9px 12px 9px 36px;border:1px solid #e2e8f0;border-radius:8px;background:#f8fafc;font-size:13.5px;color:#64748b}
.tb-right{margin-left:auto;display:flex;align-items:center;gap:14px}
.iconbtn{width:36px;height:36px;border-radius:8px;border:1px solid #e2e8f0;background:#fff;display:grid;place-items:center;color:#0f172a}
.avatar{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;color:#fff;font-weight:700;font-size:12px;background:#A95840}
.user{display:flex;align-items:center;gap:9px}.user .nm{font-weight:700;font-size:13px;line-height:1.2}.user .rl{font-size:12px;color:#5b6b7b;line-height:1.2}
.content{flex:1;background:var(--bg);color:var(--tx);padding:26px 28px 56px;color-scheme:light}
.pad .content{padding:24px 24px 56px}
.content.dark{color-scheme:dark}
/* page header */
.ph{display:flex;align-items:center;gap:14px;margin-bottom:20px}
.ph .back{width:40px;height:40px;border-radius:10px;border:1px solid var(--bd2);background:var(--card);color:var(--tx);display:grid;place-items:center;flex-shrink:0}
.ph h1{font-size:25px;line-height:1.2;color:var(--tx)}
.ph .sub{color:var(--sub);font-size:14px;margin-top:2px}
.ph .grow{flex:1;min-width:0}
.sbox{position:relative;display:block;width:100%}
.sbox .si{position:absolute;left:14px;top:50%;transform:translateY(-50%);color:var(--mu);display:flex}
.sbox .fld{display:flex;align-items:center;height:44px;padding:0 40px 0 44px;border:1px solid var(--bd2);border-radius:10px;background:var(--card);color:var(--mu);font-size:14.5px}
.sbox .fld.typed{color:var(--tx);border-color:var(--selbd);box-shadow:0 0 0 3px rgba(57,80,100,.18)}
.dark .sbox .fld.typed{box-shadow:0 0 0 3px rgba(247,181,140,.25)}
.sbox .clr{position:absolute;right:10px;top:50%;transform:translateY(-50%);width:26px;height:26px;border-radius:50%;display:grid;place-items:center;color:var(--mu);background:var(--soft)}
.sbox.sm .fld{height:40px;font-size:13.5px}
.caret{display:inline-block;width:1.5px;height:18px;background:var(--tx);margin-left:1px;vertical-align:middle}
.hsearch{width:300px;flex-shrink:0}
/* tiles */
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:22px}
.pad .tiles{grid-template-columns:repeat(2,1fr)}
.tile{display:block;position:relative;background:var(--card);border:1px solid var(--bd);border-radius:14px;padding:20px 22px 20px;color:var(--tx);min-height:142px}
.tile .ti{width:46px;height:46px;border-radius:12px;background:var(--icb);color:var(--icc);display:grid;place-items:center;margin-bottom:14px}
.tile .tt{font-size:17px;font-weight:700;font-family:"Open Sans",Arial,sans-serif;line-height:1.25}
.tile .td{color:var(--mu);font-size:14px;margin-top:4px;line-height:1.4}
.tile .go{position:absolute;right:18px;top:22px;color:var(--mu)}
.pad .tile.wide{grid-column:span 2}
.dark .tile{box-shadow:none}
.pad .tile{min-height:176px}
/* cards and rows */
.stack{display:flex;flex-direction:column;gap:12px}
.card{background:var(--card);border:1px solid var(--bd);border-radius:12px}
.row{display:flex;align-items:center;justify-content:space-between;gap:28px;padding:16px 20px;min-height:76px}
.row .l{min-width:0;flex:1}
.row .t{font-size:15px;font-weight:700;line-height:1.3}
.row .d{color:var(--mu);font-size:13.5px;margin-top:2px}
.row .r{display:flex;align-items:center;gap:10px;flex-shrink:0}
.pick{display:inline-flex;align-items:center;justify-content:space-between;gap:12px;min-width:200px;height:38px;padding:0 12px;border:1px solid var(--bd2);border-radius:8px;background:var(--card);color:var(--tx);font-size:13.5px}
.pick .ic{color:var(--mu)}
.btn{display:inline-flex;align-items:center;gap:7px;height:38px;padding:0 14px;border-radius:8px;border:1px solid var(--bd2);background:var(--card);color:var(--tx);font-weight:700;font-size:13.5px;white-space:nowrap}
.btn.pri{background:var(--pri);border-color:var(--pri);color:var(--onpri)}
.btn.sm{height:32px;padding:0 11px;font-size:13px}
.btn.ghost{background:transparent}
.btn.ib{width:34px;padding:0;justify-content:center;height:34px}
.sw{position:relative;width:42px;height:24px;border-radius:24px;background:var(--track);flex-shrink:0;display:inline-block}
.sw::after{content:"";position:absolute;left:3px;top:3px;width:18px;height:18px;border-radius:50%;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.25)}
.sw.on{background:var(--pri)}.sw.on::after{left:21px}.dark .sw.on::after{background:#17222c}
.tg{display:inline-flex;align-items:center;gap:8px;white-space:nowrap}.swl{font-size:13px;color:var(--mu);min-width:24px;text-align:right}
.val{font-size:13.5px;color:var(--sub);font-weight:700}
.chip{display:inline-flex;align-items:center;height:24px;padding:0 9px;border-radius:12px;background:var(--soft);color:var(--sub);font-size:12px;font-weight:700;white-space:nowrap}
.chip.ok{background:#dcfce7;color:#166534}.dark .chip.ok{background:#1d4a31;color:#bbf7d0}
.chip.off{background:var(--soft);color:var(--mu)}
.chip.area{background:var(--icb);color:var(--icc)}
/* time format */
.card.open{border:2px solid var(--selbd)}
.card.open .row{border-bottom:1px solid var(--bd)}
.tf{display:grid;grid-template-columns:1.1fr 1fr;gap:28px;padding:20px}
.pad .tf{grid-template-columns:1fr;gap:20px}
.lbl{font-size:12px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:var(--mu);margin-bottom:10px}
.opts{display:flex;flex-direction:column;gap:8px}
.opt{display:flex;align-items:center;gap:12px;padding:11px 14px;border:1px solid var(--bd2);border-radius:10px;background:var(--card)}
.opt .rd{width:20px;height:20px;border-radius:50%;border:2px solid var(--track);flex-shrink:0;position:relative}
.opt.sel{border:2px solid var(--selbd);background:var(--sel);padding:10px 13px}
.opt.sel .rd{border-color:var(--selbd)}.opt.sel .rd::after{content:"";position:absolute;inset:3px;border-radius:50%;background:var(--selbd)}
.opt .on{flex:1;font-weight:700;font-size:14px}
.opt .ex{font-family:"DejaVu Sans Mono",monospace;font-size:13px;color:var(--sub);background:var(--soft);padding:3px 9px;border-radius:6px;font-weight:700}
.opt.sel .ex{background:var(--card)}
.opt .stack2{flex:1}
.sub-round{margin:10px 0 2px 32px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.seg{display:inline-flex;border:1px solid var(--bd2);border-radius:8px;overflow:hidden;background:var(--card)}
.seg span{padding:0 14px;height:36px;display:inline-flex;align-items:center;gap:8px;font-size:13px;color:var(--tx);border-right:1px solid var(--bd2)}
.seg span:last-child{border-right:0}
.seg span.on{background:var(--pri);color:var(--onpri);font-weight:700}
.seg small{font-size:12px;opacity:.85}
.prev{border:1px dashed var(--bd2);border-radius:12px;padding:16px;background:var(--soft2);margin-top:22px}
.prev .big{font-size:16px;line-height:1.5}.prev .big b{font-size:20px;font-family:"Open Sans",Arial,sans-serif}
.prev table{width:100%;border-collapse:collapse;margin-top:12px;font-size:13px;background:var(--card);border-radius:8px}
.prev th{font-size:12px;text-align:left;color:var(--mu);padding:8px 10px;border-bottom:1px solid var(--bd)}
.prev td{padding:8px 10px;border-bottom:1px solid var(--bd)}.prev tr:last-child td{border-bottom:0}
.prev .r{text-align:right;font-weight:700}
.live{display:inline-flex;align-items:center;gap:7px;font-size:12px;font-weight:700;color:var(--mu);margin-bottom:8px}
.live i{width:8px;height:8px;border-radius:50%;background:var(--ok)}
.foot{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 20px;border-top:1px solid var(--bd)}
.foot .n{color:var(--mu);font-size:13px}
.foot .bs{display:flex;gap:10px}
/* tables */
.tc .ch{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:16px 20px;border-bottom:1px solid var(--bd)}
.tc .ch .t{font-size:16px;font-weight:700;font-family:"Open Sans",Arial,sans-serif}.tc .ch .d{color:var(--mu);font-size:13.5px;margin-top:2px}
table.t{width:100%;border-collapse:collapse}
.t th{background:var(--soft2);color:var(--mu);font-size:12px;letter-spacing:.04em;text-transform:uppercase;text-align:left;padding:10px 14px;border-bottom:1px solid var(--bd)}
.t td{padding:0 14px;height:54px;border-bottom:1px solid var(--bd);vertical-align:middle;font-size:14px}
.t td.num,.t th.num{text-align:right}
.t .grip{width:34px;padding:0 0 0 14px;color:var(--mu)}
.t td.act,.t th.act{text-align:right;width:92px}
.t td.act{white-space:nowrap}.t td.act .btn{margin-left:4px}
.t tr.edit td{background:var(--sel);border-top:2px solid var(--selbd);border-bottom:2px solid var(--selbd)}
.t tr.add td{background:var(--soft2);border-bottom:0}
.t tr.dim td{color:var(--mu)}
.inp{display:inline-flex;align-items:center;height:36px;padding:0 11px;border:1px solid var(--bd2);border-radius:8px;background:var(--card);color:var(--tx);font-size:14px;min-width:200px}
.inp.focus{border:2px solid var(--selbd);padding:0 10px}
.inp.ph0{color:var(--mu)}
.inp.num{min-width:96px;justify-content:flex-end}
.t .pick{height:36px;min-width:150px}
.pill{display:inline-flex;align-items:center;gap:6px;height:24px;padding:0 10px;border-radius:12px;font-size:12px;font-weight:700;background:var(--soft);color:var(--sub)}
.pill.em{background:#fee2e2;color:#991b1b}.pill.hi{background:#fef3c7;color:#92400e}.pill.no{background:#e0f2fe;color:#075985}.pill.lo{background:var(--soft);color:var(--sub)}
.dark .pill.em{background:#5a2323;color:#fecaca}.dark .pill.hi{background:#5a4217;color:#fde68a}.dark .pill.no{background:#173d57;color:#bae6fd}
.acctk{display:inline-flex;align-items:center;gap:8px}
.cb{width:20px;height:20px;border-radius:5px;border:2px solid var(--track);display:inline-grid;place-items:center}
.cb.on{background:var(--pri);border-color:var(--pri);color:var(--onpri)}
.muted{color:var(--mu)}
.sechead{display:flex;align-items:baseline;gap:12px;margin:26px 0 12px}.sechead h2{font-size:16px}.sechead span{color:var(--mu);font-size:13.5px}
.lgrid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.lcard{padding:16px 18px;display:flex;flex-direction:column;gap:12px}
.lcard .hd{display:flex;align-items:center;gap:12px}
.lcard .hi{width:38px;height:38px;border-radius:10px;background:var(--icb);color:var(--icc);display:grid;place-items:center;flex-shrink:0}
.lcard .nm{font-size:15px;font-weight:700;flex:1}.lcard .ct{color:var(--mu);font-size:13px;font-weight:400;display:block}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.lcard .bt{display:flex;justify-content:flex-end;margin-top:auto}
/* search results */
.rcount{color:var(--sub);font-size:14px;margin:18px 2px 12px}
.res{display:flex;align-items:center;gap:16px;padding:16px 18px}
.res .hi{width:44px;height:44px;border-radius:11px;background:var(--icb);color:var(--icc);display:grid;place-items:center;flex-shrink:0}
.res .m{flex:1;min-width:0}
.res .tt{font-size:16px;font-weight:700;display:flex;align-items:center;gap:10px}
.res .dd{color:var(--mu);font-size:13.5px;margin-top:2px}
.res .mt{display:inline-flex;align-items:center;gap:6px;margin-top:8px;font-size:12.5px;color:var(--sub);background:var(--soft);padding:3px 10px;border-radius:12px}
.res .mt b{color:var(--tx)}
.res .rv{text-align:right;flex-shrink:0;display:flex;align-items:center;gap:12px}
mark{background:var(--mkbg);color:var(--mkc);border-radius:3px;padding:0 2px}
.yes{display:inline-flex;align-items:center;gap:6px;color:var(--sub)}
'''

NAV=[('Dashboard','layout-dashboard',0),('Schedule','calendar',0),('Accounts','folder-tree',1),('Sales','trending-up',1),('Inspections','clipboard-check',0),('Billing','receipt-text',1),('Reports','chart-column',1),('Admin','shield-check',0),('Settings','settings',0)]
def sidebar(pad,active='Settings'):
    items=''
    for n,i,g in NAV:
        act=' active' if n==active else ''
        items+=f'<a class="{act.strip()}">{ic(i,18)}<span>{n}</span>{ic("chevron-down",14,"chev") if g and not pad else ""}</a>'
    if pad:
        return f'<aside class="sidebar"><div class="brand"><img src="{APPICON}" alt=""></div><nav class="nav">{items}</nav></aside>'
    return f'<aside class="sidebar"><div class="brand">{WORDMARK}</div><nav class="nav">{items}</nav><div class="sb-foot">Northgate Fire &amp; Security</div></aside>'
def topbar(pad,user=('AM','Alex Morgan','Admin')):
    menu=f'<span class="iconbtn">{ic("menu",18)}</span>' if pad else ''
    return (f'<header class="topbar">{menu}<div class="gs"><span class="si">{ic("search",16)}</span><span class="fake">Search customers, sites, tickets...</span></div>'
            f'<div class="tb-right"><span class="iconbtn">{ic("bell",17)}</span><div class="user"><span class="avatar">{user[0]}</span>'
            +("" if pad else '<div><div class=nm>'+user[1]+'</div><div class=rl>'+user[2]+'</div></div>')+'</div></div></header>')
def page(body,pad=False,dark=False,title='Settings',active='Settings',overlay='',user=('AM','Alex Morgan','Admin')):
    k='pad' if pad else 'desk'
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>'
            f'<div class="app {k}">{sidebar(pad,active)}<div class="main">{topbar(pad,user)}<main class="content{" dark" if dark else ""}">{body}</main></div>{overlay}</div></body></html>')

# ---- small components
def toggle(on,label=True):
    return '<span class="tg">'+(f'<span class="swl">{"On" if on else "Off"}</span>' if label else '')+f'<span class="sw{" on" if on else ""}" role="switch" aria-checked="{str(on).lower()}"></span></span>'
def picker(t,w=None):
    st=f' style="min-width:{w}px"' if w else ''
    return f'<span class="pick"{st}><span>{t}</span>{ic("chevron-down",16)}</span>'
def btn(t,icon=None,k='',sm=False,after=False):
    i=ic(icon,16) if icon else ""
    return f'<span class="btn {k}{" sm" if sm else ""}">{t+i if after else i+t}</span>'
def row(t,d,ctl):
    return f'<section class="card"><div class="row"><div class="l"><div class="t">{t}</div><div class="d">{d}</div></div><div class="r">{ctl}</div></div></section>'
def header(title,sub,back=True,search=True):
    b=f'<span class="back" aria-label="Back to Settings">{ic("arrow-left",20)}</span>' if back else ''
    s=f'<div class="hsearch"><div class="sbox sm"><span class="si">{ic("search",16)}</span><div class="fld">Search settings</div></div></div>' if search else ''
    return f'<div class="ph">{b}<div class="grow"><h1>{title}</h1><div class="sub">{sub}</div></div>{s}</div>'

CSS+='''
.tile .go.ext{color:var(--icc)}
.tile .xt{display:inline-flex;align-items:center;gap:6px;margin-top:10px;font-size:12.5px;font-weight:700;color:var(--icc)}
.ro .pick,.ro .sw,.ro .seg,.ro .tg{opacity:.55}
.banner{display:flex;align-items:center;gap:12px;padding:12px 16px;border-radius:10px;background:var(--soft);border:1px solid var(--bd2);margin-bottom:16px;font-size:14px;color:var(--tx)}
.banner .ic{color:var(--icc);flex-shrink:0}
.callout{display:flex;gap:12px;padding:14px 16px;border-radius:10px;background:#FFF4E5;border:1px solid #F3D3A1;color:#5b3a0a;font-size:13.5px;line-height:1.5}
.callout .ic{flex-shrink:0;color:#B45309;margin-top:2px}.callout b{color:#3d2606}
.dark .callout{background:#3b2f1c;border-color:#6b5329;color:#f5dfb8}.dark .callout b{color:#fff3da}.dark .callout .ic{color:#F7B58C}
.field{display:flex;flex-direction:column;gap:6px;min-width:0}
.field label{font-size:13px;font-weight:700}
.field .inp{width:100%;min-width:0}.field .hint{font-size:12.5px;color:var(--mu)}
.fgrid{display:grid;grid-template-columns:1fr 1fr;gap:14px 16px}
.inp.mono{font-family:"DejaVu Sans Mono",monospace;font-size:13px}
.sp{flex:1}
.sub0{padding:20px}
.choice{display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:20px}
.pad .choice{grid-template-columns:1fr}
.ch1{border:1px solid var(--bd2);border-radius:12px;padding:14px;background:var(--card)}
.ch1.sel{border:2px solid var(--selbd);background:var(--sel);padding:13px}
.ch1 .hd{display:flex;align-items:center;gap:10px;margin-bottom:12px}
.ch1 .hd .nm{font-weight:700;font-size:15px;flex:1}
.ch1 .rd{width:20px;height:20px;border-radius:50%;border:2px solid var(--track);position:relative;flex-shrink:0}
.ch1.sel .rd{border-color:var(--selbd)}.ch1.sel .rd::after{content:"";position:absolute;inset:3px;border-radius:50%;background:var(--selbd)}
.ch1 .ds{color:var(--mu);font-size:13px;margin-top:10px}
.mini{display:flex;height:150px;border-radius:8px;overflow:hidden;border:1px solid #c9d5de;background:#fff}
.msb{width:112px;padding:10px 8px;display:flex;flex-direction:column;gap:6px;flex-shrink:0}
.msb i{display:block;height:8px;border-radius:4px;background:rgba(255,255,255,.35)}.msb i.a{background:rgba(255,255,255,.75);width:70%}
.msb .lg{height:auto;background:none;margin-bottom:6px;display:block}
.mmain{flex:1;display:flex;flex-direction:column;min-width:0}
.mtop{height:22px;background:#fff;border-bottom:1px solid #e2e8f0;flex-shrink:0}
.mbody{flex:1;padding:10px;display:grid;grid-template-columns:1fr 1fr;gap:8px;align-content:start}
.mbody i{display:block;height:34px;border-radius:6px;background:#fff;border:1px solid #e2e8f0}
.mbody b{display:block;height:10px;border-radius:5px;grid-column:span 2;width:50%}
.nglogo{display:inline-flex;align-items:center;gap:9px;line-height:1}
.nglogo .mk{width:30px;height:30px;border-radius:8px;display:grid;place-items:center;flex-shrink:0}
.nglogo .wm{display:flex;flex-direction:column;gap:3px}.nglogo b{font-family:"Open Sans",Arial,sans-serif;font-size:14px;letter-spacing:.04em}.nglogo small{font-size:11px;letter-spacing:.14em;font-weight:700}
.nglogo.lt .mk{background:#7A1F1F;color:#fff}.nglogo.lt b{color:#7A1F1F}.nglogo.lt small{color:#8a5a3a}
.nglogo.dk .mk{background:#F5C16C;color:#4a1212}.nglogo.dk b{color:#fff}.nglogo.dk small{color:#F5C16C}
.ups{display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:20px}
.pad .ups{grid-template-columns:1fr}
.up .lbl{margin-bottom:8px;text-transform:none;letter-spacing:0;font-size:13px;color:var(--tx)}
.up .pv{height:96px;border-radius:10px;border:1px solid var(--bd2);display:grid;place-items:center}
.up .pv.w{background:#fff}.up .pv.d{background:#1f2d3a}
.up .meta{display:flex;align-items:center;gap:10px;margin-top:10px;font-size:13px;color:var(--mu)}
.up .meta .sp{flex:1}
.icons{display:flex;gap:22px;padding:20px;align-items:flex-end;flex-wrap:wrap}
.icn{display:flex;flex-direction:column;align-items:center;gap:8px;font-size:12.5px;color:var(--mu);text-align:center}
.icn .sq{border-radius:22%;background:#243441;display:grid;place-items:center;color:#F7B58C;font-family:"Open Sans",Arial,sans-serif;font-weight:700}
.icn .sq.co{background:#7A1F1F;color:#F5C16C}
.icn b{color:var(--tx);font-size:13px}
.swatches{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;padding:20px}
.pad .swatches{grid-template-columns:repeat(3,1fr)}
.sw5{border:1px solid var(--bd2);border-radius:10px;overflow:hidden;background:var(--card)}
.sw5 .c{height:54px}.sw5 .b{padding:8px 10px}.sw5 .b b{display:block;font-size:13px}.sw5 .b span{font-family:"DejaVu Sans Mono",monospace;font-size:12px;color:var(--mu)}
.cc{padding:10px 14px;display:flex;align-items:center;gap:12px}
.tgl{display:flex;flex-direction:column}
.tgl .it{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:13px 20px;border-top:1px solid var(--bd)}
.tgl .it:first-child{border-top:0}.tgl .it .n{font-weight:700;font-size:14px}.tgl .it .dd{color:var(--mu);font-size:13px}
.hr{border-top:1px solid var(--bd)}
.int{display:flex;align-items:center;gap:16px;padding:18px 20px}
.int .hi{width:46px;height:46px;border-radius:12px;background:var(--icb);color:var(--icc);display:grid;place-items:center;flex-shrink:0}
.int .m{flex:1;min-width:0}.int .tt{font-size:16px;font-weight:700;display:flex;align-items:center;gap:10px}.int .dd{color:var(--mu);font-size:13.5px;margin-top:3px}
.int .r{display:flex;align-items:center;gap:10px;flex-shrink:0}
.chip.warn{background:#fef3c7;color:#92400e}.dark .chip.warn{background:#5a4217;color:#fde68a}
.prov{display:flex;flex-direction:column;gap:6px}
.pv1{display:flex;align-items:center;gap:12px;padding:9px 12px;border:1px solid var(--bd2);border-radius:10px;background:var(--card)}
.pv1 .rd{width:18px;height:18px;border-radius:50%;border:2px solid var(--track);position:relative;flex-shrink:0}
.pv1.sel{border:2px solid var(--selbd);background:var(--sel);padding:8px 11px}.pv1.sel .rd{border-color:var(--selbd)}.pv1.sel .rd::after{content:"";position:absolute;inset:2px;border-radius:50%;background:var(--selbd)}
.pv1 .n{font-weight:700;font-size:14px}.pv1 .dd{font-size:12.5px;color:var(--mu)}.pv1 .x{flex:1;min-width:0}
.tier{font-size:12px;font-weight:700;border-radius:12px;padding:2px 9px;white-space:nowrap}
.tier.t0{background:#dcfce7;color:#166534}.tier.t1{background:#e0f2fe;color:#075985}.tier.t2{background:#fef3c7;color:#92400e}.tier.t3{background:#fee2e2;color:#991b1b}
.dark .tier.t0{background:#1d4a31;color:#bbf7d0}.dark .tier.t1{background:#173d57;color:#bae6fd}.dark .tier.t2{background:#5a4217;color:#fde68a}.dark .tier.t3{background:#5a2323;color:#fecaca}
.testrow{display:flex;gap:10px;align-items:center;margin-top:8px}.testrow .inp{flex:1}
.okline{display:flex;align-items:center;gap:8px;margin-top:10px;color:#166534;font-size:13.5px;font-weight:700}.dark .okline{color:#86efac}
.csvr td{height:60px}.csvr .nm{font-weight:700}.csvr .sm{color:var(--mu);font-size:13px}
.tones td{height:58px}.tones .tn{font-weight:700}.tones .ds{color:var(--mu);font-size:13px;font-weight:400}
.play{width:36px;height:36px;border-radius:50%;background:var(--pri);color:var(--onpri);display:inline-grid;place-items:center;flex-shrink:0}
.play.ghost{background:var(--soft);color:var(--tx)}
.tonebox{padding:14px 18px 18px;background:var(--sel);border-top:2px solid var(--selbd);border-bottom:2px solid var(--selbd)}
.tonebox .lbl{margin-bottom:10px}
.tchips{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.pad .tchips{grid-template-columns:repeat(3,1fr)}
.tch{display:flex;align-items:center;gap:8px;padding:8px 10px;border:1px solid var(--bd2);border-radius:10px;background:var(--card);font-size:13px;font-weight:700}
.tch.sel{border:2px solid var(--selbd);padding:7px 9px}
.tch .play{width:30px;height:30px}
.tch.now{background:var(--pri);color:var(--onpri);border-color:var(--pri)}
.tch.now .play{background:var(--onpri);color:var(--pri)}
.bars{display:inline-flex;align-items:flex-end;gap:2px;height:14px}.bars i{display:block;width:3px;background:currentColor;border-radius:1px}
.appr{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:20px}
.ap{border:1px solid var(--bd2);border-radius:12px;padding:12px;background:var(--card)}
.ap.sel{border:2px solid var(--selbd);padding:11px;background:var(--sel)}
.ap .pvw{height:92px;border-radius:8px;border:1px solid #c9d5de;display:flex;overflow:hidden;margin-bottom:10px}
.ap .l1{flex:1}.ap .nm{display:flex;align-items:center;gap:10px;font-weight:700;font-size:14px}
.ap .rd{width:18px;height:18px;border-radius:50%;border:2px solid var(--track);position:relative;flex-shrink:0}
.ap.sel .rd{border-color:var(--selbd)}.ap.sel .rd::after{content:"";position:absolute;inset:2px;border-radius:50%;background:var(--selbd)}
.prof{display:flex;align-items:center;gap:16px;padding:18px 20px}
.bigav{width:60px;height:60px;border-radius:50%;background:#A95840;color:#fff;display:grid;place-items:center;font-weight:700;font-size:20px;flex-shrink:0}
/* admin */
.tabs{display:flex;gap:4px;border-bottom:2px solid var(--bd);margin-bottom:18px}
.tabs span{padding:11px 18px;font-weight:700;font-size:14.5px;color:var(--mu);border-bottom:3px solid transparent;margin-bottom:-2px;display:inline-flex;align-items:center;gap:8px}
.tabs span.on{color:var(--tx);border-bottom-color:#24394B}
.tabs .cnt{background:var(--soft);color:var(--sub);border-radius:11px;padding:1px 8px;font-size:12px}
.av{width:32px;height:32px;border-radius:50%;display:inline-grid;place-items:center;color:#fff;font-weight:700;font-size:12px;flex-shrink:0}
.who{display:flex;align-items:center;gap:11px}.who .e{color:var(--mu);font-size:12.5px;font-weight:400}.who b{display:block;line-height:1.25}
.t.ut td{height:64px}
.chip.st-a{background:#dcfce7;color:#166534}.chip.st-i{background:#fef3c7;color:#92400e}.chip.st-x{background:var(--soft);color:var(--mu)}
.skills{color:var(--mu);font-size:12.5px}
.tools{display:flex;align-items:center;gap:12px}
.sinp{display:inline-flex;align-items:center;gap:8px;height:36px;padding:0 12px;border:1px solid var(--bd2);border-radius:8px;background:var(--card);color:var(--mu);min-width:220px;font-size:13.5px}
.mx td,.mx th{text-align:center}.mx td:first-child,.mx th:first-child{text-align:left}
.mx td{height:50px}.mx th{font-size:12.5px}.mx th small{display:block;text-transform:none;letter-spacing:0;font-weight:400;color:var(--mu);font-size:12px}
.mx tr.gh td{height:34px;background:var(--soft2);font-size:12px;letter-spacing:.05em;text-transform:uppercase;font-weight:700;color:var(--mu);text-align:left}
.lv{display:inline-flex;align-items:center;gap:6px;height:28px;padding:0 11px;border-radius:14px;font-size:12.5px;font-weight:700;min-width:76px;justify-content:center}
.lv.e{background:#dcfce7;color:#166534}.lv.v{background:#e0f2fe;color:#075985}.lv.n{background:var(--soft);color:var(--mu)}
.dark .lv.e{background:#1d4a31;color:#bbf7d0}.dark .lv.v{background:#173d57;color:#bae6fd}
.lv.lock{opacity:.75}
.menu{position:absolute;z-index:4;background:var(--card);border:1px solid var(--bd2);border-radius:10px;box-shadow:0 12px 30px rgba(15,23,42,.2);padding:4px;width:130px;text-align:left}
.menu div{padding:8px 10px;border-radius:7px;font-size:13px;display:flex;align-items:center;justify-content:space-between}.menu div.on{background:var(--sel);font-weight:700}
.legend{display:flex;align-items:center;gap:18px;padding:12px 20px;border-bottom:1px solid var(--bd);font-size:13px;color:var(--sub);flex-wrap:wrap}
.yn{display:inline-grid;place-items:center;width:26px;height:26px;border-radius:50%}.yn.y{background:#dcfce7;color:#166534}.yn.n{color:var(--mu)}
.rr{display:flex;align-items:center;gap:16px;padding:14px 20px;border-top:1px solid var(--bd)}.rr:first-child{border-top:0}
.rr .nm{font-weight:700;font-size:15px;min-width:120px}.rr .d{color:var(--mu);font-size:13.5px;flex:1}
.scrim{position:absolute;inset:0;background:rgba(15,23,42,.55);z-index:5}
.dlg{position:absolute;left:50%;top:84px;transform:translateX(-50%);width:600px;background:var(--card,#fff);color:#0f172a;border-radius:14px;box-shadow:0 24px 60px rgba(15,23,42,.35);z-index:6;overflow:hidden;background:#fff}
.dlg .dh{display:flex;align-items:center;justify-content:space-between;padding:18px 22px;border-bottom:1px solid #E3E9EE}
.dlg .dh .k{font-size:12px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:#5b6b7b}.dlg .dh h2{font-size:20px;margin-top:2px}
.dlg .db{padding:20px 22px;display:flex;flex-direction:column;gap:14px}
.dlg .df{display:flex;justify-content:flex-end;gap:10px;padding:14px 22px;border-top:1px solid #E3E9EE;background:#F3F6F8}
.dlg .lbl2{font-size:13px;font-weight:700}
.dlg .inp{width:100%;background:#fff;color:#0f172a;border-color:#D8E0E6}
.dlg .pick{width:100%;background:#fff;color:#0f172a;border-color:#D8E0E6}.dlg .pick .ic{color:#5b6b7b}
.dlg .btn{background:#fff;color:#0f172a;border-color:#D8E0E6}.dlg .btn.pri{background:#24394B;color:#fff;border-color:#24394B}
.dlg .field .hint{color:#5b6b7b}
.dlg .fld{display:flex;flex-direction:column;gap:6px}
.cbl{display:flex;align-items:center;gap:10px;font-size:14px}
.cbl .cb{border-color:#9fb0bf}.cbl .cb.on{background:#24394B;border-color:#24394B;color:#fff}
.dlg .chip{background:#E7EDF0;color:#475b6c}
.cnts{display:flex;gap:10px;flex-wrap:wrap}
'''
