# Reports components. Example data only (Northgate Fire & Security).
from ui import *
import ui
# ---------- formatting
def m(n,d=0): return ('-' if n<0 else '')+'$'+f'{abs(n):,.{d}f}'
def mk(n): return f'${n/1000:,.1f}k' if abs(n)<1e6 else f'${n/1e6:,.2f}M'
def pc(x,d=1): return f'{x*100:.{d}f}%'
def hrs(x): return f'{x:,.2f}'
RANGE='Sep 7 to Dec 6, 2026'
RCSS='''
.rep-c1{--c1:#24394B;--c2:#C2684D;--c3:#8DA3B3;--c4:#D9A441;--c5:#4F8A6B}
.dark{--c1:#F7B58C;--c2:#7FB0D4;--c3:#6F8CA3;--c4:#E5B94F;--c5:#7CC49A;--rok:#bbf7d0}
:root{--c1:#24394B;--c2:#C2684D;--c3:#8DA3B3;--c4:#D9A441;--c5:#4F8A6B;--gridl:#DDE4EA}
.dark{--gridl:#31475a}
.exb{display:inline-flex;align-items:center;gap:7px;height:30px;padding:0 12px;border-radius:15px;background:var(--mkbg);color:var(--mkc);font-size:12.5px;font-weight:700;white-space:nowrap;border:1px solid transparent}
.star{width:40px;height:40px;border-radius:10px;border:1px solid var(--bd2);background:var(--card);display:grid;place-items:center;color:var(--mu);flex-shrink:0}
.star.on{color:#B7791F;border-color:#E9C46A;background:#FFF8E6}.star.on .ic{fill:#E9A820;stroke:#B7791F}
.dark .star.on{background:#3b2f1c;border-color:#6b5329;color:#F7B58C}.dark .star.on .ic{fill:#F7B58C;stroke:#F7B58C}
.ph .tools2{display:flex;align-items:center;gap:10px;flex-shrink:0}
.tb{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:12px 16px;margin-bottom:16px;flex-wrap:wrap}
.tb .fl{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.tb .ac{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.flt{display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 12px;border:1px solid var(--bd2);border-radius:8px;background:var(--card);font-size:13.5px;color:var(--tx);white-space:nowrap}
.flt .k{color:var(--mu);font-size:12.5px}.flt b{font-weight:700}.flt .ic{color:var(--mu)}
.flt.dr{border-color:var(--selbd)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(158px,1fr));gap:12px;margin-bottom:16px}
.kpi{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:14px 16px;min-width:0}
.kpi .k{font-size:12.5px;color:var(--mu);font-weight:700}
.kpi .v{font-family:"Open Sans",Arial,sans-serif;font-size:25px;font-weight:700;line-height:1.2;margin-top:4px;white-space:nowrap}
.kpi .s{font-size:12.5px;color:var(--sub);margin-top:2px}
.dl{display:inline-flex;align-items:center;gap:4px;font-weight:700;font-size:12.5px}
.dl.up{color:#166534}.dl.dn{color:#991b1b}.dark .dl.up{color:#86efac}.dark .dl.dn{color:#fca5a5}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:16px}.pad .two{grid-template-columns:1fr}
.two.w21{grid-template-columns:1.35fr 1fr}.pad .two.w21{grid-template-columns:1fr}
.cardh{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:14px 18px;border-bottom:1px solid var(--bd)}
.cardh .t{font-size:15.5px;font-weight:700;font-family:"Open Sans",Arial,sans-serif}.cardh .d{color:var(--mu);font-size:13px;margin-top:1px}
.cardb{padding:16px 18px}
.card.mb{margin-bottom:16px}
.rt{width:100%;border-collapse:collapse}
.rt th{background:var(--soft2);color:var(--mu);font-size:12px;letter-spacing:.03em;text-transform:uppercase;text-align:left;padding:9px 12px;border-bottom:1px solid var(--bd);font-weight:700}
.rt td{padding:0 12px;height:44px;border-bottom:1px solid var(--bd);font-size:13.5px;vertical-align:middle}
.rt th.n,.rt td.n{text-align:right;font-variant-numeric:tabular-nums}
.rt tr.tot td{font-weight:700;background:var(--soft2);border-bottom:0}
.rt tr:last-child td{border-bottom:0}
.rt td .sub{display:block;color:var(--mu);font-size:12px;line-height:1.2}
.rt td.go,.rt th.go{width:34px;padding:0 10px 0 0;text-align:right;color:var(--mu)}
.rt a{color:var(--tx);font-weight:700}
.fnote{display:flex;align-items:center;gap:10px;color:var(--mu);font-size:12.5px;margin-top:6px}.fnote .ic{flex-shrink:0}
/* bars */
.hb{display:flex;flex-direction:column;gap:11px}
.hbr{display:grid;grid-template-columns:var(--lw,150px) 1fr var(--vw,120px);align-items:center;gap:12px;font-size:13.5px}
.hbr .lb{display:flex;align-items:center;gap:8px;min-width:0}.hbr .lb .ic{color:var(--icc);flex-shrink:0}
.hbr .tr{height:20px;border-radius:5px;background:var(--soft);position:relative;display:flex;overflow:hidden}
.hbr .tr i{display:block;height:100%}
.hbr .vl{text-align:right;font-weight:700;white-space:nowrap;font-variant-numeric:tabular-nums}.hbr .vl small{font-weight:400;color:var(--mu);font-size:12.5px;margin-left:6px}
.c1{background:var(--c1)}.c2{background:var(--c2)}.c3{background:var(--c3)}.c4{background:var(--c4)}.c5{background:var(--c5)}
.cf{background:repeating-linear-gradient(45deg,var(--c3),var(--c3) 5px,transparent 5px,transparent 9px)}
.lgd{display:flex;gap:16px;flex-wrap:wrap;font-size:12.5px;color:var(--sub);margin-bottom:12px}
.lgd span{display:inline-flex;align-items:center;gap:6px}.lgd i{width:11px;height:11px;border-radius:3px;display:inline-block}
.chart text{font-family:Arial,Helvetica,sans-serif;fill:var(--mu);font-size:12px}
.chart .gl{stroke:var(--gridl);stroke-width:1}
.chart .ax{fill:var(--mu)}
/* heat */
.hm td,.hm th{text-align:center}.hm td:first-child,.hm th:first-child{text-align:left}
.hm td{height:56px;padding:0 6px}.hm td.c{font-weight:700;font-size:14px;border-bottom:3px solid var(--card)}
.hm td.c small{display:block;font-weight:400;font-size:12px}
.hm .na{color:var(--mu);font-weight:400}
.h0{background:#F6C9B5;color:#5c2a16}.h1{background:#FBE5D9;color:#5c2a16}.h2{background:#EDF1F4;color:#0f172a}.h3{background:#D6EADC;color:#14532d}.h4{background:#A9D6B8;color:#0f3d22}
.dark .h0{background:#7a4330;color:#ffe3d3}.dark .h1{background:#58382c;color:#ffe3d3}.dark .h2{background:#2a3b4a;color:#e7edf0}.dark .h3{background:#2b5a40;color:#d7f5e1}.dark .h4{background:#3b7a56;color:#f0fff5}
.hmlg{display:flex;align-items:center;gap:6px;font-size:12.5px;color:var(--sub)}.hmlg i{display:inline-block;width:26px;height:14px;border-radius:3px}
.fl2{display:inline-flex;align-items:center;gap:6px;height:24px;padding:0 10px;border-radius:12px;font-size:12px;font-weight:700;white-space:nowrap}
.fl2.bad{background:#fee2e2;color:#991b1b}.fl2.warn{background:#fef3c7;color:#92400e}.fl2.ok{background:#dcfce7;color:#166534}.fl2.neu{background:var(--soft);color:var(--sub)}
.dark .fl2.bad{background:#5a2323;color:#fecaca}.dark .fl2.warn{background:#5a4217;color:#fde68a}.dark .fl2.ok{background:#1d4a31;color:#bbf7d0}
.rtabs{display:flex;gap:4px;border-bottom:2px solid var(--bd);margin-bottom:16px}
.rtabs span{padding:10px 16px;font-weight:700;font-size:14px;color:var(--mu);border-bottom:3px solid transparent;margin-bottom:-2px;display:inline-flex;align-items:center;gap:8px}
.rtabs span.on{color:var(--tx);border-bottom-color:#24394B}.dark .rtabs span.on{border-bottom-color:#F7B58C}
.rtabs .cnt{background:var(--soft);color:var(--sub);border-radius:11px;padding:1px 8px;font-size:12px}
/* slider */
.sl{display:flex;align-items:center;gap:14px}
.sl .trk{position:relative;flex:1;height:8px;border-radius:4px;background:var(--track)}
.sl .fill{position:absolute;left:0;top:0;bottom:0;border-radius:4px;background:var(--pri)}
.sl .th{position:absolute;top:50%;width:24px;height:24px;margin:-12px 0 0 -12px;border-radius:50%;background:var(--card);border:3px solid var(--pri);box-shadow:0 1px 4px rgba(0,0,0,.3)}
.sl .val{font-family:"Open Sans",Arial,sans-serif;font-weight:700;font-size:22px;min-width:64px;text-align:right}
.sl .e{font-size:12px;color:var(--mu)}
.scale{display:flex;justify-content:space-between;font-size:12px;color:var(--mu);margin-top:6px}
/* tiles for home */
.grp{margin-top:26px}.grp .gh{display:flex;align-items:baseline;gap:12px;margin-bottom:12px}.grp .gh h2{font-size:17px}.grp .gh span{color:var(--mu);font-size:13.5px}
.rtiles{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.pad .rtiles{grid-template-columns:repeat(2,1fr)}
.rt1{position:relative;background:var(--card);border:1px solid var(--bd);border-radius:14px;padding:16px 18px;display:flex;flex-direction:column;gap:10px;min-height:136px}
.rt1 .tp{display:flex;align-items:center;gap:12px}
.rt1 .ti2{width:40px;height:40px;border-radius:11px;background:var(--icb);color:var(--icc);display:grid;place-items:center;flex-shrink:0}
.rt1 .tt{font-size:15.5px;font-weight:700;font-family:"Open Sans",Arial,sans-serif;line-height:1.25;flex:1}
.rt1 .td{color:var(--mu);font-size:13.5px;line-height:1.4}
.rt1 .mt{margin-top:auto;display:flex;align-items:center;gap:8px;font-size:13px;color:var(--sub);padding-top:8px;border-top:1px solid var(--bd)}.rt1 .mt b{color:var(--tx)}
.rt1 .st{color:var(--mu);display:inline-grid;place-items:center;width:30px;height:30px;border-radius:8px}
.rt1 .st.on{color:#B7791F}.rt1 .st.on .ic{fill:#E9A820;stroke:#B7791F}.dark .rt1 .st.on{color:#F7B58C}.dark .rt1 .st.on .ic{fill:#F7B58C;stroke:#F7B58C}
.rtiles.fav{grid-template-columns:repeat(4,1fr)}.pad .rtiles.fav{grid-template-columns:repeat(2,1fr)}
.rt1.sm{min-height:0;padding:14px 16px;gap:6px}
.flag{border:1px solid var(--selbd);border-radius:16px;background:var(--card);padding:22px 24px;display:grid;grid-template-columns:1.05fr 1fr;gap:26px;margin-top:22px}.pad .flag{grid-template-columns:1fr}
.flag .fi{width:48px;height:48px;border-radius:13px;background:var(--pri);color:var(--onpri);display:grid;place-items:center}
.flag h2{font-size:21px;margin-top:12px}.flag p{color:var(--sub);font-size:14.5px;margin:6px 0 14px}
.flag .mini2{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.flag .mini2 div{background:var(--soft2);border-radius:10px;padding:10px 12px}.flag .mini2 b{display:block;font-size:19px;font-family:"Open Sans",Arial,sans-serif}.flag .mini2 span{font-size:12.5px;color:var(--mu)}
.flag .views{display:flex;flex-direction:column;gap:8px}
.flag .vw{display:flex;align-items:center;gap:12px;padding:10px 12px;border:1px solid var(--bd2);border-radius:10px;background:var(--card)}.flag .vw .ic{color:var(--icc)}.flag .vw b{font-size:14px}.flag .vw span{color:var(--mu);font-size:12.5px;display:block}.flag .vw .gw{flex:1}
/* popover and modal */
.pop{position:absolute;z-index:5;background:var(--card);border:1px solid var(--bd2);border-radius:12px;box-shadow:0 14px 36px rgba(15,23,42,.22);padding:8px}
.pop .pi{display:flex;align-items:center;justify-content:space-between;padding:9px 12px;border-radius:8px;font-size:13.5px}.pop .pi.on{background:var(--sel);font-weight:700}.pop .pi small{color:var(--mu);font-size:12px}
.pop .sep{border-top:1px solid var(--bd);margin:6px 0}
.ovl{position:absolute;inset:0;background:rgba(15,23,42,.5);z-index:9}
.mdl{position:absolute;z-index:10;left:50%;top:130px;width:620px;margin-left:-310px;background:var(--card);color:var(--tx);border-radius:16px;box-shadow:0 24px 60px rgba(0,0,0,.35);border:1px solid var(--bd2)}
.mdl .mh{display:flex;align-items:center;justify-content:space-between;padding:18px 22px;border-bottom:1px solid var(--bd)}.mdl .mh h3{font-size:19px}
.mdl .mb{padding:20px 22px;display:flex;flex-direction:column;gap:16px}.mdl .mf{display:flex;justify-content:flex-end;gap:10px;padding:14px 22px;border-top:1px solid var(--bd)}
.mdl .fg{display:flex;flex-direction:column;gap:6px}.mdl .fg>label{font-size:13px;font-weight:700}
.rcp{display:flex;flex-wrap:wrap;gap:8px;padding:8px;border:1px solid var(--bd2);border-radius:8px;min-height:44px;align-items:center;background:var(--card)}
.rcp .ch2{display:inline-flex;align-items:center;gap:6px;height:28px;padding:0 6px 0 10px;border-radius:14px;background:var(--soft);font-size:13px;font-weight:700}.rcp .ch2 .ic{color:var(--mu)}
.rcp .ph3{color:var(--mu);font-size:13.5px;padding-left:4px}
.daygrid{display:flex;gap:6px;flex-wrap:wrap}.daygrid span{width:42px;height:36px;border:1px solid var(--bd2);border-radius:8px;display:grid;place-items:center;font-size:13px;font-weight:700}.daygrid span.on{background:var(--pri);border-color:var(--pri);color:var(--onpri)}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:2px;font-size:12.5px;text-align:center;width:250px}.cal b{color:var(--mu);font-weight:700;font-size:12px;padding:4px 0}.cal span{height:32px;display:grid;place-items:center;border-radius:6px}.cal span.in{background:var(--sel)}.cal span.ed{background:var(--pri);color:var(--onpri);font-weight:700}.cal span.o{color:var(--mu)}
/* sparkline */
.odash{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:16px}.pad .odash{grid-template-columns:repeat(3,1fr)}
.ot{background:var(--card);border:1px solid var(--bd);border-radius:14px;padding:16px 16px 14px;display:flex;flex-direction:column;gap:2px;min-width:0}
.ot .k{font-size:13px;font-weight:700;color:var(--sub);display:flex;align-items:center;gap:8px}.ot .k .ic{color:var(--icc)}
.ot .v{font-family:"Open Sans",Arial,sans-serif;font-size:27px;font-weight:700;line-height:1.2;margin-top:4px}
.ot .d{display:flex;align-items:center;gap:8px;font-size:12.5px;color:var(--sub)}
.ot svg.sp{margin-top:8px;display:block;width:100%}
.ot .lk{display:flex;align-items:center;justify-content:space-between;margin-top:10px;padding-top:10px;border-top:1px solid var(--bd);font-size:13px;font-weight:700;color:var(--icc)}
.att{display:flex;align-items:center;gap:14px;padding:12px 18px;border-top:1px solid var(--bd)}.att:first-child{border-top:0}
.att .ai{width:34px;height:34px;border-radius:9px;background:var(--icb);color:var(--icc);display:grid;place-items:center;flex-shrink:0}.att .am{flex:1;min-width:0;font-size:14px}.att .am b{font-weight:700}.att .am span{display:block;color:var(--mu);font-size:12.5px}
'''
ui.CSS+=RCSS
CSS=ui.CSS
def page(body,pad=False,dark=False,title='Reports',overlay=''):
    return ui.page(body,pad,dark,title,'Reports',overlay)
