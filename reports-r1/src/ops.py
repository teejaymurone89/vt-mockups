# Operational reports. Example data only.
from rep import *
from biz import TECHS,WORKED,BILL,TRAVEL,OT
def rtabs(items,active,counts=None):
    return '<div class="rtabs">'+''.join(f'<span class="{"on" if i==active else ""}">{n}'+(f'<span class="cnt">{counts[i]}</span>' if counts and counts[i] else '')+'</span>' for i,n in enumerate(items))+'</div>'
NC=[18.5,22.0,16.75,12.25,9.5,14.5]
DNB=[WORKED[i]-BILL[i]-TRAVEL[i]-NC[i] for i in range(6)]
OFF=[37.0,37.25,42.75,45.25,49.5,51.25]
GAPS=[3,1,4,2,5,2]
STAT=['All approved','2 days ready','All approved','1 day ready','3 days ready','All approved']
def timesheets():
    tot=[WORKED[i]+OFF[i] for i in range(6)]
    off=[('Alex Morgan','Admin',489.5),('Casey Brooks','Dispatcher',474.0),('Nina Alvarez','Office',461.25)]
    rows=[]
    for i in range(6):
        rows.append([f'<b>{TECHS[i]}</b>','Tech',hrs(tot[i]),hrs(BILL[i]),hrs(NC[i]),hrs(DNB[i]),hrs(TRAVEL[i]),hrs(OFF[i]),hrs(OT[i]),str(GAPS[i]),fl2(STAT[i],'ok' if STAT[i].startswith('All') else 'warn')])
    for n,r,h in off: rows.append([f'<b>{n}</b>',r,hrs(h),'0.00','0.00','0.00','0.00',hrs(h),'0.00','0',fl2('All approved','ok')])
    T=sum(tot)+sum(o[2] for o in off)
    k=kpis([('Total hours',hrs(T),'9 people'),('Billable',hrs(sum(BILL)),pc(sum(BILL)/T,1)+' of all hours'),('Overtime',hrs(sum(OT)),'Over 40 in a week'),('Days ready to approve','6','Waiting for Admin or Manager'),('Gaps to fix','17','Unaccounted time between entries')])
    cols=[('Person',''),('Type',''),('Total','n'),('Billable','n'),('No charge','n'),('Do not bill','n'),('Travel','n'),('Office','n'),('Overtime','n'),('Gaps','n'),('Approval','')]
    t=card('Hours by person','Select a person for their days and entries.',table(cols,rows,['Everyone','',hrs(T),hrs(sum(BILL)),hrs(sum(NC)),hrs(sum(DNB)),hrs(sum(TRAVEL)),hrs(sum(OFF)+sum(o[2] for o in off)),hrs(sum(OT)),str(sum(GAPS)),''],go=True),pad=False)
    body=head('Timesheets','Hours worked, by person. This is the report that already lives under Reports.',fav=True)+rtabs(['Today','Timesheets','Approvals','Edit requests','Miles'],1,[0,0,6,3,0])+toolbar([daterange(),flt('Person','Everyone'),flt('Type','Tech and office'),flt('Status','Any'),flt('Customer','Any')])+k+t+fn('Existing page: today, timesheets, approvals, edit requests and miles tabs stay as they are.')
    return page(body)
