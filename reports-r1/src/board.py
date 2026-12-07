import asyncio,os
from playwright.async_api import async_playwright
from screens import SCREENS,HERE
OUT=os.path.dirname(HERE)
T={n:t for n,f,w,h,t in SCREENS}
def fig(n,w=400):
    return f'<figure style="width:{w}px"><img src="../{n}.png" style="width:{w}px;height:{int(w*1.05)}px;object-fit:cover;object-position:top;display:block;border:1px solid #c9d5de;border-radius:10px"><figcaption><b>{n.split("-")[0]}</b> {T[n]}</figcaption></figure>'
names=[n for n,*_ in SCREENS]
def grp(p): return ''.join(fig(n) for n in names if n.startswith(p))
def sec(title,sub,pfx,w=400):
    return f'<h2>{title}</h2><div class="sb">{sub}</div><div class="grid">'+''.join(fig(n,w) for p in pfx for n in names if n.startswith(p))+'</div>'
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;background:#E7EDF0;font-family:Arial,Helvetica,sans-serif;color:#0f172a;padding:48px;width:1800px;box-sizing:border-box}}
h1{{font-family:"Open Sans",Arial,sans-serif;font-size:40px;margin:0}}.sub{{font-size:19px;color:#475b6c;margin:6px 0 10px}}
h2{{font-family:"Open Sans",Arial,sans-serif;font-size:26px;margin:46px 0 4px}}.sb{{font-size:17px;color:#475b6c;margin-bottom:18px}}
.grid{{display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start}}
figure{{margin:0}}figcaption{{font-size:15px;margin-top:8px;color:#24394B}}figcaption b{{background:#24394B;color:#fff;border-radius:6px;padding:2px 8px;margin-right:6px}}
</style></head><body>
<h1>VeraTracks office Reports</h1><div class="sub">Thumbnails show the top of each screen. Mockups with example data for Northgate Fire &amp; Security. Not built yet. Every screen carries an Example data badge.</div>
{sec('Reports home','Favorites, grouped tiles, one date range for every report, and Schedule email.',['00','D0'])}
{sec('Profitability (flagship)','Where the company makes its money. Five screens.',['R01'])}
{sec('Technician performance and profitability','Profit per tech and like-for-like time against the company average. Admin and Manager only.',['R02'])}
{sec('Business (owner-level)','Ten reports for the owner. AR aging and unbilled work live in Cash and AR; MRR and renewals in Recurring revenue.',['B'])}
{sec('Operational','Nine reports. Four exist today as API or page; the rest are new.',['O'])}
{sec('iPad, 1024 by 1366','Home, Profitability overview, Owner dashboard and Technician performance.',['P'],560)}
</body></html>'''
open(HERE+'/board.html','w').write(html)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await b.new_page(viewport={'width':1800,'height':1000},device_scale_factor=1)
    await pg.goto('file://'+HERE+'/board.html');await pg.wait_for_timeout(800)
    print('board sw',await pg.evaluate('document.documentElement.scrollWidth'))
    await pg.screenshot(path=OUT+'/00-overview-board.png',full_page=True);await b.close()
asyncio.run(main())