# ---------- pieces
def badge(): return f'<span class="exb">{ic("flask-conical",15)}Example data</span>'
def star(on=False): return f'<span class="star{" on" if on else ""}" aria-label="Favorite">{ic("star",19)}</span>'
def head(title,sub,fav=False,back=True):
    b=f'<span class="back" aria-label="Back to Reports">{ic("arrow-left",20)}</span>' if back else ''
    return f'<div class="ph">{b}<div class="grow"><h1>{title}</h1><div class="sub">{sub}</div></div><div class="tools2">{badge()}{star(fav) if back else ""}</div></div>'
def flt(k,v,icon=None,cls=''):
    return f'<span class="flt {cls}"><span class="k">{k}</span><b>{v}</b>{ic(icon or "chevron-down",15)}</span>'
def daterange(label=None): return flt('Dates',label or RANGE,'calendar-range','dr')
def toolbar(filters,actions=True,extra=''):
    a=(f'<div class="ac">{btn("Schedule email","mail",sm=True)}{btn("Export CSV","download",sm=True)}{btn("Export PDF","file-text",sm=True)}</div>') if actions else ''
    return f'<section class="card tb"><div class="fl">{"".join(filters)}</div>{a}{extra}</section>'
def delta(x,good_up=True,txt=None):
    up=x>=0; good=(up==good_up)
    t=txt or f'{abs(x)*100:.1f}%'
    return f'<span class="dl {"up" if good else "dn"}">{ic("trending-up" if up else "trending-down",14)}{t}</span>'