def utilization(export=True):
    rows=[];stack=[]
    for i in range(6):
        nb=WORKED[i]-BILL[i]-TRAVEL[i]
        rows.append([f'<b>{TECHS[i]}</b>','520.00',hrs([420,401,372,396,361,322][i]),hrs(WORKED[i]),hrs(BILL[i]),hrs(nb),hrs(TRAVEL[i]),f'{[420,401,372,396,361,322][i]/5.2:.1f}%',f'{WORKED[i]/5.2:.1f}%',f'<b>{BILL[i]/5.2:.1f}%</b>'])
        stack.append((TECHS[i],[('c1',BILL[i]),('c4',nb),('c3',TRAVEL[i])],f'{BILL[i]/5.2:.0f}% billable',''))
    A=3120;W=sum(WORKED);B=sum(BILL);Tr=sum(TRAVEL);Bk=420+401+372+396+361+322
    k=kpis([('Worked',f'{W/A*100:.1f}%',f'{hrs(W)} of {hrs(A)} available hrs'),('Billable',f'{B/A*100:.1f}%',f'{hrs(B)} hrs billed'),('Non-billable work',hrs(W-B-Tr),'Admin, no charge, do not bill'),('Travel',hrs(Tr),pc(Tr/W,1)+' of worked hours'),('Booked',f'{Bk/A*100:.1f}%',f'{hrs(Bk)} hrs on the schedule')])
    c1=card('Where each tech&#8217;s available hours went','Billable, non-billable work and travel against 520 available hours each.',legend([('c1','Billable'),('c4','Non-billable work'),('c3','Travel')])+hbars(stack,520,lw=150,vw=140))
    cols=[('Tech',''),('Available','n'),('Booked','n'),('Worked','n'),('Billable','n'),('Non-billable','n'),('Travel','n'),('Booked %','n'),('Worked %','n'),('Billable %','n')]
    t=card('Utilization by tech','Existing numbers plus the new billable split.',table(cols,rows,['All techs',hrs(A),hrs(Bk),hrs(W),hrs(B),hrs(W-B-Tr),hrs(Tr),f'{Bk/A*100:.1f}%',f'{W/A*100:.1f}%',f'{B/A*100:.1f}%']),pad=False)
    pop=''
    if export:
        pop=(f'<div class="pop" style="left:130px;top:84px;width:290px"><div class="pi on"><span>Export CSV, one row per tech</span>{ic("check",15)}</div><div class="pi"><span>Export CSV, one row per day</span></div><div class="sep"></div><div class="pi"><span>Export PDF, summary and chart</span></div></div>')
    body=head('Tech utilization','Available, booked, worked and billable hours for each tech. Replaces the dashboard utilization card.',fav=False)+toolbar([daterange(),flt('Tech','All techs'),flt('Include','Work and travel')],extra=pop)+k+c1.replace('class="card "','class="card mb"')+t+fn('Available is the company shift length per day. Booked is scheduled visit hours plus drive time.')
    return page(body)
