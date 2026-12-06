import asyncio,os
from PIL import Image
from playwright.async_api import async_playwright
from screens import SCREENS,HERE
OUT=os.path.dirname(HERE)
W=440;COLS=5;GAP=28
def fig(n,t):
    return f'<figure style="width:{W}px"><img src="../{n}.png" style="width:{W}px;display:block;border:1px solid #c9d5de;border-radius:8px"><figcaption><b>{n.split("-")[0] if n[0]!="a" else "A"+n.split("-")[1]}</b> {t}</figcaption></figure>'
def height(n):
    w,h=Image.open(f'{OUT}/{n}.png').size;return h*W/w+46
def section(title,items,extra=None):
    cols=[[] for _ in range(COLS)];hs=[0]*COLS
    if extra:
        cols[0].append(extra[0]);hs[0]+=extra[1]
    for n,t in items:
        i=hs.index(min(hs));cols[i].append(fig(n,t));hs[i]+=height(n)+GAP
    inner=''.join(f'<div class="col">{"".join(c)}</div>' for c in cols)
    return f'<h2>{title}</h2><div class="cols">{inner}</div>'
S=[(n,t) for n,f,w,h,t in SCREENS]
r1=[x for x in S if x[0][:2] in ('01','02','03','04','05','06','07','08','09','10')]
r2=[x for x in S if x[0][:2] in ('11','12','13','14','15','16','17','18','19','20','21')]
ad=[x for x in S if x[0].startswith('admin')]
leg1='''<div class="leg"><h3>Round 2 changes</h3><ul>
<li>Users and roles stays in Admin. Its tile now opens Admin.</li>
<li>Time format is display only, for office and tech. Billing rounding is its own card.</li>
<li>Admin and Manager edit. Other roles see read-only cards (screen 20).</li>
<li>Customer types and contact roles join Tables and lists.</li>
<li>New pages 11 to 19, and Admin pages admin-01 to admin-08 from main 5bf61a6f.</li>
<li>Round 3: tones are company only, cost chips are estimates, D-Tools mapping (21), Admin tile home (admin-00) with no tabs, deactivate confirm (admin-09).</li></ul></div>'''
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;background:#E7EDF0;font-family:Arial,Helvetica,sans-serif;color:#0f172a;padding:48px}}
h1{{font-family:"Open Sans",Arial,sans-serif;font-size:40px;margin:0}}.sub{{font-size:19px;color:#475b6c;margin:6px 0 10px}}
h2{{font-family:"Open Sans",Arial,sans-serif;font-size:26px;margin:44px 0 18px}}
.cols{{display:flex;gap:{GAP}px;align-items:flex-start}}.col{{display:flex;flex-direction:column;gap:{GAP}px}}
figure{{margin:0}}figcaption{{font-size:16px;margin-top:8px;color:#24394B}}figcaption b{{background:#24394B;color:#fff;border-radius:6px;padding:2px 8px;margin-right:6px}}
.leg{{width:{W}px;background:#fff;border:1px solid #c9d5de;border-radius:14px;padding:22px 26px;box-sizing:border-box}}.leg h3{{font-family:"Open Sans",Arial,sans-serif;font-size:21px;margin:0 0 10px}}.leg li{{font-size:16.5px;line-height:1.5;margin-bottom:8px}}
</style></head><body>
<h1>VeraTracks office Settings and Admin redesign</h1><div class="sub">Mockups with example data for Northgate Fire &amp; Security. Not built yet. SETTINGS-NAV-T01, rounds 1 to 3.</div>
{section("Round 1: home, Scheduling and time, Tables and lists, Billing and quotes, search, dark, iPad",r1)}
{section("Round 2: the rest of Settings, plus a view-only role",r2,(leg1,400))}
{section("Admin pages: tile home, no tabs (from office main 5bf61a6f)",ad)}
</body></html>'''
open(HERE+'/board.html','w').write(html)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    tw=COLS*W+(COLS-1)*GAP+96
    pg=await b.new_page(viewport={'width':tw,'height':1000},device_scale_factor=1)
    await pg.goto('file://'+HERE+'/board.html');await pg.wait_for_timeout(600)
    print('board',tw,await pg.evaluate('[document.documentElement.scrollWidth,document.documentElement.scrollHeight]'))
    await pg.screenshot(path=OUT+'/00-overview-board.png',full_page=True);await b.close()
asyncio.run(main())