def kpis(items):
    o=''
    for k,v,s in items: o+=f'<div class="kpi"><div class="k">{k}</div><div class="v">{v}</div><div class="s">{s}</div></div>'
    return f'<div class="kpis">{o}</div>'
def card(title,desc,body,pad=True,cls=''):
    d=f'<div class="d">{desc}</div>' if desc else ''
    return f'<section class="card {cls}"><div class="cardh"><div><div class="t">{title}</div>{d}</div></div>{"<div class=cardb>"+body+"</div>" if pad else body}</section>'
def cardx(title,desc,right,body,pad=True,cls=''):
    d=f'<div class="d">{desc}</div>' if desc else ''
    return f'<section class="card {cls}"><div class="cardh"><div><div class="t">{title}</div>{d}</div><div>{right}</div></div>{"<div class=cardb>"+body+"</div>" if pad else body}</section>'
def table(cols,rows,tot=None,go=False,cls='rt'):
    # cols: list of (title, 'n' or '')
    h=''.join(f'<th class="{a}">{t}</th>' for t,a in cols)+('<th class="go"></th>' if go else '')
    import re as _re
    def nw(v): return f'<span style="white-space:nowrap">{v}</span>' if isinstance(v,str) and _re.match(r'^[A-Z][a-z]{2} \d{1,2}(, \d{4})?$',v) else v
    def tr(r,c=''):
        r=[nw(v) for v in r]
        return f'<tr class="{c}">'+''.join(f'<td class="{cols[i][1]}">{v}</td>' for i,v in enumerate(r))+(f'<td class="go">{ic("chevron-right",16)}</td>' if go and c!='tot' else ('<td></td>' if go else ''))+'</tr>'
    b=''.join(tr(r) for r in rows)+(tr(tot,'tot') if tot else '')
    return f'<table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'