def aging():
    bk=[('0 to 7 days',38),('8 to 14 days',21),('15 to 30 days',17),('Over 30 days',9)]
    k=kpis([('Open tickets','85','Not done'),('Over 30 days','9','10.6% of open'),('Average age','11.4 days','All open tickets'),('Oldest','61 days','T-4410, Granite Peak Warehouse'),('No tech assigned','6','Needs scheduling')])
    ch=cols_chart([b[0] for b in bk],[('var(--c1)',[38,21,17,0]),('var(--c2)',[0,0,0,9])],w=450,h=230,fmtv=lambda v:f'{v:.0f}',ymax=40)
    c1=card('Open tickets by age','Days since the ticket was opened.',ch)
    st=[('Waiting on parts',22),('Scheduled',31),('Waiting on customer',14),('New, not scheduled',11),('In progress',7)]
    c2=card('Open tickets by status','',hbars([(a,[('c1',b)],str(b),'') for a,b in st],31,lw=170,vw=60))
    TK=[('T-4410','Panel offline after storm','Granite Peak Warehouse','Dock office','Service call','High','Priya Nair','Oct 6','61','Waiting on parts'),('T-4468','Annual sprinkler inspection','Westside Church','Sanctuary','Inspection','Medium','Marcus Bell','Oct 21','46','Waiting on customer'),('T-4502','Replace two door controllers','Cedar Ridge Elementary','Gym wing','Service call','Medium','Unassigned','Oct 30','37','New, not scheduled'),('T-4519','Camera 4 no video','Lakeshore Hotel','Tower B','Service call','Low','Elena Vasquez','Nov 4','32','Scheduled'),('T-4547','Horn strobe not working','Pine Street Apartments','Building A','Service call','High','Jordan Reyes','Nov 11','25','Waiting on parts'),('T-4561','Fire pump churn test','Summit Storage','Office','Inspection','Medium','Tom Okafor','Nov 15','21','Scheduled'),('T-4590','Keypad replacement','Riverside Credit Union','Branch 2','Service call','Low','Dana Whitfield','Nov 20','16','Scheduled')]
    pk={'High':'em','Medium':'hi','Low':'lo'}
    rows=[[f'<b>{a}</b>',f'{b}<span class="sub">{c}, {d}</span>',e,pill(f,pk[f]),g,h,f'<b>{i} d</b>',j] for a,b,c,d,e,f,g,h,i,j in TK]
    rows.append(['','78 more open tickets','','','','','','',''])
    cols=[('Ticket',''),('Title and site',''),('Type',''),('Priority',''),('Tech',''),('Opened',''),('Age','n'),('Status','')]
    # fix cols count
    rows=[[r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7]] if len(r)==8 else r for r in rows]
    rows=[r for r in rows]
    t=card('Oldest open tickets','Select a ticket to open it.',table([('Ticket',''),('Title and site',''),('Type',''),('Priority',''),('Tech',''),('Opened',''),('Age','n'),('Status','')],[[r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7]] for r in [[a,b,c,pill(f,pk[f]),g,h,f'<b>{i} d</b>',j] for a,b0,c0,d,e,f,g,h,i,j in TK for b,c in [(f'{b0}<span class="sub">{c0}, {d}</span>',e)]]]+[['','78 more open tickets','','','','','','']],go=True),pad=False)
    body=head('Open tickets by age','How long open tickets have been waiting. Same buckets as the dashboard card.')+toolbar([flt('As of','Today, Dec 6, 2026','calendar'),flt('Type','All types'),flt('Board','All boards'),flt('Tech','All techs')])+k+f'<div class="two">{c1}{c2}</div>'+t+fn('Existing report: counts per age bucket. The ticket list is new.')
    return page(body)
def inspdue():
    k=kpis([('Overdue','11','Past the due date'),('In window','24','Inside the lead-time window'),('Ticket created','17','Of 35 plans'),('No ticket yet','18','Needs scheduling'),('Fees due',m(38950),'Inspection fee on the plan')])
    ch=cols_chart(['Overdue','Dec','Jan','Feb'],[('var(--c1)',[5,9,3,0]),('var(--c2)',[6,5,5,2])],w=450,h=230,fmtv=lambda v:f'{v:.0f}',ymax=16)
    c1=card('Inspections by due month','',legend([('c1','Ticket created'),('c2','No ticket yet')])+ch)
    ty=[('Fire alarm, annual (NFPA 72)',14),('Sprinkler, quarterly (NFPA 25)',9),('Sprinkler, annual (NFPA 25)',6),('Fire alarm, semiannual (NFPA 72)',4),('Extinguisher, annual (NFPA 10)',2)]
    c2=card('By inspection type','',hbars([(a,[('c1',b)],str(b),'') for a,b in ty],14,lw=240,vw=50))
    IP=[('Harbor View Medical Offices','Main building','Fire alarm, annual','NFPA 72','Annual','Nov 12, 2026','Overdue','None',1850),('Lakeshore Hotel','Tower B','Sprinkler, quarterly','NFPA 25','Quarterly','Nov 20, 2026','Overdue','T-4555',1240),('Granite Peak Warehouse','Dock office','Fire alarm, annual','NFPA 72','Annual','Nov 28, 2026','Overdue','None',1420),('Cedar Ridge Elementary','Gym wing','Sprinkler, annual','NFPA 25','Annual','Dec 4, 2026','Overdue','T-4601',2100),('Riverside Credit Union','Branch 2','Fire alarm, semiannual','NFPA 72','Semiannual','Dec 12, 2026','In window','T-4612',980),('Summit Storage','Office','Sprinkler, quarterly','NFPA 25','Quarterly','Dec 15, 2026','In window','None',760),('Westside Church','Sanctuary','Fire alarm, annual','NFPA 72','Annual','Dec 19, 2026','In window','None',1180),('Pine Street Apartments','Building A','Fire alarm, annual','NFPA 72','Annual','Jan 6, 2027','In window','None',1620)]
    rr=[[f'<b>{a}</b><span class="sub">{b}</span>',c,d,e,f,fl2(g,'bad' if g=='Overdue' else 'warn'),(f'<b>{h}</b>' if h!='None' else '<span class="muted">None</span>'),m(i)] for a,b,c,d,e,f,g,h,i in IP]
    t=card('Inspections due and overdue by site','Select a row to open the plan or create the ticket.',table([('Site',''),('Inspection',''),('Code',''),('Frequency',''),('Due',''),('State',''),('Ticket','') ,('Fee','n')],rr+[['27 more plans','','','','','','','']],go=True),pad=False)
    body=head('Inspections due and overdue','Inspection plans inside their window or past due, by site.')+toolbar([flt('As of','Today, Dec 6, 2026','calendar'),flt('Type','All types'),flt('State','Overdue and in window'),flt('Site','All sites')])+k+f'<div class="two">{c1}{c2}</div>'+t+fn('Existing report. Fees are visible to Admin and Manager.')
    return page(body)
