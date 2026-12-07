import os,json
d=os.path.dirname(os.path.abspath(__file__))
r=lambda f: open(os.path.join(d,f)).read()
# Icon paths are copied verbatim from the tech app's src/icons/mockupPaths.json (tech main b756c32b).
paths=json.load(open(os.path.join(d,'ref','mockupPaths.json')))
names=['backarrow','check','camera','clock','cpu','flag','info','search','x','lock','plus','menu','chev']
icons='var ICON='+json.dumps({n:paths[n] for n in names})+';\n'
out=r('shell.html').replace('/*CSS*/',r('style.css')).replace('/*JS*/',icons+r('lib.js')+'\n'+r('app.js'))
open(os.path.join(d,'..','task-cards-mockup-v4.html'),'w').write(out)
print('built',len(out))