def fn(extra=''):
    return f'<div class="fnote">{ic("info",15)}<span>Hours use your time display format (quarter hours, 2.50). Dates are in the company time zone. {extra}</span></div>'
def fl2(t,k='neu'): return f'<span class="fl2 {k}">{t}</span>'
def pill(t,k='lo'): return f'<span class="pill {k}">{t}</span>'
def legend(items):
    return '<div class="lgd">'+''.join(f'<span><i class="{c}"></i>{t}</span>' for c,t in items)+'</div>'
def hbars(rows,maxv,lw=150,vw=130,icon=None):
    # rows: (label, [(cls,value),...], valuetext, small, icon)
    o=''
    for r in rows:
        lab,segs,vt,sm=r[:4];icn=r[4] if len(r)>4 else None
        bars=''.join(f'<i class="{c}" style="width:{v/maxv*100:.2f}%"></i>' for c,v in segs)
        li=ic(icn,17) if icn else ''
        o+=f'<div class="hbr" style="--lw:{lw}px;--vw:{vw}px"><div class="lb">{li}<span>{lab}</span></div><div class="tr">{bars}</div><div class="vl">{vt}<small>{sm}</small></div></div>'
    return f'<div class="hb">{o}</div>'
def cols_chart(labels,series,w=560,h=230,fmtv=lambda v:f'{v:.0f}',stack=True,forecast_from=None,line=None,target=None,ymax=None,band=None):
    # series: list of (cssvar, [values]); forecast_from = index where bars are hatched
    pl,pr,pt,pb=48,10,10,28
    n=len(labels);iw=w-pl-pr;ih=h-pt-pb
    tot=[sum(s[1][i] for s in series) if stack else max(s[1][i] for s in series) for i in range(n)]
    top=ymax or max(tot+([max(line[1])] if line else [])+([band[1][i] for i in range(n)] if band else []))*1.08
    # nice step
    import math
    raw=top/4;mag=10**math.floor(math.log10(raw));step=min([x*mag for x in (1,2,2.5,5,10) if x*mag>=raw])
    top=step*4
    bw=iw/n*0.62
    o=f'<svg class="chart" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
    for g in range(5):
        y=pt+ih-ih*g/4;o+=f'<line class="gl" x1="{pl}" x2="{w-pr}" y1="{y:.1f}" y2="{y:.1f}"/><text x="{pl-8}" y="{y+4:.1f}" text-anchor="end">{fmtv(step*g)}</text>'
    if band:
        pts=[(pl+iw/n*(i+.5),pt+ih-ih*band[1][i]/top) for i in range(n) if forecast_from is not None and i>=forecast_from-1]
        pts2=[(pl+iw/n*(i+.5),pt+ih-ih*band[0][i]/top) for i in range(n) if forecast_from is not None and i>=forecast_from-1]
        poly=' '.join(f'{x:.1f},{y:.1f}' for x,y in pts+pts2[::-1])
        o+=f'<polygon points="{poly}" fill="var(--c4)" opacity=".18"/>'
    for i in range(n):
        x=pl+iw/n*i+(iw/n-bw)/2;yb=pt+ih
        fc=forecast_from is not None and i>=forecast_from
        for ci,(col,vals) in enumerate(series):
            v=vals[i]
            if stack:
                hh=ih*v/top;yb-=hh
                o+=f'<rect x="{x:.1f}" y="{yb:.1f}" width="{bw:.1f}" height="{max(hh,0):.1f}" fill="{col}" opacity="{.5 if fc else 1}" {"stroke=\"var(--c3)\" stroke-dasharray=\"4 3\"" if fc else ""}/>'
            else:
                sw=bw/len(series);hh=ih*v/top
                o+=f'<rect x="{x+sw*ci:.1f}" y="{pt+ih-hh:.1f}" width="{sw-2:.1f}" height="{hh:.1f}" fill="{col}"/>'
        o+=f'<text x="{pl+iw/n*(i+.5):.1f}" y="{h-8}" text-anchor="middle">{labels[i]}</text>'
    if line:
        pts=' '.join(f'{pl+iw/n*(i+.5):.1f},{pt+ih-ih*v/top:.1f}' for i,v in enumerate(line[1]))
        o+=f'<polyline points="{pts}" fill="none" stroke="{line[0]}" stroke-width="2.5"/>'+''.join(f'<circle cx="{pl+iw/n*(i+.5):.1f}" cy="{pt+ih-ih*v/top:.1f}" r="3.5" fill="{line[0]}"/>' for i,v in enumerate(line[1]))
    if target is not None:
        y=pt+ih-ih*target[0]/top;o+=f'<line x1="{pl}" x2="{w-pr}" y1="{y:.1f}" y2="{y:.1f}" stroke="var(--c2)" stroke-width="2" stroke-dasharray="6 4"/><text x="{w-pr}" y="{y-6:.1f}" text-anchor="end">{target[1]}</text>'
    return o+'</svg>'