def ftf():
    wk=['Sep 7','Sep 14','Sep 21','Sep 28','Oct 5','Oct 12','Oct 19','Oct 26','Nov 2','Nov 9','Nov 16','Nov 23','Nov 30']
    v=[88,87,85,86,84,87,88,86,85,87,86,88,86]
    k=kpis([('First-time fix rate','86.4%','356 of 412 tickets closed'),('Callbacks','22','Return within 30 days'),('Callback time','99.00 hrs','No charge, about $6,300 cost'),('Visits per ticket','1.18','Average'),('Target','85%','Set in Settings')])
    ch=cols_chart(wk,[('var(--c1)',v)],w=950,h=230,fmtv=lambda x:f'{x:.0f}%',ymax=100,target=(85,'Target 85%'))
    c1=card('First-time fix rate by week','Tickets closed on the first visit with no callback in 30 days.',ch)
    cl=[78,74,69,71,66,54];fx=[69,66,57,61,55,48];cb=[4,3,6,3,4,2];ch_=[18.5,13.25,31.0,12.0,17.5,6.75];av=[1.14,1.16,1.27,1.15,1.21,1.13]
    rows=[[f'<b>{TECHS[i]}</b>',str(cl[i]),str(fx[i]),f'<b>{fx[i]/cl[i]*100:.1f}%</b>',str(cb[i]),hrs(ch_[i]),f'{av[i]:.2f}'] for i in range(6)]
    c2=card('By tech','',table([('Tech',''),('Closed','n'),('Fixed first visit','n'),('Rate','n'),('Callbacks','n'),('Callback hrs','n'),('Visits / ticket','n')],rows,['All',str(sum(cl)),str(sum(fx)),f'{sum(fx)/sum(cl)*100:.1f}%',str(sum(cb)),hrs(sum(ch_)),'1.18']),pad=False)
    CB=[('T-4571','T-4509','Brightwater Brewing','Kitchen hood panel','Marcus Bell','9 days','Wrong part ordered'),('T-4588','T-4544','Pine Street Apartments','Building A','Marcus Bell','12 days','Fault returned'),('T-4602','T-4561','Granite Peak Warehouse','Dock office','Tom Okafor','4 days','Needed second visit'),('T-4617','T-4590','Westside Church','Sanctuary','Jordan Reyes','6 days','Fault returned'),('T-4631','T-4602','Cedar Ridge Elementary','Gym wing','Dana Whitfield','2 days','Parts not on truck')]
    t=card('Recent callbacks','A callback is a new ticket on the same site and system within the callback window.',table([('Callback ticket',''),('Original',''),('Customer and site',''),('Tech on original',''),('After','n'),('Cause','')],[[f'<b>{a}</b>',b,f'{c}<span class="sub">{d}</span>',e,f,g] for a,b,c,d,e,f,g in CB],go=True),pad=False)
    body=head('First-time fix rate and callbacks','How often the first visit solves the problem, and what the repeats cost.')+toolbar([daterange(),flt('Tech','All techs'),flt('Type','Service calls'),flt('Callback window','30 days')])+k+f'<div class="two" style="grid-template-columns:1fr">{c1}</div>'+c2.replace('class="card "','class="card mb"')+t+fn('Needs a callback link or rule. Cause comes from a new close-out field.')
    return page(body)
