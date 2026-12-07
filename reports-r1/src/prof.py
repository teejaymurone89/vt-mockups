# Profitability (flagship). Example data only.
from rep import *
SYS=[('fa','Fire alarm','flame'),('sp','Sprinkler','droplets'),('se','Security / intrusion','shield'),('ac','Access control','key-round'),('cc','CCTV','cctv'),('mo','Monitoring','radio-tower'),('ot','Other','wrench')]
WK=[('sc','Service call'),('in','Inspection'),('ma','Maintenance agreement'),('ni','New installation'),('up','Upsell / add-on')]
RAW={'fa':[(31200,11600,4100),(42800,17900,1900),(14400,5200,700),(38500,13700,14900),(19300,6100,7600)],
'sp':[(9800,4300,1900),(28600,12400,1100),(6900,2700,400),(16200,6300,5900),(5400,2000,2100)],
'se':[(18500,7900,2800),None,(11800,4100,500),(21400,7600,9300),(12700,3900,5300)],
'ac':[(7200,3300,1500),None,(3100,1300,250),(24600,8100,12400),(8900,2500,4600)],
'cc':[(6100,2900,1100),None,(2400,1000,100),(19700,6200,10100),(7400,2100,3900)],
'mo':[(1900,1100,100),None,(31500,4200,5900),(3800,1300,1200),(4600,800,1100)],
'ot':[(5900,3200,1400),(3300,1700,100),(1200,700,50),(4000,1800,1500),(1500,700,400)]}
CELL={(s,w):RAW[s][i] for s,_,_ in SYS for i,(w,_) in enumerate(WK) if RAW[s][i]}
def agg(keys):
    r=l=p=0
    for k in keys: r+=CELL[k][0];l+=CELL[k][1];p+=CELL[k][2]
    return r,l,p
def gp(t): return t[0]-t[1]-t[2]
ALL=agg(CELL)
BYS={s:agg([k for k in CELL if k[0]==s]) for s,_,_ in SYS}
BYW={w:agg([k for k in CELL if k[1]==w]) for w,_ in WK}
SN={s:n for s,n,_ in SYS};SI={s:i for s,_,i in SYS};WN=dict(WK)
def tabs(active):
    t=[('Overview',None),('Service rate check',None),('Upsell',None),('Commission planner',None)]
    return '<div class="rtabs">'+''.join(f'<span class="{"on" if i==active else ""}">{n}</span>' for i,(n,_) in enumerate(t))+'</div>'
def pfilters(extra=None):
    return [daterange(),flt('Customer type','All types'),flt('Tech','All techs'),flt('Site','All sites')]
def stackrows(d,names,icons=None):
    items=sorted(d.items(),key=lambda kv:-gp(kv[1]))
    mx=max(v[0] for _,v in items)
    rows=[]
    for k,v in items:
        r,l,p=v;g=r-l-p
        rows.append((names[k],[('c1',g),('c3',l),('c2',p)],m(g),f'{g/r*100:.1f}%',icons[k] if icons else None))
    return hbars(rows,mx,lw=176,vw=134)
