# R02 Technician performance and profitability. Example data only. Admin and Manager only.
from rep import *
from biz import TECHS,TR,TL,TP,WORKED,BILL
JT=[('Fire alarm','Annual inspection',4.50),('Fire alarm','Service call',2.25),('Sprinkler','Quarterly inspection',1.75),('Sprinkler','Annual inspection',3.25),('Sprinkler','Service call',2.00),('Security / intrusion','Service call',1.50),('Access control','Service call',1.75),('CCTV','Service call',1.50)]
JOBS=[[9,14,6,3,4,12,5,3],[11,10,8,5,6,7,3,4],[7,12,9,4,6,8,6,2],[8,9,7,6,5,10,4,5],[10,11,5,2,7,6,7,6],[6,8,4,3,3,9,2,7]]
RAT=[[92,95,97,90,100,94,96,88],[96,99,93,101,94,98,104,97],[114,118,108,121,112,109,116,103],[101,97,99,96,103,92,94,100],[106,103,110,98,104,107,99,102],[98,108,95,104,97,101,92,113]]
RATE=[66.40,64.10,62.80,63.50,60.90,59.70];CAVG=63.24;MIN=5
CLOSED=[78,74,69,71,66,54]
# r4 Productivity group: Completed tickets (weighted) /30, Hours vs quoted /25, Billable time /25, Same-day closeout /20
PROD=[((48,30),(97,24),(76.8,23),(93,19)),((45,29),(99,23),(77.2,23),(90,19)),((39,25),(112,17),(73.7,21),(84,16)),((42,27),(98,23),(76.5,23),(92,19)),((37,24),(104,22),(72.2,20),(88,17)),((31,20),(101,22),(73.7,21),(91,19))]
def r4chip(name,v):
    if name=='done': return fl2('Ahead','ok') if v>40 else fl2('On target','ok') if v>=40 else fl2('Just under','warn')
    if name=='hours': return fl2('On target','ok') if v<=105 else fl2('Over target','bad')
    if name=='bill': return fl2('On target','ok') if v>=75 else fl2('Just under','warn')
    return fl2('On target','ok') if v>=90 else fl2('Just under','warn')
def elig(t): return [i for i in range(len(JT)) if JOBS[t][i]>=MIN]
def tvs(t):
    e=elig(t);a=sum(JOBS[t][i]*JT[i][2]*RAT[t][i]/100 for i in e);b=sum(JOBS[t][i]*JT[i][2] for i in e);return a/b
def tscore(p):  # 100 at 90% of average or faster, minus 2 points per 1% slower; 105% target = 70
    return max(0,min(100,round(100-max(0,p*100-90)*2)))
def tchip(p): return fl2('Ahead','ok') if p<=.90 else fl2('On target','ok') if p<=1.05 else fl2('Over target','bad')
def cost_cell(t,i):  # labor $ per job vs company average labor $ per job
    return JT[i][2]*RAT[t][i]/100*RATE[t]-JT[i][2]*CAVG
def impact(t): return sum(JOBS[t][i]*cost_cell(t,i) for i in elig(t))
def qh(x): return hrs(round(x*4)/4)
def nwb(t): return f'<b style="white-space:nowrap">{t}</b>'
def pfx(p): d=(p-1)*100; return f'{abs(d):.0f}% {"slower" if d>0 else "faster"}' if abs(d)>=0.5 else 'Same'
LOCK=f'<span class="fl2 neu" style="gap:5px">{ic("lock",12)}Admin only</span>'
def lockh(t): return f'<span style="display:inline-flex;align-items:center;gap:5px">{ic("lock",12)}{t}</span>'
def tabs(a):
    return '<div class="rtabs">'+''.join(f'<span class="{"on" if i==a else ""}">{n}</span>' for i,n in enumerate(['Overview','Time and cost vs average','One tech']))+'</div>'