def deficiencies():
    k=kpis([('Open deficiencies','63','Not yet resolved'),('High severity','14','Life safety first'),('Quoted, not accepted','21','Waiting on customer'),('Estimated value',m(84300),'Open and quoted'),('Average age','38 days','Since found')])
    sv=[('High',[('c2',9),('c4',5)],'14','9 open, 5 quoted'),('Medium',[('c2',17),('c4',9)],'26','17 open, 9 quoted'),('Low',[('c2',16),('c4',7)],'23','16 open, 7 quoted')]
    c1=card('By severity and status','',legend([('c2','Open, no quote'),('c4','Quoted')])+hbars(sv,28,lw=110,vw=210))
    ss=[('Fire alarm',27),('Sprinkler',14),('Access control',9),('Security / intrusion',8),('CCTV',5)]
    c2=card('By system type','',hbars([(a,[('c1',b)],str(b),'') for a,b in ss],27,lw=170,vw=50))
    DF=[('Harbor View Medical Offices','Main building','Fire alarm','Smoke detector missing, 2nd floor corridor','High',2,'Oct 12',55,'Open','-'),('Lakeshore Hotel','Tower B','Sprinkler','Corroded head, stairwell 3','High',4,'Oct 21',46,'Quoted','Q-3188'),('Cedar Ridge Elementary','Gym wing','Fire alarm','Pull station cover cracked','Medium',3,'Nov 2',34,'Quoted','Q-3237'),('Granite Peak Warehouse','Dock office','Sprinkler','Gauge out of calibration','Medium',1,'Nov 9',27,'Open','-'),('Westside Church','Sanctuary','Fire alarm','Battery below 70%','Medium',2,'Nov 14',22,'Quoted','Q-3290'),('Summit Storage','Office','Fire alarm','Horn strobe silent','Low',1,'Nov 24',12,'Open','-'),('Riverside Credit Union','Branch 2','Access control','Door contact failed','Low',2,'Nov 30',6,'Open','-')]
    sk={'High':'em','Medium':'hi','Low':'lo'}
    rr=[[f'<b>{a}</b><span class="sub">{b}</span>',c,d,pill(e,sk[e]),str(f),g,f'{h} d',fl2(i,'warn' if i=='Quoted' else 'bad'),j] for a,b,c,d,e,f,g,h,i,j in DF]
    t=card('Open deficiencies','Select a row to open the inspection report or create a quote.',table([('Customer and site',''),('System',''),('Deficiency',''),('Severity',''),('Qty','n'),('Found',''),('Age','n'),('Status',''),('Quote','')],rr+[['56 more','','','','','','','','']],go=True),pad=False)
    body=head('Open inspection deficiencies','Problems found on inspections that are not fixed yet.')+toolbar([daterange('Found since Jan 1, 2026'),flt('Severity','All'),flt('Status','Open and quoted'),flt('Site','All sites')])+k+f'<div class="two">{c1}{c2}</div>'+t+fn('Estimated value uses the quote total, or parts and labor on the deficiency when there is no quote.')
    return page(body)