LG=legend([('c1','Gross profit'),('c3','Labor cost'),('c2','Parts cost')])
def overview(pad=False,dark=False):
    r,l,p=ALL;g=r-l-p
    k=kpis([('Revenue',m(r),delta(.081)+' vs prior period'),('Labor cost',m(l),pc(l/r)+' of revenue'),('Parts cost',m(p),pc(p/r)+' of revenue'),('Gross profit',m(g),delta(.047)+' vs prior period'),('Gross margin',pc(g/r),'Target 38.0%')])
    c1=card('By system type','Revenue split into labor, parts and what is left.',LG+stackrows(BYS,SN,SI))
    c2=card('By work type','Same split, by how the work was sold.',LG+stackrows(BYW,WN))
    # heat map
    hd='<th>System type</th>'+''.join(f'<th>{n}</th>' for _,n in WK)+'<th>All work</th>'
    rows=''
    order=sorted(SYS,key=lambda s:-gp(BYS[s[0]]))
    for s,n,i in order:
        cells=''
        for w,_ in WK:
            c=CELL.get((s,w))
            if c: g1=gp(c);cells+=f'<td class="c {heat(g1/c[0])}">{g1/c[0]*100:.0f}%<small>{m(g1)}</small></td>'
            else: cells+='<td class="c na">No work</td>'
        t=BYS[s];cells+=f'<td class="c {heat(gp(t)/t[0])}">{gp(t)/t[0]*100:.0f}%<small>{m(gp(t))}</small></td>'
        rows+=f'<tr><td><b style="display:inline-flex;align-items:center;gap:8px">{ic(i,16,"muted")}{n}</b></td>{cells}</tr>'
    tr='<tr><td><b>All systems</b></td>'+''.join(f'<td class="c {heat(gp(BYW[w])/BYW[w][0])}">{gp(BYW[w])/BYW[w][0]*100:.0f}%<small>{m(gp(BYW[w]))}</small></td>' for w,_ in WK)+f'<td class="c {heat(g/r)}">{g/r*100:.0f}%<small>{m(g)}</small></td></tr>'
    hl=('<div class="hmlg"><span>Margin</span>'+''.join(f'<i class="{c}"></i>' for c in ['h0','h1','h2','h3','h4'])+'<span>under 20%, 20 to 30, 30 to 40, 40 to 50, over 50. Select a cell for its tickets and quotes.</span></div>')
    c3=cardx('System type by work type','Gross margin and gross profit in each cell.',hl,f'<table class="rt hm"><thead><tr>{hd}</tr></thead><tbody>{rows}{tr}</tbody></table>',pad=False,cls='mb')
    # ranked
    ranked=sorted(CELL.items(),key=lambda kv:-gp(kv[1]))
    rr=[]
    for n,((s,w),v) in enumerate(ranked[:12],1):
        rr.append([str(n),f'<b>{SN[s]}</b>',WN[w],m(v[0]),m(v[1]),m(v[2]),f'<b>{m(gp(v))}</b>',f'<b>{gp(v)/v[0]*100:.1f}%</b>'])
    rest=ranked[12:];ro=agg([k for k,_ in rest])
    rr.append(['',f'{len(rest)} smaller combinations','',m(ro[0]),m(ro[1]),m(ro[2]),m(gp(ro)),f'{gp(ro)/ro[0]*100:.1f}%'])
    cols=[('#',''),('System type',''),('Work type',''),('Revenue','n'),('Labor cost','n'),('Parts cost','n'),('Gross profit','n'),('Margin','n')]
    c4=cardx('Ranked, most to least profitable','Every system and work combination by gross profit.',f'<span class="flt">{ic("filter",15)}<span class="k">Sort</span><b>Gross profit</b>{ic("chevron-down",15)}</span>',table(cols,rr,(['','All work','',m(r),m(l),m(p),m(g),pc(g/r)]),go=True),pad=False)
    body=head('Profitability','Where Northgate Fire &amp; Security makes its money: revenue less labor and parts.',fav=True)+tabs(0)+toolbar(pfilters())+k+f'<div class="two">{c1}{c2}</div>'+c3+c4+fn('Labor cost uses each tech cost rate. Parts cost is the unit cost saved on the ticket or quote.')
    return page(body,pad,dark)
# ---------- rate check
TIERS=[('Standard',135,570,46,80,26,64.20),('After hours',195,104,9,20,4,71.40),('Fire inspection',125,450,36,73,11,61.80),('Agreement member',110,308,28,59,34,63.00),('Government and local',95,194,29,67,18,62.40),('Hospital contract',118,139,15,24,6,64.80)]
TM=.30
def tier_calc():
    out=[]
    f=148600/sum((b+u+t+c)*cost for _,_,b,u,t,c,cost in TIERS)
    for n,rate,b,u,t,c,cost in TIERS:
        cost=round(cost*f,2);paid=b+u+t+c;eff=rate*b/paid;mg=eff-cost
        need=cost/(1-TM)/(b/paid)
        out.append(dict(n=n,rate=rate,b=b,u=u,t=t,c=c,cost=cost,paid=paid,eff=eff,mg=mg,mp=mg/eff,need=need,rev=rate*b))
    return out
