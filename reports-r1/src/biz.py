# Business (owner-level) reports. Example data only.
from rep import *
import prof
from prof import ALL,gp,UP_T,UP_S
TECHS=['Jordan Reyes','Priya Nair','Marcus Bell','Elena Vasquez','Tom Okafor','Dana Whitfield']
WORKED=[431.5,415.0,388.25,402.5,372.0,340.75]; BILL=[331.5,320.25,286.0,307.75,268.5,251.0]
TRAVEL=[58.5,52.25,60.0,48.75,55.25,48.25]
MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
REV=[112.0,116.4,121.3,118.7,127.1,131.5,128.2,134.0,137.9,142.6,139.8,25.4]
PREV=[103.5,106.2,110.1,109.8,116.0,120.9,119.4,122.6,127.5,131.2,130.4,133.8]
GPM=[.372,.376,.381,.386,.394,.38,.389,.395,.392,.387,.384]
MRR=23770
def srcchip(t,k='neu'): return fl2(t,k)
def bfilters(extra=None): return [daterange()]+(extra or [])
def bhead(t,s,fav=False): return head(t,s,fav)
def tilelink(name): return f'<div class="lk"><span>{name}</span>{ic("arrow-right",16)}</div>'
# ---------------- 1 Owner dashboard
def owner(pad=False,dark=False):
    R,L,P=ALL;G=R-L-P
    tiles=[('Revenue','banknote',mk(R*1.0),delta(.081)+' vs prior period',REV[:11],'Revenue trend and forecast'),
     ('Gross profit','scale',mk(G),pc(G/R)+' margin',[a*b for a,b in zip(REV[:11],GPM)],'Profitability'),
     ('Recurring revenue (MRR)','repeat',mk(MRR),'+$610 net new this period',[21.3,21.5,21.7,21.95,22.1,22.3,22.54,22.81,23.02,23.3,23.16],'Recurring revenue'),
     ('Cash collected','wallet',mk(396300),'DSO 40.9 days',[124.9,129.6,127.1,133.7,136.2,141.0,118.0,126.5,128.8,131.0,133.2],'Cash and AR'),
     ('AR over 60 days','hourglass',mk(23630),'12.7% of $186.4k open',[17.2,18.4,16.9,19.8,21.5,20.7,22.9,23.6,22.8,24.1,23.6],'Cash and AR'),
     ('Unbilled completed work','receipt-text',mk(38740),'38 tickets, oldest 19 days',[21.4,24.8,22.9,28.3,31.0,29.6,33.4,35.1,36.8,37.2,38.7],'Cash and AR'),
     ('Backlog, sold not done','layers',mk(212340),'About 9.1 weeks of work',[158,166,171,180,186,191,195,201,206,209,212],'Backlog'),
     ('Weighted pipeline','target',mk(109820),'Open pipeline $401.4k',[84,88,91,95,97,99,102,104,106,108,110],'Sales pipeline forecast'),
     ('Labor cost, % of revenue','percent','35.8%','Target 33.0%',[36.8,36.2,35.9,36.4,35.5,34.9,35.6,35.2,35.4,35.9,36.0],'Labor and overtime cost'),
     ('Top 10 customers, share','users','59.5%','Largest customer 11.1%',[56.2,56.8,57.1,57.6,58.0,58.3,58.8,59.0,59.2,59.4,59.5],'Customer profitability'),
     ('Customer retention, 12 mo','user-check','92.4%','4 accounts lost this period',[94.1,93.9,93.5,93.2,92.8,93.4,93.9,93.1,92.6,92.9,92.4],'Customer retention'),
     ('Tech utilization, worked','gauge','75.3%','2,350 of 3,120 hours',[71.0,72.4,73.8,72.9,74.0,75.2,74.6,75.9,75.1,74.8,75.3],'Tech utilization')]
    o=''
    for k,i,v,d,sv,l in tiles:
        o+=f'<div class="ot"><div class="k">{ic(i,17)}{k}</div><div class="v">{v}</div><div class="d">{d}</div>{spark(sv,200,40)}{tilelink(l)}</div>'
    att=[('triangle-alert','4 invoices are over 90 days old','Granite Peak Warehouse, Pine Street Apartments, Westside Church. $9,400 in total.'),
         ('repeat','9 agreements end in the next 30 days','3 do not auto-renew. $2,640 a month at stake.'),
         ('scale','Government and local rate tier is below cost','Effective $59.84/hr against $62.01/hr true cost.'),
         ('clipboard-check','11 inspections are overdue','Fire alarm and sprinkler, 6 customers.'),
         ('receipt-text','9 completed tickets sent for billing by a tech','Waiting on office review, $12,870.')]
    ao=''.join(f'<div class="att"><span class="ai">{ic(i,18)}</span><div class="am"><b>{t}</b><span>{d}</span></div>{ic("chevron-right",18,"muted")}</div>' for i,t,d in att)
    labs=MON[3:11];rv=REV[3:11]
    gpv=[a*b for a,b in zip(rv,GPM[3:11])]
    ch=cols_chart(labs,[('var(--c1)',gpv),('var(--c3)',[a-b for a,b in zip(rv,gpv)])],w=450 if not pad else 860,h=220,fmtv=lambda v:f'${v:.0f}k')
    c1=card('Revenue and gross profit by month','Dark is gross profit, light is labor and parts.',legend([('c1','Gross profit'),('c3','Labor and parts')])+ch)
    c2=card('Needs attention','Counts from the reports below. Select one to open it.',ao,pad=False)
    body=head('Owner dashboard','How the business is doing: money in, money owed, work ahead and the people doing it.',fav=True)+toolbar(bfilters(),actions=True)+f'<div class="odash">{o}</div><div class="two">{c1}{c2}</div>'+fn('Every tile is a live number from the report it links to.')
    return page(body,pad,dark)