def spark(vals,w=190,h=40,col='var(--c1)'):
    lo,hi=min(vals),max(vals);rg=(hi-lo) or 1
    pts=[(2+(w-4)*i/(len(vals)-1),h-4-(h-8)*(v-lo)/rg) for i,v in enumerate(vals)]
    d=' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    x,y=pts[-1]
    return f'<svg class="sp" viewBox="0 0 {w} {h}" width="{w}" height="{h}" preserveAspectRatio="none"><polyline points="{d}" fill="none" stroke="{col}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{col}"/></svg>'
def heat(p):
    return 'h0' if p<0.20 else 'h1' if p<0.30 else 'h2' if p<0.40 else 'h3' if p<0.50 else 'h4'
def slider(pct,lo,hi,label,fmt=lambda v:f'{v:.0f}%'):
    f=(pct-lo)/(hi-lo)*100
    return (f'<div class="sl"><div style="flex:1"><div class="trk"><div class="fill" style="width:{f:.1f}%"></div><div class="th" style="left:{f:.1f}%"></div></div>'
            f'<div class="scale"><span>{fmt(lo)}</span><span>{fmt(hi)}</span></div></div><div class="val">{fmt(pct)}</div></div>')
ui.CSS+='.tb{position:relative}\n'
CSS=ui.CSS
ui.CSS+='.two>*{min-width:0}\n'
CSS=ui.CSS