def filters(tech='All techs'): return [daterange(),flt('Tech',tech),flt('Work type','All'),flt('System type','All systems')]
SUB='Revenue, cost and time per tech, compared like for like against the company average for each job type. Admin and Manager only.'
def overview(pad=False,dark=False):
    R=sum(TR);G=R-sum(TL)-sum(TP)
    tot_imp=sum(impact(t) for t in range(6))
    k=kpis([('Tech revenue',m(R),'6 techs, 412 jobs closed'),('Tech gross profit',m(G),pc(G/R)+' margin'),('Time vs company average',pfx(sum(tvs(t)*CLOSED[t] for t in range(6))/sum(CLOSED)),'Like-for-like job types'),('Cost vs average',('+' if tot_imp>0 else '-')+m(abs(tot_imp)),'Labor over the average this period'),('Minimum sample',f'{MIN} jobs','Fewer are left out of time scores')])
    order=sorted(range(6),key=lambda t:-(TR[t]-TL[t]-TP[t]))
    rows=[]
    for n,t in enumerate(order,1):
        g=TR[t]-TL[t]-TP[t]
        rows.append([str(n),f'<b>{TECHS[t]}</b>',str(CLOSED[t]),m(TR[t]),m(TL[t]),m(TP[t]),f'<b>{m(g)}</b>',f'<b>{g/TR[t]*100:.1f}%</b>',m(g/CLOSED[t])])
    cols=[('#',''),('Tech',''),('Jobs','n'),('Revenue','n'),(lockh('Labor cost'),'n'),('Parts','n'),('Gross profit','n'),('Margin','n'),('Profit / job','n')]
    t1=cardx('Profit by tech, ranked','Labor cost uses each tech&#8217;s own cost rate.',LOCK,table(cols,rows,['','All techs',str(sum(CLOSED)),m(R),m(sum(TL)),m(sum(TP)),m(G),pc(G/R),m(G/sum(CLOSED))],go=True),pad=False,cls='mb')
    rr=[]
    for t in order:
        p=tvs(t);d=PROD[t];ps=sum(x[1] for x in d);imp=impact(t)
        rr.append([nwb(TECHS[t]),f'{sum(JOBS[t][i] for i in elig(t))} of {sum(JOBS[t])}',f'<b>{pfx(p)}</b>',f'<b>{tscore(p)}</b> / 100',tchip(p),('+' if imp>0 else '-')+m(abs(imp)),f'<b>{ps}</b> / 100',fl2('On target','ok') if ps>=90 else fl2('Just under','warn')])
    cols2=[('Tech',''),('Jobs compared','n'),('Time vs average','n'),('Time score','n'),('Band',''),('Cost vs average','n'),('Productivity','n'),('Group','')]
    t2=card('Time and productivity','Time score compares hours per job with the company average for the same job type. Productivity is the r4 tech ratings group score.',table(cols2,rr,go=True),pad=False,cls='mb')
    hb=hbars([(TECHS[t],[('c1' if tvs(t)<=1.05 else 'c2',abs(tvs(t)-1)*100+0.0001)],pfx(tvs(t)),'') for t in order],25,lw=150,vw=120)
    c1=card('Time vs company average','Bar length is how far from average. The second color marks techs over the 105% target.',legend([('c1','105% of average or less'),('c2','Over 105%')])+hb)
    hb2=hbars([(TECHS[t],[('c1',TR[t]-TL[t]-TP[t])],m(TR[t]-TL[t]-TP[t]),f'{(TR[t]-TL[t]-TP[t])/TR[t]*100:.0f}%') for t in order],30000,lw=150,vw=130)
    c2=card('Gross profit by tech','',hb2)
    body=head('Technician performance and profitability',SUB,fav=False)+tabs(0)+toolbar(filters())+k+f'<div class="two">{c1}{c2}</div>'+t1+t2+fn(f'Minimum sample is {MIN} jobs per job type (set in Settings). Productivity uses the r4 metrics: Completed tickets (weighted), Hours vs quoted, Billable time, Same-day closeout.')
    return page(body,pad,dark)
def heatc(p,n):
    if n<MIN: return f'<td class="c na" style="font-size:12.5px">{n} jobs<small>Too few</small></td>'
    d=p-100;cls='h4' if d<=-8 else 'h3' if d<=-3 else 'h2' if d<=5 else 'h1' if d<=10 else 'h0'
    return f'<td class="c {cls}">{"+" if d>0 else ""}{d:.0f}%<small>{n} jobs</small></td>'