# ---------------- 2 Revenue trend and forecast
FC=[('Dec',24.0,38.4,14.2,49.8),('Jan',24.1,31.6,16.8,47.3),('Feb',24.3,28.2,21.4,50.7),('Mar',24.6,22.9,29.7,54.0)]
def trend():
    FCt=[(a,round(b+c+d+e,1)) for a,b,c,d,e in FC]
    labs=MON[3:11]+[f[0] for f in FCt]
    vals=REV[3:11]+[f[1] for f in FCt]
    band=([0]*7+[REV[10]]+[v*.93 for _,v in FCt],[0]*7+[REV[10]]+[v*1.07 for _,v in FCt])
    ch=cols_chart(labs,[('var(--c1)',vals)],w=950,h=260,fmtv=lambda v:f'${v:.0f}k',forecast_from=8,band=(band[0],band[1]))
    ytd=sum(REV[:11])+REV[11];pytd=sum(PREV[:11])+23.4
    k=kpis([('Revenue, range',mk(414600),delta(.081)+' vs prior period'),('Year to date',f'${ytd/1000:.2f}M',delta(ytd/pytd-1)+' vs last year'),('Next 3 months',mk(sum(f[1] for f in FCt[1:])*1000),'Forecast, Jan to Mar'),('Recurring share',pc(71300/414600),'Of revenue in range'),('Forecast range','+/- 7%','Low and high band')])
    c1=card('Monthly revenue and forecast','Solid bars are billed revenue. Hatched bars are forecast, shaded band is low to high.',legend([('c1','Billed revenue'),('cf','Forecast')])+ch)
    rows=[]
    act=[('Jul',55.0,49.8,23.4),('Aug',57.2,53.2,23.6),('Sep',59.0,55.2,23.7),('Oct',61.2,57.6,23.8),('Nov',60.1,55.9,23.8)]
    for i,(mo,s,ins,rc) in enumerate(act):
        mi=MON.index(mo);t=s+ins+rc
        rows.append([f'<b>{mo} 2026</b>',fl2('Billed','neu'),f'${s:.1f}k',f'${ins:.1f}k',f'${rc:.1f}k',f'<b>${t:.1f}k</b>',f'${PREV[mi]:.1f}k',delta(t/PREV[mi]-1)])
    cols=[('Month',''),('Basis',''),('Service and inspections','n'),('Installs and upsell','n'),('Recurring','n'),('Total','n'),('Same month last year','n'),('Change','n')]
    t1=card('Billed months','',table(cols,rows),pad=False,cls='mb')
    fr=[]
    for (mo,rc,bl,pi,rr),(_,tot) in zip(FC,FCt):
        fr.append([f'<b>{mo} {"2026" if mo=="Dec" else "2027" if mo!="Dec" else ""}</b>'+('<span class="sub">$25.4k billed so far</span>' if mo=='Dec' else ''),f'${rc:.1f}k',f'${bl:.1f}k',f'${pi:.1f}k',f'${rr:.1f}k',f'<b>${tot:.1f}k</b>',f'${tot*.93:.1f}k to ${tot*1.07:.1f}k'])
    cols2=[('Month',''),('Recurring (agreements, monitoring)','n'),('Backlog scheduled','n'),('Weighted pipeline','n'),('Run-rate service','n'),('Forecast','n'),('Low to high','n')]
    t2=card('Forecast build','Recurring plus scheduled backlog plus weighted pipeline plus a run-rate for walk-in service work.',table(cols2,fr),pad=False)
    body=bhead('Revenue trend and forecast','Billed revenue by month and where the next four months are headed.')+toolbar(bfilters([flt('Group by','Month'),flt('Compare to','Same period last year')]))+k+c1.replace('class="card "','class="card mb"')+t1+t2+fn('Forecast is a plan, not a promise. Pipeline weights are set in Settings (needs new data).')
    return page(body)
