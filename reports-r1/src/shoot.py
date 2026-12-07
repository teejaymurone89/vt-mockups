import asyncio,os,re,json,sys
from playwright.async_api import async_playwright
from screens import SCREENS,HERE
OUT=os.path.dirname(HERE)
EMO=re.compile('[\U0001F000-\U0001FFFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D\u25A0-\u25FF\u2190-\u21FF\u2300-\u23FF]')
JS='''()=>{
 const vw=document.documentElement.clientWidth;const res={over:[],small:[],trunc:[],contrast:[],sw:document.documentElement.scrollWidth,vw};
 const parse=c=>{const m=c.match(/[\\d.]+/g).map(Number);return {r:m[0],g:m[1],b:m[2],a:m.length>3?m[3]:1}};
 const lum=c=>{const f=v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)};return 0.2126*f(c.r)+0.7152*f(c.g)+0.0722*f(c.b)};
 const bgOf=e=>{while(e){const c=parse(getComputedStyle(e).backgroundColor);if(c.a>0.5)return c;e=e.parentElement}return {r:255,g:255,b:255,a:1}};
 for(const e of document.body.querySelectorAll('*')){
  const r=e.getBoundingClientRect();const cs=getComputedStyle(e);
  if(r.width&&r.right>vw+1)res.over.push(e.tagName+'.'+String(e.className.baseVal??e.className).slice(0,30));
  const own=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
  if(own){
   if(parseFloat(cs.fontSize)<11)res.small.push(e.textContent.trim().slice(0,25));
   if((e.scrollWidth>e.clientWidth+1&&cs.display!=='inline')||cs.textOverflow==='ellipsis')res.trunc.push(e.textContent.trim().slice(0,25));
   const fg=parse(cs.color),bg=bgOf(e);const L1=lum(fg),L2=lum(bg);const cr=(Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
   const big=parseFloat(cs.fontSize)>=18.66||(parseFloat(cs.fontSize)>=14&&parseInt(cs.fontWeight)>=700);
   if(cr<(big?3:4.5)&&!e.closest('.dim'))res.contrast.push(e.textContent.trim().slice(0,25)+' '+cr.toFixed(2));
  }
 }
 // text overflowing its own card/row
 for(const e of document.querySelectorAll('.card,.tile,.opt,.btn,.pick,.chip,.pill,.seg')){if(e.scrollWidth>e.clientWidth+1)res.trunc.push('box '+e.className.slice(0,20))}
 for(const e of document.querySelectorAll('svg.chart')){const pe=e.parentElement,cs2=getComputedStyle(pe),pw=pe.getBoundingClientRect().width-parseFloat(cs2.paddingLeft)-parseFloat(cs2.paddingRight),r=e.getBoundingClientRect();if(r.width>pw+1)res.over.push('svg.chart '+Math.round(r.width)+'>'+Math.round(pw))}
 for(const e of document.querySelectorAll('svg text')){if(parseFloat(getComputedStyle(e).fontSize)<11)res.small.push('svg text')}
 return res}'''
async def main():
  res={'files':[],'issues':[],'errors':[]};
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name,f,w,h,t in SCREENS:
      pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=2)
      pg.on('console',lambda m:m.type=='error' and res['errors'].append(m.text));pg.on('pageerror',lambda e:res['errors'].append(str(e)))
      await pg.goto('file://'+HERE+f'/{name}.html');await pg.wait_for_timeout(250)
      m=await pg.evaluate(JS)
      html=await pg.content();em=sorted(set(EMO.findall(html)))
      if m['over'] or m['sw']>m['vw']:res['issues'].append((name,'overflow',m['over'][:4],m['sw']))
      if m['small']:res['issues'].append((name,'small text',m['small'][:4]))
      if m['trunc']:res['issues'].append((name,'truncation',m['trunc'][:4]))
      if m['contrast']:res['issues'].append((name,'low contrast',m['contrast'][:6]))
      if em:res['issues'].append((name,'emoji',em))
      fn=f'{OUT}/{name}.png';await pg.screenshot(path=fn,full_page=True);res['files'].append(fn)
      dims=await pg.evaluate('[document.documentElement.scrollWidth,document.documentElement.scrollHeight]');print(name,dims)
      await pg.close()
    await b.close()
  json.dump(res,open(HERE+'/check.json','w'),indent=1)
  print(len(res['files']),'issues:',json.dumps(res['issues'],indent=1),'errors:',res['errors'])
asyncio.run(main())