def vsavg():
    hd='<th>Job type</th><th>Company avg</th>'+''.join(f'<th>{n.split()[0]}</th>' for n in TECHS)
    rows=''
    for i,(s,w,a) in enumerate(JT):
        rows+=f'<tr><td><b>{s}</b><span class="sub" style="display:block;color:var(--mu);font-size:12px">{w}</span></td><td class="c">{hrs(a)} hrs<small>{m(a*CAVG)}</small></td>'+''.join(heatc(RAT[t][i],JOBS[t][i]) for t in range(6))+'</tr>'
    tr='<tr><td><b>Time vs average</b></td><td></td>'+''.join(f'<td class="c {"h3" if tvs(t)<.97 else "h2" if tvs(t)<=1.05 else "h0"}">{pfx(tvs(t))}<small>Score {tscore(tvs(t))}</small></td>' for t in range(6))+'</tr>'
    lg=('<div class="hmlg"><span>Hours vs average</span>'+''.join(f'<i class="{c}"></i>' for c in ['h4','h3','h2','h1','h0'])+f'<span>8%+ faster, 3 to 8 faster, within 5, 5 to 10 slower, 10%+ slower. Gray: under {MIN} jobs.</span></div>')
    c1=cardx('Hours per job vs company average, by job type','Same work type and system type only. Company average is the last 12 months.',lg,f'<table class="rt hm"><thead><tr>{hd}</tr></thead><tbody>{rows}{tr}</tbody></table>',pad=False,cls='mb')
    # cost table, all techs
    cr=[];tot=0
    for i,(s,w,a) in enumerate(JT):
        n=sum(JOBS[t][i] for t in range(6) if JOBS[t][i]>=MIN)
        if not n: continue
        hrs_act=sum(JOBS[t][i]*a*RAT[t][i]/100 for t in range(6) if JOBS[t][i]>=MIN)/n
        cost_act=sum(JOBS[t][i]*a*RAT[t][i]/100*RATE[t] for t in range(6) if JOBS[t][i]>=MIN)/n
        diff=cost_act-a*CAVG;imp=diff*n;tot+=imp
        cr.append([f'<b>{s}</b><span class="sub">{w}</span>',str(n),f'{"+" if hrs_act>a else ""}{(hrs_act/a-1)*100:.0f}%',hrs(a),m(cost_act),m(a*CAVG),f'<b>{"+" if diff>0 else "-"}{m(abs(diff))}</b>',f'<b>{"+" if imp>0 else "-"}{m(abs(imp))}</b>'])
    cols=[('Job type',''),('Jobs','n'),('Hours vs average','n'),('Company avg hrs','n'),(lockh('Labor per job'),'n'),('Company avg','n'),('Over or under','n'),('Impact','n')]
    t1=cardx('Labor cost per job vs company average','Positive is more than average. Jobs from samples under the minimum are left out.',LOCK,table(cols,cr,['All job types',str(sum(int(r[1]) for r in cr)),'','','','','',f'{"+" if tot>0 else "-"}{m(abs(tot))}']),pad=False,cls='mb')
    imps=[impact(t) for t in range(6)]
    hb=hbars([(TECHS[t],[('c2' if imps[t]>0 else 'c5',abs(imps[t]))],('+' if imps[t]>0 else '-')+m(abs(imps[t])),'over' if imps[t]>0 else 'under') for t in sorted(range(6),key=lambda t:imps[t])],max(abs(x) for x in imps),lw=150,vw=150)
    c2=card('Total impact by tech','Labor dollars over or under the company average for the jobs compared, this period.',legend([('c5','Under average'),('c2','Over average')])+hb)
    k=kpis([('Total impact',f'{"+" if tot>0 else "-"}{m(abs(tot))}','Labor over the average'),('Job types compared',str(len(JT)),'Work type x system type'),('Jobs compared',str(sum(int(r[1]) for r in cr)),f'Samples of {MIN}+ jobs'),('Company avg cost rate',f'{m(CAVG,2)}/hr','Wage plus burden'),('Minimum sample',f'{MIN} jobs','Per tech and job type')])
    body=head('Technician performance: time and cost vs average','Like-for-like: each tech against the company average for the same job type.')+tabs(1)+toolbar(filters())+k+c1+t1+c2+fn('Company average hours are stored per job type and refreshed each month (needs new data).')
    return page(body)