# ---------------- 3 Recurring revenue
def recurring():
    tot=[21.30,21.48,21.70,21.95,22.10,22.30,22.54,22.81,23.02,23.30,23.16,23.77]
    labs=["Dec","Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Dec 6"]
    mon=[round(v*.4417,2) for v in tot];agr=[round(v-a,2) for v,a in zip(tot,mon)]
    ch=cols_chart(labs,[('var(--c1)',agr),('var(--c2)',mon)],w=450,h=240,fmtv=lambda v:f'${v:.0f}k',ymax=28)
    k=kpis([('MRR',m(MRR),'Agreements $13,270, monitoring $10,500'),('ARR',m(MRR*12),'MRR times 12'),('Net new MRR','+$610','This period'),('Gross MRR churn',pc(950/23160),'$950 lost of $23,160 start'),('Renewing, next 90 days',m(9680),'35 agreements, monthly rate')])
    c1=card('MRR by month','Live agreements by monthly rate. Monitoring is the part from monitoring accounts.',legend([('c1','Agreements'),('c2','Monitoring accounts')])+ch)
    br=[('Start of period',[('c3',23160)],'$23,160','Sep 7'),('New agreements',[('c5',1240)],'+$1,240','7 agreements'),('Rate increases',[('c5',320)],'+$320','Escalations'),('Downgrades',[('c4',260)],'-$260','3 agreements'),('Cancelled',[('c2',690)],'-$690','5 agreements'),('End of period',[('c1',23770)],'$23,770','Dec 6')]
    c2=card('MRR movement','What changed since the start of the date range.',hbars(br,24000,lw=150,vw=190))
    rows=[['Next 30 days','9','$2,640','6','<span class="fl2 warn">3 not auto-renew</span>'],['31 to 60 days','12','$3,150','10','<span class="fl2 warn">2 not auto-renew</span>'],['61 to 90 days','14','$3,890','13','<span class="fl2 ok">1 not auto-renew</span>']]
    t0=card('Renewals in the next 30, 60 and 90 days','Live agreements by end of current term.',table([('Window',''),('Agreements','n'),('Monthly rate','n'),('Auto-renew','n'),('Watch','')],rows,['Total','35',m(9680),'29','6 not auto-renew']),pad=False,cls='mb')
    ag=[('EX-40121','Harbor View Medical Offices','Main building','Monitoring + inspection',612,'Dec 14, 2026',8,True,'Active'),('EX-40187','Cedar Ridge Elementary','Gym wing','Inspection plan',340,'Dec 19, 2026',13,True,'Active'),('EX-40233','Pine Street Apartments','Building A','Monitoring',185,'Dec 21, 2026',15,False,'Active'),('EX-40098','Westside Church','Sanctuary','Full service',420,'Dec 28, 2026',22,False,'Cancelling'),('EX-40310','Summit Storage','Office','Monitoring',140,'Jan 3, 2027',28,True,'Active'),('EX-40344','Riverside Credit Union','Branch 2','Monitoring + inspection',575,'Jan 11, 2027',36,True,'Active'),('EX-40402','Granite Peak Warehouse','Dock office','Inspection plan',290,'Jan 18, 2027',43,False,'Active'),('EX-40455','Lakeshore Hotel','Tower B','Full service',880,'Jan 26, 2027',51,True,'Active')]
    rr=[[f'<b>{a}</b>',f'{c}<span class="sub">{s}</span>',t,m(r),d,str(n),fl2('Yes','ok') if ar else fl2('No','warn'),fl2(st,'bad' if st=='Cancelling' else 'neu')] for a,c,s,t,r,d,n,ar,st in ag]
    cols=[('Account',''),('Customer and site',''),('Type',''),('Monthly rate','n'),('Term ends',''),('Days left','n'),('Auto-renew',''),('Status','')]
    t1=card('Next to renew','Select a row to open the agreement.',table(cols,rr,go=True),pad=False)
    body=bhead('Recurring revenue','Agreements and monitoring: MRR, ARR, renewals and churn. Includes the old Monitoring MRR report.',fav=False)+toolbar(bfilters([flt('Type','All types'),flt('Customer type','All types'),flt('Status','Active and cancelling')]))+k+f'<div class="two">{c1}{c2}</div>'+t0+t1+fn('Money is visible to Admin and Manager.')
    return page(body)