def exceptions():
    k=kpis([('Open exceptions','17','Need a fix before approval'),('Missed clock-outs','5','Still running past shift'),('Gaps over 30 min','8','Unaccounted time'),('Days over 12 hrs','2','Check for error'),('Entries without a ticket','2','Work with no ticket')])
    ex=[('Missed clock-outs',[('c2',5)],'5',''),('Gaps over 30 min',[('c4',8)],'8',''),('Days over 12 hrs',[('c3',2)],'2',''),('Entries without a ticket',[('c3',2)],'2','')]
    c1=card('Exceptions by type','Open only.',hbars(ex,8,lw=200,vw=50))
    EX=[('Dec 4','Dana Whitfield','Missed clock-out','Clocked in 7:58 AM, no clock-out','1.25 hrs, est.','2 d'),('Dec 4','Tom Okafor','Gap','11:40 AM to 12:35 PM, between T-4584 and T-4590','0.75 hrs','2 d'),('Dec 3','Marcus Bell','Gap','2:10 PM to 3:05 PM, no travel logged','0.75 hrs','3 d'),('Dec 3','Jordan Reyes','Long day','13.25 hrs on the clock','13.25 hrs','3 d'),('Dec 2','Priya Nair','Missed clock-out','Lunch started 12:05 PM, not ended','0.50 hrs, est.','4 d'),('Dec 2','Elena Vasquez','No ticket','Work entry with no ticket, 1.50 hrs','1.50 hrs','4 d'),('Dec 1','Marcus Bell','Gap','8:02 AM to 8:50 AM','0.75 hrs','5 d'),('Nov 30','Dana Whitfield','Gap','4:15 PM to 5:00 PM','0.75 hrs','6 d')]
    ck={'Missed clock-out':'bad','Gap':'warn','Long day':'warn','No ticket':'warn'}
    rr=[[a,f'<b>{b}</b>',fl2(c,ck[c]),d,e,f,btn('Fix','pencil',sm=True)] for a,b,c,d,e,f in EX]
    t=card('Timesheet exceptions','Fixing opens the day with the gap highlighted.',table([('Date',''),('Person',''),('Exception',''),('Detail',''),('Hours affected','n'),('Age','n'),('','')],rr+[['9 more','','','','','','']]),pad=False)
    body=head('Timesheet exceptions','Missed clock-outs, gaps and odd days to fix before payroll.')+toolbar([daterange(),flt('Person','Everyone'),flt('Exception','All types'),flt('Status','Open')])+k+f'<div class="two" style="grid-template-columns:1fr">{c1}</div>'+t+fn('Gaps use the gapless time rules already in Time.')
    return page(body)
def miles():
    tr=[212,198,224,187,205,176];mi=[1284.6,1152.3,1401.8,1096.4,1238.9,1017.7];ed=[6,3,9,2,5,1]
    k=kpis([('Miles driven',f'{sum(mi):,.1f}','GPS trips'),('Trips',str(sum(tr)),'Closed trips'),('Drive time',hrs(sum(TRAVEL))+' hrs',pc(sum(TRAVEL)/sum(WORKED),1)+' of worked hours'),('Corrected by the office',str(sum(ed)),'Trips with edited miles'),('Reimbursement',m(sum(mi)*.70,2),'At $0.70 a mile')])
    rows=[[f'<b>{TECHS[i]}</b>',str(tr[i]),f'{mi[i]:,.1f}',str(ed[i]),hrs(TRAVEL[i]),f'{mi[i]/tr[i]:.1f}',f'{TRAVEL[i]/WORKED[i]*100:.1f}%',m(mi[i]*.70,2)] for i in range(6)]
    t=card('Travel time and miles by tech','',table([('Tech',''),('Trips','n'),('Miles','n'),('Edited','n'),('Drive hrs','n'),('Avg miles / trip','n'),('Drive % of work','n'),('Reimbursable','n')],rows,['All techs',str(sum(tr)),f'{sum(mi):,.1f}',str(sum(ed)),hrs(sum(TRAVEL)),f'{sum(mi)/sum(tr):.1f}',pc(sum(TRAVEL)/sum(WORKED),1),m(sum(mi)*.70,2)],go=True),pad=False,cls='mb')
    c1=card('Miles by tech','',hbars([(TECHS[i],[('c1',mi[i])],f'{mi[i]:,.1f}','mi') for i in range(6)],1500,lw=150,vw=140))
    c2=card('Drive hours by tech','',hbars([(TECHS[i],[('c3',TRAVEL[i])],hrs(TRAVEL[i]),'hrs') for i in range(6)],70,lw=150,vw=140))
    CR=[('Dec 2','Marcus Bell','T-4590 to T-4602','28.4','18.0','Office','GPS dropped in a garage'),('Nov 25','Jordan Reyes','Shop to T-4561','14.1','22.5','Office','Detour for parts'),('Nov 19','Dana Whitfield','T-4533 to T-4540','9.8','11.6','Office','Gap filled')]
    t2=card('Trips corrected by the office','Kept in the trip history, with who changed it and why.',table([('Date',''),('Tech',''),('Trip',''),('Recorded','n'),('Corrected','n'),('Changed by',''),('Reason','')],[[a,f'<b>{b}</b>',c,d,e,f,g] for a,b,c,d,e,f,g in CR]),pad=False)
    body=head('Travel time and miles','Drive time and GPS miles by tech.')+toolbar([daterange(),flt('Tech','All techs'),flt('Mileage rate','$0.70 a mile','pencil')])+k+f'<div class="two">{c1}{c2}</div>'+t+t2+fn('Miles come from GPS trips and show only when the miles feature is on. Existing: the Miles tab on Timesheets.')
    return page(body)