def drill():
    t=2;n=TECHS[t];p=tvs(t);imp=impact(t);g=TR[t]-TL[t]-TP[t]
    k=kpis([('Revenue',m(TR[t]),f'{CLOSED[t]} jobs closed'),(lockh('Gross profit'),m(g),f'{g/TR[t]*100:.1f}% margin'),('Time vs average',pfx(p),'Like-for-like'),('Time score',f'{tscore(p)} / 100','Over target, 105%'),('Cost vs average',('+' if imp>0 else '-')+m(abs(imp)),'Labor over the average')])
    rows=[]
    for i,(s,w,a) in enumerate(JT):
        j=JOBS[t][i];h=a*RAT[t][i]/100;c=cost_cell(t,i)
        small=j<MIN
        rows.append([f'<b>{s}</b><span class="sub">{w}</span>',str(j),qh(h),hrs(a),(f'{"+" if RAT[t][i]>100 else ""}{RAT[t][i]-100}%'),(f'{"+" if c>0 else "-"}{m(abs(c))}'),('<span class="muted">Not counted</span>' if small else f'<b>{"+" if c>0 else "-"}{m(abs(c*j))}</b>'),fl2(f'Under {MIN} jobs','neu') if small else tchip(RAT[t][i]/100)])
    t1=card(f'{n}: jobs by type vs average','',table([('Job type',''),('Jobs','n'),('His avg hrs','n'),('Company avg','n'),('Difference','n'),('Labor per job','n'),('Impact','n'),('Band','')],rows),pad=False,cls='mb')
    wk=['Sep 7','Sep 21','Oct 5','Oct 19','Nov 2','Nov 16','Nov 30']
    v=[21,18,17,14,13,10,8]
    ch=cols_chart(wk,[('var(--c2)',v)],w=450,h=220,fmtv=lambda x:f'+{x:.0f}%' if x else '0%',ymax=24,target=(5,'Target +5%'))
    c1=card('Hours over company average, every two weeks','Down from 21% to 8% slower. Target is 5% or less.',ch)
    PR=PROD[t];names=[('done','Completed tickets (weighted)',f'{PR[0][0]} points','Target 40 points',30),('hours','Hours vs quoted',f'{PR[1][0]}%','Target 105% or less',25),('bill','Billable time',f'{PR[2][0]}%','Target 75%',25),('sameday','Same-day closeout',f'{PR[3][0]}%','Target 90%',20)]
    pr=''.join(f'<div class="att"><div class="am"><b>{nm}</b><span>{tg}</span></div><b style="font-size:15px">{val}</b>{r4chip(key,PR[i][0])}<span class="muted" style="min-width:64px;text-align:right;font-size:13px"><b style="color:var(--tx)">{PR[i][1]}</b> / {mx}</span></div>' for i,(key,nm,val,tg,mx) in enumerate(names))
    c2=cardx('Productivity group (tech ratings r4)','Same metrics, targets and points as the tech app.',f'<span class="fl2 warn">{sum(x[1] for x in PR)} / 100</span>',pr,pad=False)
    OUT=[('T-4588','Nov 26','Pine Street Apartments','Sprinkler, service call',5.50,2.00,'Waiting on building access'),('T-4511','Oct 31','Granite Peak Warehouse','Fire alarm, annual inspection',8.25,4.50,'Two panels, one was not on the plan'),('T-4560','Nov 14','Westside Church','Fire alarm, service call',4.75,2.25,'Ground fault, hard to find'),('T-4602','Dec 1','Summit Storage','Security / intrusion, service call',0.50,1.50,'Reset only, no repair')]
    orr=[[f'<b>{a}</b>',b,c,d,hrs(e),hrs(f),f'<b>{e/f*100:.0f}%</b>',g] for a,b,c,d,e,f,g in OUT]
    t2=card('Outlier jobs','Jobs over 150% or under 50% of the company average. Left in the averages; the reason helps a fair review.',table([('Ticket',''),('Date',''),('Site',''),('Job type',''),('Hours','n'),('Company avg','n'),('Of average','n'),('Note from closeout','')],orr,go=True),pad=False)
    crumbs=f'<div style="display:flex;align-items:center;gap:8px;font-size:13.5px;color:var(--sub);margin-bottom:14px"><span>Technician performance</span>{ic("chevron-right",14)}<b style="color:var(--tx)">{n}</b></div>'
    body=head(f'{n}: performance and profitability','One tech against the company average, with the jobs behind the numbers.')+crumbs+tabs(2)+toolbar(filters(n))+k+t1+f'<div class="two">{c1}{c2}</div>'+t2+fn(f'Job hours are on-site time from the visit. Minimum sample {MIN} jobs.')
    return page(body)