# ---------------- 4 Customer profitability
CUS=[('Harbor View Medical Offices','Healthcare',46200,15300,11100),('Cedar Ridge Elementary','Education',38900,12100,9700),('Lakeshore Hotel','Hospitality',31400,11600,8300),('Riverside Credit Union','Financial',27800,8400,5900),('Summit Storage','Commercial',23100,7800,6800),('Granite Peak Warehouse','Industrial',20700,7100,7900),('Westside Church','Religious',17900,5100,4300),('Pine Street Apartments','Multifamily',15600,5600,3700),('Oak Park Library','Government',13400,7100,3200),('Maple Dental Group','Healthcare',11500,3300,2300)]
def customers():
    R,L,P=ALL;T=R
    tr=sum(c[2] for c in CUS);tl=sum(c[3] for c in CUS);tp=sum(c[4] for c in CUS)
    k=kpis([('Top 10 share',pc(tr/T),'Of revenue in range'),('Largest customer',pc(CUS[0][2]/T),CUS[0][0]),('Customers billed','94','In date range'),('Under 25% margin','7','Customers, see Low margin'),('Top 10 margin',pc((tr-tl-tp)/tr),'Company '+pc(gp(ALL)/R))])
    mx=CUS[0][2]
    hb=hbars([(c[0],[('c1' if (c[2]-c[3]-c[4])/c[2]>=.25 else 'c2',c[2])],m(c[2]),pc(c[2]/T)) for c in CUS],mx,lw=210,vw=140)
    c1=card('Top 10 customers by revenue','Terracotta bars have margin under 25%.',legend([('c1','Margin 25% or more'),('c2','Margin under 25%')])+hb)
    cum=[sum(c[2] for c in CUS[:n]) for n in (1,5,10)]+[323200,414600]
    cc=hbars([('Largest customer',[('c1',cum[0])],pc(cum[0]/T),m(cum[0])),('Top 5',[('c1',cum[1])],pc(cum[1]/T),m(cum[1])),('Top 10',[('c1',cum[2])],pc(cum[2]/T),m(cum[2])),('Top 25',[('c1',cum[3])],pc(cum[3]/T),m(cum[3])),('All 94',[('c3',cum[4])],'100%',m(cum[4]))],T,lw=140,vw=170)
    c2=card('Concentration','How much of revenue sits with the biggest accounts.',cc)
    rows=[];run=0
    for i,(n,t,r,l,p) in enumerate(CUS,1):
        g=r-l-p;run+=r
        rows.append([str(i),f'<b>{n}</b>',t,m(r),m(l),m(p),f'<b>{m(g)}</b>',f'<b>{g/r*100:.1f}%</b>',pc(r/T),pc(run/T)])
    oth=(T-tr,L-tl,P-tp);og=oth[0]-oth[1]-oth[2]
    rows.append(['','84 other customers','',m(oth[0]),m(oth[1]),m(oth[2]),m(og),f'{og/oth[0]*100:.1f}%',pc(oth[0]/T),'100.0%'])
    cols=[('#',''),('Customer',''),('Type',''),('Revenue','n'),('Labor','n'),('Parts','n'),('Gross profit','n'),('Margin','n'),('Share','n'),('Cumulative','n')]
    t1=card('Customers ranked by revenue','Select a customer for their tickets, quotes and invoices.',table(cols,rows,['','All customers','',m(T),m(L),m(P),m(T-L-P),pc((T-L-P)/T),'100.0%',''],go=True),pad=False)
    body=bhead('Customer profitability and concentration','Which customers carry the business, and which ones cost more than they earn.')+toolbar(bfilters([flt('Customer type','All types'),flt('Site','All sites')]))+k+f'<div class="two">{c1}{c2}</div>'+t1+fn('Margin uses tech cost rate and part cost, same as Profitability.')
    return page(body)