def edits():
    k=kpis([('Edited entries','38','1.4% of 2,716 entries'),('Edited by tech','24','Own entries, with a reason'),('Edited by office','14','Admin, Manager, Office'),('Hours added','+17.25','Net change'),('Top reason','Clock-out','Forgot to clock out, 12 edits')])
    rs=[('Forgot to clock out',12),('Wrong ticket',9),('Travel not logged',7),('Lunch not ended',6),('Other',4)]
    c1=card('Edits by reason','',hbars([(a,[('c1',b)],str(b),'') for a,b in rs],12,lw=180,vw=50))
    ED=[('Dec 3','Dana Whitfield','T-4801 Work','3:00 PM to 4:30 PM','3:00 PM to 5:15 PM','+2.25','Alex Morgan','Dec 4, 8:12 AM','Forgot to clock out'),('Dec 2','Marcus Bell','T-4790 Travel','Not logged','1:10 PM to 1:50 PM','+0.75','Marcus Bell','Dec 2, 6:40 PM','Travel not logged'),('Dec 2','Tom Okafor','T-4788 Work','9:00 AM to 11:00 AM','9:00 AM to 10:30 AM','-1.50','Casey Brooks','Dec 3, 9:05 AM','Wrong ticket, moved'),('Dec 1','Priya Nair','Lunch','12:00 PM to 2:30 PM','12:00 PM to 12:30 PM','-2.00','Priya Nair','Dec 1, 4:55 PM','Lunch not ended'),('Nov 30','Jordan Reyes','T-4777 Work','1:00 PM to 3:00 PM','1:00 PM to 3:30 PM','+0.50','Alex Morgan','Dec 1, 7:50 AM','Forgot to clock out'),('Nov 30','Elena Vasquez','T-4771 Work','8:00 AM to 12:00 PM','8:00 AM to 11:45 AM','-0.25','Elena Vasquez','Nov 30, 12:10 PM','Late clock-in')]
    t=card('Time edits','Every entry changed after it was recorded.',table([('Date',''),('Person',''),('Entry',''),('Before',''),('After',''),('Change','n'),('Edited by',''),('Reason','')],[[a,f'<b>{b}</b>',c,d,e,f'<b>{f}</b>',f'{g}<span class="sub">{h}</span>',i] for a,b,c,d,e,f,g,h,i in ED]+[['32 more','','','','','','','']],go=True),pad=False)
    body=head('Time edits audit','Who changed time entries, when and why.')+toolbar([daterange(),flt('Person','Everyone'),flt('Edited by','Anyone'),flt('Reason','All')])+k+f'<div class="two" style="grid-template-columns:1fr">{c1}</div>'+t+fn('Admin and Manager only. Before and after values need the activity log or a new edit history.')
    return page(body)
