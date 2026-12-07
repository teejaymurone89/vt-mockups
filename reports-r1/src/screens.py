from rep import *
import prof,biz,ops,home,tech
D,P=1280,1024
SCREENS=[
 ('00a-reports-home',lambda:home.home(),D,800,'Reports home'),
 ('00b-reports-home-date-range',lambda:home.home(pop=True),D,800,'Reports home, date range open'),
 ('00c-schedule-email-modal',lambda:home.modal(),D,800,'Schedule email'),
 ('R01a-profitability-overview',lambda:prof.overview(),D,800,'Profitability: overview'),
 ('R01b-profitability-rate-check',lambda:prof.ratecheck(),D,800,'Profitability: rate check'),
 ('R01c-profitability-upsell',lambda:prof.upsell(),D,800,'Profitability: upsell'),
 ('R01d-profitability-commission-planner',lambda:prof.commission(),D,800,'Profitability: commission planner'),
 ('R01e-profitability-drill-down',lambda:prof.drill(),D,800,'Profitability: drill-down'),
 ('R02a-tech-performance-overview',lambda:tech.overview(),D,800,'Technician performance: overview'),
 ('R02b-tech-time-and-cost-vs-average',lambda:tech.vsavg(),D,800,'Technician performance: time and cost vs average'),
 ('R02c-tech-drill-down',lambda:tech.drill(),D,800,'Technician performance: one tech'),
 ('R02d-tech-performance-overview-dark',lambda:tech.overview(dark=True),D,800,'Technician performance: overview, dark'),
 ('B01-owner-dashboard',lambda:biz.owner(),D,800,'Owner dashboard'),
 ('B02-revenue-trend-and-forecast',lambda:biz.trend(),D,800,'Revenue trend and forecast'),
 ('B03-recurring-revenue',lambda:biz.recurring(),D,800,'Recurring revenue'),
 ('B04-customer-profitability',lambda:biz.customers(),D,800,'Customer profitability and concentration'),
 ('B05-cash-and-ar',lambda:biz.cashar(),D,800,'Cash and AR'),
 ('B06-backlog',lambda:biz.backlog(),D,800,'Backlog'),
 ('B07-pipeline-forecast',lambda:biz.pipeline(),D,800,'Sales pipeline forecast'),
 ('B08-revenue-and-profit-per-tech',lambda:biz.pertech(),D,800,'Revenue and gross profit per tech'),
 ('B09-labor-and-overtime',lambda:biz.labor(),D,800,'Labor and overtime cost'),
 ('B10-retention-and-lost-accounts',lambda:biz.retention(),D,800,'Customer retention and lost accounts'),
 ('O01-timesheets',lambda:ops.timesheets(),D,800,'Timesheets (existing)'),
 ('O02-tech-utilization',lambda:ops.utilization(),D,800,'Tech utilization, export menu open'),
 ('O03-open-tickets-by-age',lambda:ops.aging(),D,800,'Open tickets by age'),
 ('O04-inspections-due-and-overdue',lambda:ops.inspdue(),D,800,'Inspections due and overdue'),
 ('O05-first-time-fix-and-callbacks',lambda:ops.ftf(),D,800,'First-time fix rate and callbacks'),
 ('O06-open-inspection-deficiencies',lambda:ops.deficiencies(),D,800,'Open inspection deficiencies'),
 ('O07-timesheet-exceptions',lambda:ops.exceptions(),D,800,'Timesheet exceptions'),
 ('O08-travel-time-and-miles',lambda:ops.miles(),D,800,'Travel time and miles'),
 ('O09-time-edits-audit',lambda:ops.edits(),D,800,'Time edits audit'),
 ('D01-reports-home-dark',lambda:home.home(dark=True),D,800,'Reports home, dark'),
 ('P01-ipad-reports-home',lambda:home.home(pad=True),P,1366,'iPad: Reports home'),
 ('P02-ipad-profitability-overview',lambda:prof.overview(pad=True),P,1366,'iPad: Profitability overview'),
 ('P03-ipad-owner-dashboard',lambda:biz.owner(pad=True),P,1366,'iPad: Owner dashboard'),
 ('P04-ipad-tech-performance',lambda:tech.overview(pad=True),P,1366,'iPad: Technician performance'),
]
if __name__=='__main__':
    for n,f,w,h,t in SCREENS: open(f'{HERE}/{n}.html','w').write(f())
    print('built',len(SCREENS))