# ---------------- 5 Cash and AR
AR_B=[('Current',92300,41),('1 to 30 days late',41850,27),('31 to 60 days late',28640,14),('61 to 90 days late',14230,7),('Over 90 days late',9400,4)]
ARC=[('Lakeshore Hotel',[18400,9200,6100,3800,0],68,'Dec 1'),('Harbor View Medical Offices',[21600,8400,0,0,0],27,'Dec 3'),('Granite Peak Warehouse',[9300,6800,7900,5200,4600],118,'Oct 20'),('Pine Street Apartments',[4100,3950,4200,3400,3100],104,'Oct 29'),('Cedar Ridge Elementary',[14900,2100,0,0,0],33,'Nov 24'),('Summit Storage',[6400,3300,2800,0,0],49,'Nov 18'),('Westside Church',[2600,1500,3640,1830,1700],97,'Nov 2'),('Riverside Credit Union',[7200,2400,0,0,0],30,'Nov 30'),('Oak Park Library',[3800,1950,2300,0,0],52,'Nov 12')]
def cashar():
    tot=sum(b[1] for b in AR_B);dso=tot/414600*91
    k=kpis([('AR outstanding',m(tot),'93 open invoices'),('Over 60 days',m(23630),pc(23630/tot)+' of AR'),('DSO',f'{dso:.1f} days','AR / revenue x 91 days'),('Cash collected',m(396300),delta(.062)+' vs prior period'),('Unbilled completed work',m(38740),'38 tickets, oldest 19 days')])
    ag=hbars([(n,[('c1' if i<2 else 'c4' if i==2 else 'c2',v)],m(v),f'{c} inv') for i,(n,v,c) in enumerate(AR_B)],92300,lw=160,vw=150)
    c1=card('AR aging','Open invoice balance by days past due.',ag)
    bil=[131.5,128.2,134.0,137.9,142.6,139.8];col=[124.9,129.6,127.1,133.7,136.2,141.0]
    ch=cols_chart(['Jun','Jul','Aug','Sep','Oct','Nov'],[('var(--c1)',bil),('var(--c5)',col)],w=450,h=220,fmtv=lambda v:f'${v:.0f}k',stack=False,ymax=160)
    c2=card('Billed and collected by month','',legend([('c1','Billed'),('c5','Collected')])+ch)
    rows=[];sums=[0]*5
    for n,b,old,lp in ARC:
        for i,v in enumerate(b): sums[i]+=v
        rows.append([f'<b>{n}</b>']+[m(v) if v else '<span class="muted">-</span>' for v in b]+[f'<b>{m(sum(b))}</b>',f'{old} days',lp])
    oth=[AR_B[i][1]-sums[i] for i in range(5)]
    rows.append(['85 other customers']+[m(v) if v else '-' for v in oth]+[m(sum(oth)),'',''])
    cols=[('Customer',''),('Current','n'),('1 to 30','n'),('31 to 60','n'),('61 to 90','n'),('Over 90','n'),('Total','n'),('Oldest invoice','n'),('Last payment','n')]
    t1=card('Receivables by customer','Select a customer to see invoices and record a payment.',table(cols,rows,['All customers']+[m(b[1]) for b in AR_B]+[m(tot),'','']),pad=False,cls='mb')
    UN=[('T-4833','Lakeshore Hotel','Dec 4','Jordan Reyes',3.5,'Office',3860,2),('T-4829','Granite Peak Warehouse','Dec 3','Priya Nair',5.25,'Bill customer (tech)',2940,3),('T-4822','Harbor View Medical Offices','Dec 2','Marcus Bell',2.75,'Office',2480,4),('T-4810','Cedar Ridge Elementary','Nov 30','Elena Vasquez',4.0,'Bill customer (tech)',2150,6),('T-4795','Summit Storage','Nov 26','Tom Okafor',2.0,'Bill customer (tech)',1780,10),('T-4781','Riverside Credit Union','Nov 24','Dana Whitfield',1.75,'Office',1420,12),('T-4770','Pine Street Apartments','Nov 17','Jordan Reyes',1.5,'Bill customer (tech)',1215,19)]
    ur=[[f'<b>{a}</b>',b,c,d,hrs(h),e if e=='Office' else f'<span class="fl2 warn">{e}</span>',m(v),f'{a2} days'] for a,b,c,d,h,e,v,a2 in UN]
    rest=38740-sum(u[6] for u in UN)
    ur.append(['','31 more tickets','','','','',m(rest),''])
    t2=card('Unbilled completed work','Done tickets with no invoice yet. Includes tickets a tech sent for billing with Bill customer.',table([('Ticket',''),('Customer',''),('Completed',''),('Tech',''),('Hours','n'),('Sent for billing by',''),('Estimated amount','n'),('Waiting','n')],ur,['','Total','','','','',m(38740),''],go=True),pad=False)
    body=bhead('Cash and AR','What you are owed, how fast it comes in, and work done but not yet billed. Includes the old AR aging and Unbilled work reports.')+toolbar(bfilters([flt('Customer type','All types'),flt('Customer','All customers')]))+k+f'<div class="two">{c1}{c2}</div>'+t1+t2+fn('Aging is as of today, Dec 6, 2026. Money is visible to Admin and Manager.')
    return page(body)
# ---------------- 6 Backlog
def backlog():
    st=[('Accepted, not scheduled',71800,14,'c2'),('Scheduled',88600,19,'c1'),('In progress, remaining',31240,6,'c3'),('Waiting on parts',12900,4,'c4'),('Waiting on customer',7800,3,'c4')]
    tot=sum(s[1] for s in st)
    k=kpis([('Backlog, sold not done',m(tot),'46 jobs'),('Not yet scheduled',m(71800),'14 jobs, 33.8% of backlog'),('Weeks of work','9.1','1,640 hrs at 180 hrs a week'),('Average age','23 days','Since the quote was accepted'),('Oldest','74 days','Q-3102, Granite Peak Warehouse')])
    c1=card('By status','Value still to be done and billed.',hbars([(n,[(c,v)],m(v),f'{j} jobs') for n,v,j,c in st],72000,lw=190,vw=170))
    sy=[('Fire alarm',78400,'flame'),('Access control',33800,'key-round'),('Security / intrusion',31200,'shield'),('Sprinkler',29600,'droplets'),('CCTV',24100,'cctv'),('Other',9040,'wrench'),('Monitoring',6200,'radio-tower')]
    c2=card('By system type','',hbars([(n,[('c1',v)],m(v),'') for n,v,i in sy],78400,lw=170,vw=120))
    BL=[('Q-3102','Granite Peak Warehouse','Dock office','Access control','Sep 23',24800,24800,'Accepted, not scheduled','Needs date','74','Sam Patel'),('Q-3188','Lakeshore Hotel','Tower B','Fire alarm','Oct 14',38400,38400,'Scheduled','Dec 14','53','Riley Chen'),('Q-3204','Harbor View Medical Offices','Main building','Sprinkler','Oct 22',17900,8950,'In progress','Dec 9','45','Sam Patel'),('Q-3237','Cedar Ridge Elementary','Gym wing','CCTV','Nov 3',22600,22600,'Waiting on parts','Parts due Dec 11','33','Riley Chen'),('Q-3251','Riverside Credit Union','Branch 2','Security / intrusion','Nov 9',13200,13200,'Scheduled','Dec 16','27','Sam Patel'),('Q-3290','Westside Church','Sanctuary','Fire alarm','Nov 18',9400,9400,'Waiting on customer','Access date','18','Jordan Reyes'),('Q-3311','Summit Storage','Office','Access control','Nov 30','6800',6800,'Accepted, not scheduled','Needs date','6','Priya Nair')]
    rows=[]
    for q,c,s,sy2,d,v,rem,stt,sch,age,o in BL:
        v=int(v);fk='bad' if 'not scheduled' in stt else 'warn' if 'Waiting' in stt else 'ok' if stt=='Scheduled' else 'neu'
        rows.append([f'<b>{q}</b>',f'{c}<span class="sub">{s}</span>',sy2,d,m(v),m(rem),fl2(stt,fk),sch,f'{age} d',o])
    r0=sum(r[6] for r in BL if True);shown=sum(int(r[6]) for r in BL)
    rows.append(['','39 more jobs','','','','',m(tot-shown),'','',''])
    cols=[('Quote',''),('Customer and site',''),('System',''),('Sold',''),('Quote total','n'),('Remaining','n'),('Status',''),('Scheduled','') ,('Age','n'),('Owner','')]
    t1=card('Sold jobs not yet done','Accepted quotes with work left. Oldest first.',table(cols,rows,['','Total','','','','',m(tot),'','','']),pad=False)
    body=bhead('Backlog: sold but not done','Accepted work still to do and bill, so you can see how full the next weeks are.')+toolbar(bfilters([flt('Status','All'),flt('System type','All systems'),flt('Owner','All')]))+k+f'<div class="two">{c1}{c2}</div>'+t1+fn('Remaining value for jobs with milestone billing needs new data.')
    return page(body)