TC=tier_calc()
def ratecheck():
    tb=sum(x['rev'] for x in TC);tp=sum(x['paid'] for x in TC);tbh=sum(x['b'] for x in TC);tcost=sum(x['cost']*x['paid'] for x in TC)
    eff=tb/tp;cost=tcost/tp
    low=[x for x in TC if x['mp']<TM]
    left=sum((x['need']-x['rate'])*x['b'] for x in low)
    k=kpis([('Effective rate',f'{m(eff,2)}/hr','Billed labor $ per paid hour'),('True cost',f'{m(cost,2)}/hr','Wage plus burden, all paid hours'),('Paid hours billed',pc(tbh/tp),f'{tp-tbh:,.0f} paid hrs not billed'),('Tiers under target',f'{len(low)} of {len(TC)}',f'Target margin {int(TM*100)}%'),('Gap to target',m(left),'Extra billed at suggested rates')])
    mx=max(x['paid'] for x in TC)
    rows=[(x['n'],[('c1',x['b']),('c4',x['u']),('c3',x['t']),('c2',x['c'])],f"{x['paid']:,.0f} hrs",pc(x['b']/x['paid'],0)+' billed') for x in TC]
    c1=card('Where a paid hour goes, by tier','Hours on tickets and driving, split by what happened to them.',legend([('c1','Billed'),('c4','Unbilled time'),('c3','Travel'),('c2','Callbacks (no charge)')])+hbars(rows,mx,lw=176,vw=190))
    rr=[]
    for x in TC:
        fl=fl2('Below cost','bad') if x['mg']<0 else fl2('Raise rate','warn') if x['mp']<TM else fl2('Healthy','ok')
        rr.append([f"<b>{x['n']}</b>",m(x['rate']),f"{x['b']:,.0f}",f"{x['paid']:,.0f}",f"<b>{m(x['eff'],2)}</b>",m(x['cost'],2),f"<b>{m(x['mg'],2)}</b>",f"{x['mp']*100:.1f}%",(m(x['need']) if x['mp']<TM else '<span class="muted">None needed</span>'),fl])
    cols=[('Rate tier',''),('Rate/hr','n'),('Billed hrs','n'),('Paid hrs','n'),('Effective/hr','n'),('True cost/hr','n'),('Margin/hr','n'),('Margin','n'),('Rate for target','n'),('Check','')]
    c2=cardx('Rate check by labor rate tier','Effective billed $/hr against true cost $/hr.',f'<span class="flt">{ic("target",15)}<span class="k">Target margin</span><b>{int(TM*100)}%</b>{ic("pencil",14)}</span>',table(cols,rr,go=False),pad=False,cls='mb')
    c3=card('How to read this','',f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;font-size:13.5px;line-height:1.6"><div><b>Effective rate</b> is billed labor dollars divided by every paid hour on tickets and driving: billed time, unbilled time, travel and no-charge callbacks. A $135 tier can earn far less per hour than $135.</div><div><b>True cost</b> is tech wage plus burden (payroll tax, benefits, vehicle). <b>Rate for target</b> is the tier rate that would reach the target margin at today&#8217;s billed share of hours.</div></div>')
    body=head('Profitability: service rate check','Is each labor rate tier earning more than it costs?',fav=False)+tabs(1)+toolbar(pfilters())+k+f'<div class="two w21" style="grid-template-columns:1fr">{c1}</div>'+c2+c3+fn('Cost rates are not stored per tech yet. This view uses the example company cost rates.')
    return page(body)
# ---------- upsell
UP_T=[('Jordan Reyes',31,19,9800,2950,3820),('Priya Nair',27,16,8100,2400,3350),('Marcus Bell',24,13,6900,2100,2900),('Elena Vasquez',22,11,5600,1650,2400),('Tom Okafor',18,7,3600,1150,1520),('Dana Whitfield',13,4,2200,760,980)]
UP_S=[('Sam Patel',38,17,14200,4200,6200),('Riley Chen',29,10,9400,2890,3830)]
def uprow(r):
    n,s,w,rev,l,p=r;g=rev-l-p
    return [f'<b>{n}</b>',str(s),str(w),f'{w/s*100:.0f}%',m(rev),m(l),m(p),f'<b>{m(g)}</b>',f'<b>{g/rev*100:.1f}%</b>']
def upsell():
    allr=UP_T+UP_S
    rev=sum(x[3] for x in allr);l=sum(x[4] for x in allr);p=sum(x[5] for x in allr);s=sum(x[1] for x in allr);w=sum(x[2] for x in allr)
    # keep tied to matrix upsell total
    k=kpis([('Upsell revenue',m(rev),delta(.113)+' vs prior period'),('Upsell gross profit',m(rev-l-p),'After labor and parts'),('Upsell margin',pc((rev-l-p)/rev),'Company margin '+pc(gp(ALL)/ALL[0])),('Win rate',pc(w/s,0),f'{w} won of {s} quotes'),('Share of revenue',pc(rev/ALL[0]),'Upsell and add-on work')])
    cols=[('Name',''),('Quotes','n'),('Won','n'),('Win rate','n'),('Revenue','n'),('Labor cost','n'),('Parts cost','n'),('Gross profit','n'),('Margin','n')]
    def tot(rs):
        return ['Total',str(sum(x[1] for x in rs)),str(sum(x[2] for x in rs)),f'{sum(x[2] for x in rs)/sum(x[1] for x in rs)*100:.0f}%',m(sum(x[3] for x in rs)),m(sum(x[4] for x in rs)),m(sum(x[5] for x in rs)),m(sum(x[3]-x[4]-x[5] for x in rs)),f'{sum(x[3]-x[4]-x[5] for x in rs)/sum(x[3] for x in rs)*100:.1f}%']
    t1=cardx('By tech','Quick Quote and deficiency quotes written in the field.',badge_src('Tech'),table(cols,[uprow(x) for x in UP_T],tot(UP_T),go=True),pad=False,cls='mb')
    t2=cardx('By salesperson','Office quotes and opportunities, credited to the salesperson.',badge_src('Sales credit'),table(cols,[uprow(x) for x in UP_S],tot(UP_S),go=True),pad=False,cls='mb')
    rows=sorted(allr,key=lambda x:-(x[3]-x[4]-x[5]))
    mx=max(x[3] for x in rows)
    hb=hbars([(x[0],[('c1' if x in UP_T else 'c2',x[3]-x[4]-x[5]),('c3',x[4]+x[5])],m(x[3]-x[4]-x[5]),f'{(x[3]-x[4]-x[5])/x[3]*100:.0f}% margin') for x in rows],mx,lw=150,vw=170)
    c3=card('Upsell gross profit by person','Dark bar is gross profit. Light bar is the labor and parts spent to earn it.',legend([('c1','Tech'),('c2','Salesperson'),('c3','Labor and parts cost')])+hb,cls='mb')
    body=head('Profitability: upsell','Revenue, margin and win rate for upsell and add-on work.')+tabs(2)+toolbar(pfilters())+k+t1+t2+c3+fn('A tech or salesperson gets credit through the quote owner and sale credit. Win rate counts quotes sent in the date range.')
    return page(body)
def badge_src(t): return f'<span class="fl2 neu">Credit: {t}</span>'
# ---------- commission planner
CT=[('Service-call upsell (Quick Quote)',1850,480,520),('Deficiency repair from an inspection',3200,1000,1150),('Add-on device during a visit',640,150,290),('Agreement sign-up, first year',2400,380,260)]
CS=[('New installation under $25,000',18400,6300,8100),('New installation $25,000 and over',64000,21000,28500),('Add-on to an existing install',7800,2100,3300),('Maintenance agreement, first year',4800,700,600)]
def comm_rows(rs,tm):
    out=[]
    for n,a,l,p in rs:
        left=a-l-p;mp=left/a;mx=max(0,mp-tm)
        st=fl2('No room','bad') if mx<=0 else fl2('Tight','warn') if mx<.08 else fl2('Room','ok')
        out.append([f'<b>{n}</b>',m(a),m(l),m(p),m(left),f'{mp*100:.1f}%',f'<b>{mx*100:.1f}%</b>',f'<b>{m(a*mx)}</b>',st])
    return out
def commission():
    cols=[('Sale type',''),('Avg sale','n'),('Labor','n'),('Parts','n'),('Margin left','n'),('Margin','n'),('Max commission','n'),('Max flat per sale','n'),('Check','')]
    def panel(title,desc,rs,tm,who):
        sl=f'<div style="padding:16px 18px;border-bottom:1px solid var(--bd);display:grid;grid-template-columns:260px 1fr;gap:26px;align-items:center"><div><div style="font-weight:700;font-size:14px">Target margin after commission</div><div class="muted" style="font-size:13px">Drag to see what you can afford to pay.</div></div>{slider(tm*100,10,60,"Target")}</div>'
        return cardx(title,desc,f'<span class="fl2 neu">{who}</span>',sl+table(cols,comm_rows(rs,tm)),pad=False,cls='mb')
    p1=panel('Field tech sales','Tech writes the quote in the field and the office schedules the work.',CT,.30,'Paid to: tech')
    p2=panel('Salesperson sales','Office quote or opportunity won by a salesperson.',CS,.20,'Paid to: salesperson')
    note=card('How the ceiling is worked out','',f'<div style="font-size:13.5px;line-height:1.6">Margin left = average sale minus labor minus parts. <b>Max commission</b> = margin % minus target margin %, as a share of the sale price. <b>Max flat per sale</b> = that share of the average sale. It is a ceiling, not a plan: VeraTracks does not store a commission plan yet.</div>')
    body=head('Profitability: commission planner','What each kind of sale can afford to pay in commission and still hit your target margin.')+tabs(3)+toolbar([daterange(),flt('Customer type','All types'),flt('Averages from','Won sales in range')],actions=False)+p1+p2+note+fn()
    return page(body)
# ---------- drill-down
DR=[('Quote','Q-3318','Dec 4','Harbor View Medical Offices','Main building','Priya Nair',4.50,3640,1170,1380),('Ticket','T-4821','Dec 3','Cedar Ridge Elementary','Gym wing','Jordan Reyes',3.50,2860,780,910),
 ('Quote','Q-3304','Nov 29','Lakeshore Hotel','Tower B','Sam Patel',6.00,2490,890,1010),('Ticket','T-4790','Nov 24','Riverside Credit Union','Branch 2','Marcus Bell',2.25,1740,520,590),
 ('Ticket','T-4766','Nov 19','Summit Storage','Office','Elena Vasquez',2.00,1380,430,470),('Quote','Q-3281','Nov 14','Westside Church','Sanctuary','Riley Chen',3.25,1210,400,430),
 ('Ticket','T-4733','Nov 9','Maple Dental Group','Suite 4','Tom Okafor',1.75,940,260,350),('Ticket','T-4702','Nov 3','Pine Street Apartments','Building A','Dana Whitfield',1.50,780,200,290)]
def drill():
    s,w='fa','up';R,L,P=CELL[(s,w)];G=R-L-P
    rr=[];sr=sum(x[7] for x in DR);sl=sum(x[8] for x in DR);sp_=sum(x[9] for x in DR);sh=sum(x[6] for x in DR)
    for t,no,d,cu,si,te,h,r,l,p in DR:
        rr.append([fl2(t,'neu'),f'<b>{no}</b>',d,f'{cu}<span class="sub">{si}</span>',te,hrs(h),m(r),m(l),m(p),f'<b>{m(r-l-p)}</b>',f'{(r-l-p)/r*100:.0f}%'])
    n_more=64
    rr.append(['','',f'{n_more} more','','','',m(R-sr),m(L-sl),m(P-sp_),m((R-sr)-(L-sl)-(P-sp_)),f'{((R-sr)-(L-sl)-(P-sp_))/(R-sr)*100:.0f}%'])
    cols=[('Type',''),('Number',''),('Date',''),('Customer and site',''),('Tech or owner',''),('Hours','n'),('Revenue','n'),('Labor','n'),('Parts','n'),('Gross profit','n'),('Margin','n')]
    k=kpis([('Revenue',m(R),'Fire alarm, upsell and add-on'),('Labor cost',m(L),pc(L/R)),('Parts cost',m(P),pc(P/R)),('Gross profit',m(G),'Across 72 tickets and quotes'),('Gross margin',pc(G/R),f'Company {pc(gp(ALL)/ALL[0])}')])
    crumbs=f'<div style="display:flex;align-items:center;gap:8px;font-size:13.5px;color:var(--sub);margin-bottom:14px"><span>Profitability</span>{ic("chevron-right",14)}<span>Overview</span>{ic("chevron-right",14)}<b style="color:var(--tx)">Fire alarm, upsell and add-on</b></div>'
    body=head('Fire alarm: upsell and add-on','Every ticket and quote behind this number.')+crumbs+toolbar(pfilters())+k+card('Tickets and quotes','Select a row to open the ticket or quote.',table(cols,rr,['','Total','','','',hrs(sh+37.5),m(R),m(L),m(P),m(G),pc(G/R)],go=True),pad=False)+fn()
    return page(body)