# ---------------- 7 Pipeline forecast
def pipeline():
    stg=[('Opportunity',138500,21,.10),('Quote draft',64200,12,.20),('Awaiting approval',41900,8,.30),('Sent to customer',156800,26,.45)]
    open_=sum(s[1] for s in stg);wt=sum(s[1]*s[3] for s in stg)
    sent=135+64+52;won=70+29+21
    k=kpis([('Open pipeline',m(open_),'67 quotes and opportunities'),('Weighted pipeline',m(wt),pc(wt/open_)+' of open value'),('Win rate, 90 days',pc(won/sent,0),f'{won} won of {sent} sent'),('Average days to close','19','Sent to accepted'),('Expected in December',m(37200),'Weighted, by expected close')])
    rows=[(f'{n} <small style="color:var(--mu)">({int(p*100)}%)</small>',[('c1',v*p),('c3',v-v*p)],m(v),f'{m(v*p)} weighted') for n,v,j,p in stg]
    c1=card('By stage','Dark part is the weighted value, light part is the rest.',legend([('c1','Weighted'),('c3','Not yet counted')])+hbars(rows,160000,lw=190,vw=250))
    ow=[('Sam Patel',148200,64,29,9820),('Riley Chen',96400,52,21,7240)]+[(UP_T[i][0],[38400,32100,27300,22600,18900,11300][i],UP_T[i][1],UP_T[i][2],[3120,2860,2540,2260,2010,1480][i]) for i in range(6)]
    f=wt/sum(o[1] for o in ow+[('x',6200)])
    rr=[];used=0
    for i,(n,o,s,w,a) in enumerate(ow):
        wv=round(o*f,-1);used+=wv
        rr.append([f'<b>{n}</b>',m(o),m(wv),str(s),str(w),f'<b>{w/s*100:.0f}%</b>',m(a)])
    rr.append(['Unassigned',m(6200),m(wt-used),'','','',''])
    c2=card('By owner: tech and sales credit','Open value and win rate for each person who owns a quote.',table([('Owner',''),('Open','n'),('Weighted','n'),('Sent, 90 d','n'),('Won','n'),('Win rate','n'),('Avg won','n')],rr,['All owners',m(open_),m(wt),str(sent),str(won),pc(won/sent,0),'']),pad=False)
    TQ=[('Q-3345','Lakeshore Hotel','Sam Patel','Sent',48500,.45,'Dec 18'),('Q-3338','Harbor View Medical Offices','Riley Chen','Sent',36200,.45,'Dec 12'),('O-0212','Granite Peak Warehouse','Sam Patel','Opportunity',29000,.10,'Jan 20'),('Q-3351','Cedar Ridge Elementary','Riley Chen','Awaiting approval',24800,.30,'Dec 22'),('Q-3329','Riverside Credit Union','Sam Patel','Sent',19400,.45,'Dec 10'),('Q-3357','Summit Storage','Priya Nair','Quote draft',14900,.20,'Dec 15'),('Q-3341','Westside Church','Jordan Reyes','Sent',9800,.45,'Dec 9')]
    tr=[[f'<b>{a}</b>',b,c,fl2(d,'neu'),m(v),f'{int(p*100)}%',m(v*p),e] for a,b,c,d,v,p,e in TQ]
    t1=card('Largest open items','Quotes from the quote list and opportunities.',table([('Number',''),('Customer',''),('Owner',''),('Stage',''),('Amount','n'),('Probability','n'),('Weighted','n'),('Expected close','n')],tr,go=True),pad=False)
    body=bhead('Sales pipeline forecast','Open quotes and opportunities weighted by how likely they are to close. Includes the quote pipeline and win rate.')+toolbar(bfilters([flt('Owner','All'),flt('Credit by','Quote owner'),flt('System type','All systems')]))+k+f'<div class="two" style="grid-template-columns:1fr">{c1}</div>'+c2.replace('class="card "','class="card mb"')+t1+fn('Stage probabilities are an assumption you set. They are not stored in VeraTracks yet.')
    return page(body)
# ---------------- 8 Revenue and GP per tech
TR=[76800,68900,61500,63100,51400,40500];TL=[27900,26100,24800,25600,23100,21100];TP=[20500,17900,16200,16300,15100,11000]
def pertech():
    R,L,P=ALL
    k=kpis([('Tech revenue',m(sum(TR)),'Attributed by time on each ticket'),('Tech gross profit',m(sum(TR)-sum(TL)-sum(TP)),pc((sum(TR)-sum(TL)-sum(TP))/sum(TR))+' margin'),('Revenue per paid hour',f'{m(sum(TR)/sum(WORKED),2)}','Worked hours, all techs'),('Gross profit per paid hour',f'{m((sum(TR)-sum(TL)-sum(TP))/sum(WORKED),2)}','Worked hours, all techs'),('Billed without a tech',m(52400),'Recurring and monitoring fees')])
    rows=[]
    order=sorted(range(6),key=lambda i:-(TR[i]-TL[i]-TP[i]))
    for i in order:
        g=TR[i]-TL[i]-TP[i]
        rows.append([f'<b>{TECHS[i]}</b>',hrs(BILL[i]),m(TR[i]),m(TL[i]),m(TP[i]),f'<b>{m(g)}</b>',f'<b>{g/TR[i]*100:.1f}%</b>',m(TR[i]/WORKED[i],2),m(g/WORKED[i],2)])
    rows.append(['Not tied to a tech','',m(52400),m(0),m(7200),m(45200),'86.3%','',''])
    cols=[('Tech',''),('Billable hrs','n'),('Revenue','n'),('Labor cost','n'),('Parts cost','n'),('Gross profit','n'),('Margin','n'),('Revenue / hr','n'),('Profit / hr','n')]
    t1=card('Revenue and gross profit per tech','Select a tech for their tickets and quotes.',table(cols,rows,['All',hrs(sum(BILL)),m(R),m(L),m(P),m(R-L-P),pc((R-L-P)/R),'',''],go=True),pad=False)
    hb=hbars([(TECHS[i],[('c1',TR[i]-TL[i]-TP[i]),('c3',TL[i]+TP[i])],m(TR[i]-TL[i]-TP[i]),f'{(TR[i]-TL[i]-TP[i])/TR[i]*100:.0f}%') for i in order],max(TR),lw=150,vw=150)
    c1=card('Gross profit per tech','Dark is gross profit. Light is the labor and parts spent.',legend([('c1','Gross profit'),('c3','Labor and parts')])+hb)
    hb2=hbars([(TECHS[i],[('c1',TR[i]/WORKED[i])],m(TR[i]/WORKED[i],2),'per hr') for i in order],200,lw=150,vw=130)
    c2=card('Revenue per paid hour','Revenue divided by hours on tickets and driving.',hb2)
    body=bhead('Revenue and gross profit per tech','What each tech brings in and what is left after their labor and parts.')+toolbar(bfilters([flt('Tech','All techs'),flt('Customer type','All types')]))+k+f'<div class="two">{c1}{c2}</div>'+t1+fn('Pay rates are private. Admin and Manager see this; a tech sees only their own row.')
    return page(body)
# ---------------- 9 Labor and overtime
OT=[31.5,24.0,18.25,27.75,12.5,8.5]
def labor():
    R,L,P=ALL;rate=1.5
    otc=[OT[i]*TL[i]/WORKED[i]*rate for i in range(6)]
    ot=sum(OT);otcost=sum(otc)
    k=kpis([('Labor cost, % of revenue',pc(L/R),'Target 33.0%'),('Labor cost',m(L),'Wage plus burden'),('Overtime hours',hrs(ot),'Over 40 hrs in a week'),('Overtime cost',m(otcost),pc(otcost/L)+' of labor cost'),('Overtime premium',m(otcost/3),'Cost above straight time')])
    vals=[36.8,36.2,35.9,36.4,35.5,34.9,35.6,35.2,35.4,35.9,36.0]
    ch=cols_chart(MON[:11],[('var(--c1)',vals)],w=520,h=230,fmtv=lambda v:f'{v:.0f}%',ymax=40,target=(33,'Target 33%'))
    c1=card('Labor cost as % of revenue, by month','',ch)
    rows=[]
    for i in range(6):
        reg=WORKED[i]-OT[i];regc=TL[i]-otc[i]
        rows.append([f'<b>{TECHS[i]}</b>',hrs(reg),hrs(OT[i]),m(regc),m(otc[i]),f'<b>{m(TL[i])}</b>',f'{TL[i]/TR[i]*100:.1f}%',f'{(TL[i]/TR[i]*100)+[.8,-.4,.3,1.1,-.2,.6][i]:.1f}%'])
    cols=[('Tech',''),('Regular hrs','n'),('Overtime hrs','n'),('Regular cost','n'),('Overtime cost','n'),('Total labor','n'),('% of their revenue','n'),('Prior period','n')]
    t1=card('Labor and overtime by tech','',table(cols,rows,['All techs',hrs(sum(WORKED)-ot),hrs(ot),m(L-otcost),m(otcost),m(L),f'{L/sum(TR)*100:.1f}%','']),pad=False)
    wk=[('Week of Nov 30',31.0,'Priya Nair, Jordan Reyes'),('Week of Nov 23',18.5,'Jordan Reyes, Elena Vasquez'),('Week of Nov 16',22.0,'Marcus Bell, Jordan Reyes')]
    c2=card('Weeks with the most overtime','Hours over 40 in a week, all techs.',hbars([(a,[('c2',b)],f'{b:.2f} hrs','') for a,b,c in wk],35,lw=150,vw=120)+'<div class="muted" style="font-size:13px;margin-top:14px">After-hours calls and inspections that run long cause most of it.</div>')
    body=bhead('Labor and overtime cost as % of revenue','How much of every sales dollar goes to labor, and how much of that is overtime.')+toolbar(bfilters([flt('Tech','All techs')]))+k+f'<div class="two w21">{c1}{c2}</div>'+t1+fn('Overtime follows the overtime rule (needs new data): hours over 40 in a week, paid at 1.5 times.')
    return page(body)
# ---------------- 10 Retention
def retention():
    k=kpis([('Customer retention, 12 mo',pc(.924),'96 of 104 kept'),('Accounts lost, range','4','Cancelled or went quiet'),('Revenue lost, 12 mo',m(38600),'What they spent last year'),('MRR lost',m(690),'Per month, 5 agreements'),('At risk',m(64300),'6 accounts to call')])
    q=['Q4 24','Q1 25','Q2 25','Q3 25','Q4 25','Q1 26','Q2 26','Q3 26']
    v=[94.1,93.5,92.8,93.9,91.7,92.6,92.9,92.4]
    ch=cols_chart(q,[('var(--c1)',v)],w=450,h=220,fmtv=lambda x:f'{x:.0f}%',ymax=100)
    c1=card('Retention by quarter','Share of customers at the start of the year who are still customers.',ch)
    rs=[('Went to a competitor',5),('Building sold or business closed',4),('Price',3),('Service issues',2),('Other',2)]
    c2=card('Why accounts left, last 12 months','From the cancel reason on the agreement or customer.',hbars([(a,[('c2',b)],str(b),'') for a,b in rs],5,lw=210,vw=60))
    LO=[('Maple Ridge Dental','Healthcare','Nov 18','$185','$4,100','Went to a competitor','Oct 2','Sam Patel'),('Union Square Market','Commercial','Oct 29','$140','$7,300','Price','Sep 14','Riley Chen'),('Bayview Condos','Multifamily','Oct 6','$220','$18,900','Building sold','Sep 30','Sam Patel'),('Redwood Cafe','Hospitality','Sep 21','$145','$8,300','Business closed','Aug 28','Riley Chen')]
    t1=card('Accounts lost in this range','Select one to see its history.',table([('Customer',''),('Type',''),('Lost on',''),('MRR lost','n'),('12 mo revenue','n'),('Reason',''),('Last service',''),('Owner','')],[[f'<b>{a}</b>',b,c,d,e,f,g,h] for a,b,c,d,e,f,g,h in LO],['4 accounts','','','$690','$38,600','','','']),pad=False,cls='mb')
    AT=[('Granite Peak Warehouse','Access control','Invoices over 90 days','$14,200'),('Westside Church','Full service','Agreement cancelling Dec 28','$12,800'),('Pine Street Apartments','Multifamily','Declined renewal quote','$11,600'),('Oak Park Library','Government','No ticket in 7 months','$9,700'),('Brightwater Brewing','Hospitality','Two callbacks in 30 days','$8,900'),('Cedar Court Offices','Commercial','Agreement ends Jan 4, no auto-renew','$7,100')]
    t2=card('At risk','Early warnings: a cancelling agreement, aging invoices, callbacks or no work for a long time.',table([('Customer',''),('Main system',''),('Warning',''),('12 mo revenue','n')],[[f'<b>{a}</b>',b,fl2(c,'warn'),d] for a,b,c,d in AT],['6 accounts','','','$64,300'],go=True),pad=False)
    body=bhead('Customer retention and lost accounts','Who stayed, who left and why, and who might be next.')+toolbar(bfilters([flt('Customer type','All types'),flt('Owner','All')]))+k+f'<div class="two">{c1}{c2}</div>'+t1+t2+fn('Lost reason on the customer needs new data. Today it is only on the agreement.')
    return page(body)
