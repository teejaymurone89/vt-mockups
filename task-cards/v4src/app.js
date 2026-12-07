/* ===================== APP ===================== */
var S,nextId;
/*ICONS*/
function ic(n,sz,w){return '<svg class="ic" width="'+sz+'" height="'+sz+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="'+(w||2)+'" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+ICON[n]+'</svg>';}
var STEP_NAMES=['Checked','Found','Fixed','Status'];
var BAD=['yes','no','ok','okay','done','n/a','na','fixed','good','y','n','k','fine','none','checked'];
function sysName(k){for(var i=0;i<SYSTEMS.length;i++)if(SYSTEMS[i].k===k)return SYSTEMS[i].n;return '';}
function devByName(n){for(var i=0;i<DEVICES.length;i++)if(DEVICES[i].n===n)return DEVICES[i];return null;}
function unitById(id){for(var i=0;i<SITE.units.length;i++)if(SITE.units[i].id===id)return SITE.units[i];return null;}
function newTask(o,added){
  return {id:nextId++,title:o.title,added:!!added,sys:o.sys||'',svc:o.svc||'Service',issue:o.issue||'',zone:o.zone||null,guess:o.guess||null,
    device:o.device||'',newDevice:'',unitId:o.unitId||null,prelinked:!!o.unitId,newUnit:null,pickDev:false,devQ:'',
    confirmed:false,cond:'',condOther:'',cause:'',causeOther:'',fix:'',fixOther:'',part:'',qty:1,verify:'',fixedAuto:false,
    status:'',reason:'',reasonOther:'',photos:0,d:['','','',''],showD:[false,false,false,false],cur:0};
}
function reset(){nextId=1;S={tasks:ASSIGNED.map(function(o){return newTask(o);}),screen:'task',idx:0,fromReview:false,adding:false,addText:'',notes:'',done:false,sheet:null};render();top();}

/* ---------- validation ---------- */
function isBad(s){return BAD.indexOf(s.trim().toLowerCase().replace(/[.!]+$/,''))>=0;}
function validText(s){s=(s||'').trim();return !!s&&!isBad(s)&&s.split(/\s+/).length>=3;}
function shortOk(s){s=(s||'').trim();return !!s&&!isBad(s);}
function detailOk(s){s=(s||'').trim();return !s||(!isBad(s)&&s.split(/\s+/).length>=2);}
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}

/* ---------- resolved option sets for a task ---------- */
function dev(t){if(t.device==='__new')return {n:t.newDevice,sn:t.newDevice,al:[],sys:[t.sys],cat:'New device',fam:'generic',isNew:true};return t.device?devByName(t.device):null;}
function fam(t){var d=dev(t);return FAM[d?d.fam:'generic'];}
function svc(t){return SVC[t.svc]||SVC.Service;}
function likely(t){return ISSUES[t.issue]||[];}
function condRanked(t){var f=fam(t).cond,lk=likely(t);return lk.filter(function(c){return f.indexOf(c)>=0;}).concat(f.filter(function(c){return lk.indexOf(c)<0;}));}
function fixList(t){return svc(t).fixes||fam(t).fix;}
function unitsFor(t){return SITE.units.filter(function(u){return u.type===t.device;});}
function linked(t){return t.unitId?unitById(t.unitId):null;}
function hasUnit(t){return !!t.unitId||!!(t.newUnit&&nuOk(t));}
function nuOk(t){var n=t.newUnit;return !!n&&!!n.loc&&(n.loc!=='Other'||shortOk(n.locOther));}
function siteLocs(){var a=[];SITE.units.forEach(function(u){if(a.indexOf(u.loc)<0)a.push(u.loc);});SITE.extraLocs.forEach(function(l){if(a.indexOf(l)<0)a.push(l);});return a;}
function locsFor(t){var a=[];SITE.units.forEach(function(u){if(u.sys===t.sys&&a.indexOf(u.loc)<0)a.push(u.loc);});siteLocs().forEach(function(l){if(a.indexOf(l)<0)a.push(l);});return a;}
function zonesFor(t){var a=[];if(t.zone)a.push('Zone '+t.zone);SITE.units.forEach(function(u){if(u.sys===t.sys&&u.zone&&a.indexOf('Zone '+u.zone)<0)a.push('Zone '+u.zone);});for(var z=1;z<=16;z++)if(a.indexOf('Zone '+z)<0)a.push('Zone '+z);return ['No zone'].concat(a);}

/* device ranking */
function suggestedDevices(t){
  var out=[];function add(n){if(n&&out.indexOf(n)<0&&devByName(n))out.push(n);}
  if(t.guess)add(t.guess);
  SITE.units.forEach(function(u){if(u.sys===t.sys&&t.zone&&u.zone===t.zone)add(u.type);});
  SITE.units.forEach(function(u){if(u.sys===t.sys)add(u.type);});
  DEVICES.forEach(function(d){if(d.sys.indexOf(t.sys)>=0)add(d.n);});
  DEVICES.forEach(function(d){if(d.sys.indexOf('*')>=0)add(d.n);});
  return out;
}
function devMatch(d,q){
  var words=q.toLowerCase().trim().split(/\s+/).filter(Boolean);if(!words.length)return 0;
  var hay=(d.n+' '+d.al.join(' ')).toLowerCase().replace(/[()\/,\-°]/g,' ');var toks=hay.split(/\s+/);
  var all=words.every(function(w){return toks.some(function(k){return k.indexOf(w)===0;});});
  if(!all)return 0;
  var ql=q.toLowerCase().trim(),s=1;
  if(d.al.indexOf(ql)>=0)s+=3;
  if(d.n.toLowerCase().indexOf(ql)===0)s+=2;
  return s;
}
function searchDevices(t,q){
  var siteTypes=[];SITE.units.forEach(function(u){if(u.sys===t.sys&&siteTypes.indexOf(u.type)<0)siteTypes.push(u.type);});
  var hits=DEVICES.map(function(d){return {d:d,s:devMatch(d,q)};}).filter(function(x){return x.s>0;}).sort(function(a,b){return b.s-a.s;});
  var g={site:[],sys:[],other:[]};
  hits.forEach(function(x){if(siteTypes.indexOf(x.d.n)>=0)g.site.push(x.d);else if(x.d.sys.indexOf(t.sys)>=0||x.d.sys.indexOf('*')>=0)g.sys.push(x.d);else g.other.push(x.d);});
  return g;
}
function guessDevice(title){
  var s=' '+title.toLowerCase().replace(/[^a-z0-9 ]/g,' ')+' ',best=null,bl=0;
  DEVICES.forEach(function(d){[d.sn.toLowerCase()].concat(d.al).forEach(function(a){if(a.length>bl&&s.indexOf(' '+a+' ')>=0){best=d;bl=a.length;}});});
  return best;
}

/* ---------- step completion ---------- */
function stepDone(t,i){
  if(!detailOk(t.d[i]))return false;
  if(i===0)return t.confirmed;
  if(i===1){
    if(!dev(t)||!hasUnit(t)||!t.cond)return false;
    if(t.cond==='Other')return validText(t.condOther);
    if(t.cond==='NONE')return true;
    if(!t.cause)return false;
    return t.cause!=='Other'||validText(t.causeOther);
  }
  if(i===2){
    if(t.fixedAuto)return true;
    if(!t.fix||!t.verify)return false;
    if(t.fix==='Other')return validText(t.fixOther);
    if(/^Replaced/.test(t.fix))return shortOk(t.part)&&t.qty>=1;
    return true;
  }
  if(!t.status)return false;
  if(GOOD[t.status])return true;
  if(!t.reason)return false;
  return t.reason!=='Other'||validText(t.reasonOther);
}
function canCont(t,i){return i===0?detailOk(t.d[0]):stepDone(t,i);}
function photoMissing(t){return !!PHOTO_REQ[t.status]&&t.photos===0;}
function doneCount(t){var n=0;for(var i=0;i<4;i++)if(stepDone(t,i))n++;return n;}
function taskComplete(t){return !!t.sys&&doneCount(t)===4&&!photoMissing(t);}
function firstOpen(t){for(var i=0;i<4;i++)if(!stepDone(t,i))return i;return -1;}
function needs(t){if(!t.sys)return ['System'];var n=[];for(var i=0;i<4;i++)if(!stepDone(t,i))n.push(STEP_NAMES[i]);if(photoMissing(t))n.push('Photo');return n;}
function allComplete(){return S.tasks.every(taskComplete);}

/* ---------- repeat issue ---------- */
function repeatInfo(t){
  var u=linked(t);if(!u)return null;
  var cutoff=(+TODAY.slice(0,4)-1)+TODAY.slice(4),cnt={};
  u.hist.forEach(function(h){if(h.date>=cutoff)cnt[h.cond]=(cnt[h.cond]||0)+1;});
  var today=t.cond&&t.cond!=='NONE'&&t.cond!=='Other'?t.cond:null;if(today)cnt[today]=(cnt[today]||0)+1;
  var best=null;Object.keys(cnt).forEach(function(c){if(cnt[c]>=2&&(!best||cnt[c]>cnt[best]))best=c;});
  if(!best)return null;
  return {cond:best,n:cnt[best],word:best.split(/[ \/]/)[0].toLowerCase(),incl:best===today};
}

/* ---------- sentence templates ---------- */
var G='\u2063___\u2063';
function cap(s){return s.charAt(0).toUpperCase()+s.slice(1);}
function lc(s){return s.split(' ').map(function(w){return /[A-Z].*[A-Z]/.test(w)?w:w.toLowerCase();}).join(' ');}
function endDot(s){s=s.trim();return /[.!?]$/.test(s)?s:s+'.';}
function noDot(s){return s.trim().replace(/[.!?]+$/,'');}
function lcFirst(s){return s.charAt(0).toLowerCase()+s.slice(1);}
function detail(t,i){var s=(t.d[i]||'').trim();return s&&detailOk(s)?' '+endDot(cap(s)):'';}
function dn(t){var d=dev(t);return d?lc(d.sn):G;}
function unitWhere(u){return (u.zone?'Zone '+u.zone+', ':'')+u.loc;}
function whereS(t){
  var u=linked(t);if(u)return unitWhere(u);
  var n=t.newUnit;if(!n||!n.loc)return G;
  var l=n.loc==='Other'?(n.locOther.trim()||G):n.loc;
  return (n.zone&&n.zone!=='No zone'?n.zone+', ':'')+l;
}
function checkedS(t){return (t.sys?sysName(t.sys)+' – ':'')+endDot(t.title)+detail(t,0);}
function causeP(t){if(!t.cause)return G;if(t.cause==='Unknown')return 'cause unknown';if(t.cause==='Other')return t.causeOther.trim()?lcFirst(noDot(t.causeOther)):G;return lc(t.cause);}
function foundS(t){
  var d=dev(t),base=(d?d.sn:G)+' ('+whereS(t)+')';
  if(!t.cond)return base+' '+G+'.';
  if(t.cond==='NONE')return base+' '+svc(t).noneS+'.'+detail(t,1);
  if(t.cond==='Other')return base+': '+(t.condOther.trim()?lcFirst(endDot(t.condOther)):G+'.')+detail(t,1);
  var cp=CP[t.cond]||[lc(t.cond),null],eff=cp[1]===null?fam(t).eff:cp[1];
  return base+' '+cp[0]+' ('+causeP(t)+')'+(eff?', '+eff:'')+'.'+detail(t,1);
}
function partDefault(fix,t){var r=fix.replace(/^Replaced\s*/,'');if(!r||/device|^detector$|station|strike\/lock|on site|existing|camera|reader|communicator/.test(r))return dev(t)?lc(dev(t).sn):'';return r;}
function actionP(t){
  if(!t.fix)return G;
  if(t.fix==='Other')return t.fixOther.trim()?cap(noDot(t.fixOther)):G;
  if(/^Replaced/.test(t.fix))return 'Replaced the '+(t.part.trim()?lc(t.part.trim()):G)+' (qty '+t.qty+')';
  var tp=FXP[t.fix]||(t.fix+' the {d}'),d=dn(t);
  var s=tp.replace('{d}',d);if(d==='wiring / circuit'||d==='wiring')s=s.replace(' at the '+d,'');return s;
}
function verifyP(t){return t.verify?VFP[t.verify]:' and '+G+'.';}
function fixedS(t){if(t.fixedAuto)return svc(t).noFixS+detail(t,2);return actionP(t)+verifyP(t)+detail(t,2);}
function reasonP(t){
  var d=dn(t),st=t.status,quote=(st==='Needs quote'||st==='Temporary fix'),order=(st==='Needs parts');
  switch(t.reason){
    case 'Replacement needed':return order?'a replacement '+d+' needs to be ordered':quote?'a replacement '+d+' needs to be quoted':'a replacement '+d+' is needed';
    case 'Repair needed':return quote?'a repair needs to be quoted':'a repair is needed';
    case 'Parts on order':return 'parts are on order';
    case 'Return visit needed':return 'a return visit is needed to finish the work';
    case 'Customer declined':return 'the customer declined the repair';
    case 'No access':return 'access to the area was not available';
    case 'Needs programming':return 'programming changes are needed';
    case 'Monitoring company follow-up':return 'the monitoring company needs to follow up';
    case 'Other':return t.reasonOther.trim()?lcFirst(noDot(t.reasonOther)):G;
  }
  return G;
}
function statusS(t){if(!t.status)return G+'.';if(GOOD[t.status])return GOOD[t.status]+detail(t,3);return t.status+'; '+reasonP(t)+'.'+detail(t,3);}
var SENT=[checkedS,foundS,fixedS,statusS];
function pvHtml(s){return esc(s).split(G).join('<span class="gap">&nbsp;</span>');}
function notesLines(){
  var L=[];
  S.tasks.forEach(function(t,i){
    L.push([1,(i+1)+') Checked: '+checkedS(t)+(t.added?' (Added by tech)':'')]);
    L.push([2,'A) Found: '+(stepDone(t,1)?foundS(t):'—')]);
    L.push([2,svc(t).fixLbl+': '+(stepDone(t,2)?fixedS(t):'—')]);
    L.push([2,'C) Status: '+(stepDone(t,3)?statusS(t):'—')]);
    if(t.device==='__new'&&t.newDevice)L.push([2,'⚑ New device type “'+t.newDevice.trim()+'” added by tech – office review.']);
  });
  if(S.notes.trim()){L.push([0,'']);L.push([1,'Tech notes: '+S.notes.trim()]);}
  return L;
}
function notesText(){return notesLines().map(function(l){return (l[0]===2?'   ':'')+l[1];}).join('\n');}
function notesHtml(){return notesLines().map(function(l){return '<div class="n'+l[0]+'">'+(esc(l[1])||'&nbsp;')+'</div>';}).join('');}

/* ---------- grid UI ---------- */
function gb(v,label,on,act,id,extra){return '<button class="gb'+(on?' on':'')+(extra||'')+'" data-act="'+act+'"'+(id!=null?' data-id="'+id+'"':'')+' data-v="'+esc(v)+'"><span>'+esc(label)+'</span></button>';}
/* items: array of [value,label,extraClass]; moreField: opens the More sheet */
function grid(items,sel,act,id,moreField,cls){
  var h='<div class="grid'+(cls?' '+cls:'')+'">'+items.map(function(it){return gb(it[0],it[1],it[0]===sel,act,id,it[2]);}).join('');
  if(items.length%2)h+='<div class="gb empty" aria-hidden="true"></div>';
  if(moreField)h+='<button class="gb more" data-act="more" data-id="'+id+'" data-v="'+moreField+'"><span>More…</span></button>';
  return h+'</div>';
}
function topN(list,sel,n){var top=list.slice(0,n);if(sel&&list.indexOf(sel)>=0&&top.indexOf(sel)<0)top[n-1]=sel;else if(sel&&sel!=='Other'&&list.indexOf(sel)<0&&top.indexOf(sel)<0)top[n-1]=sel;return top;}
function optGrid(list,sel,act,id,field,mark){
  var hasMore=list.length>6,top=hasMore?topN(list,sel,6):list.slice();
  if(sel==='Other'){if(hasMore)top[5]='Other';else top.push('Other');}
  return grid(top.map(function(v){return [v,v==='Other'?'Other…':v,mark&&mark.indexOf(v)>=0?' lk':''];}),sel,act,id,hasMore?field:null);
}

/* ---------- step renderers ---------- */
function txt(k,t,ph,validator,msg){
  var v=k.indexOf('nu.')===0?t.newUnit[k.slice(3)]:t[k],bad=v.trim()&&!validator(v);
  return '<input type="text" data-in="'+k+'" data-id="'+t.id+'" data-val="'+validator.name+'" data-msg="'+esc(msg)+'" placeholder="'+esc(ph)+'" value="'+esc(v)+'"'+(bad?' class="bad"':'')+'><div class="err" id="e-'+k+t.id+'">'+(bad?esc(msg):'')+'</div>';
}
function photos(t){var h='<div class="photos">';for(var i=0;i<t.photos;i++)h+='<div class="thumb">'+ic('camera',18)+'<b data-act="delphoto" data-id="'+t.id+'">×</b></div>';return h+'<button class="pbtn" data-act="photo" data-id="'+t.id+'">'+ic('camera',17)+'Add photo</button></div>';}
function detailBox(t,i){
  var v=t.d[i],bad=v.trim()&&!detailOk(v);
  if(!(t.showD[i]||v))return '<button class="link" data-act="showd" data-id="'+t.id+'" data-v="'+i+'">+ Add detail (optional)</button>';
  return '<input type="text" data-in="d'+i+'" data-id="'+t.id+'" placeholder="Short detail, e.g. unit dated 2009" value="'+esc(v)+'"'+(bad?' class="bad"':'')+'><div class="err" id="e-d'+i+t.id+'">'+(bad?'Add a few words, or leave it blank':'')+'</div>';
}
function devResults(t){
  var q=t.devQ.trim();
  if(!q){var sug=suggestedDevices(t),top=topN(sug,t.device,6);
    return '<div class="sq">Suggested for '+esc(sysName(t.sys))+(t.zone?' · Zone '+t.zone:'')+'</div>'+grid(top.map(function(n){return [n,n];}),t.device,'device',t.id,'device');}
  return devGroups(searchDevices(t,q),t,q,'device');
}
function devGroups(g,t,q,act){
  var h='',cap=function(a,n){return a.slice(0,n);};
  if(g.site.length)h+='<div class="sq grp">At this site</div>'+grid(g.site.map(function(d){return [d.n,d.n];}),t.device,act,t.id);
  if(g.sys.length)h+='<div class="sq grp">'+esc(sysName(t.sys))+' devices</div>'+grid(cap(g.sys,8).map(function(d){return [d.n,d.n];}),t.device,act,t.id);
  if(g.other.length)h+='<div class="sq grp">Other systems</div>'+grid(cap(g.other,8).map(function(d){return [d.n,d.n+' · '+d.cat];}),t.device,act,t.id);
  if(!g.site.length&&!g.sys.length&&!g.other.length)h+='<div class="sq">No matching device type</div><button class="addnew" data-act="newdev" data-id="'+t.id+'">+ Add “'+esc(q)+'” as a new device <small>Flagged for office review</small></button>';
  return h;
}
function unitCard(t){
  var u=linked(t),d=dev(t),h='<div class="unit"><div class="ui">'+ic('cpu',18)+'</div><div class="ut"><b>'+esc(d.n)+'</b>';
  if(u)h+='<small>'+esc(unitWhere(u))+' · installed '+u.inst+(t.prelinked?' · linked from ticket':'')+'</small>';
  else h+='<small>New unit · history starts with this visit</small>';
  h+='</div><button class="link" data-act="chgdev" data-id="'+t.id+'">Change</button></div>';
  if(u){
    var r=repeatInfo(t);
    h+='<div class="hrow"><button class="hist" data-act="hist" data-id="'+t.id+'" id="histBtn'+t.id+'">'+ic('clock',17)+'Past service ('+u.hist.length+')</button>'+(r?'<span class="rep" id="rep'+t.id+'">Repeat: '+esc(r.word)+' '+r.n+'× in 12 mo</span>':'')+'</div>';
  }
  return h;
}
function stepOpen(t,i){
  var id=t.id,s=svc(t),h='<div class="step open"><div class="lbl">'+(i+1)+' · '+['Checked','A) Found',s.fixLbl,'C) Status'][i]+'</div>';
  if(i===0){
    h+='<div class="q">What was checked</div><div class="ro">'+esc(t.title)+'</div>';
  }else if(i===1){
    var d=dev(t);
    h+='<div class="q">What did you find?</div>';
    if(!d||t.pickDev){
      h+='<div class="sq req">Device / equipment</div><input type="search" class="srch" id="devq'+id+'" data-in="devQ" data-id="'+id+'" placeholder="Search devices…" value="'+esc(t.devQ)+'" autocomplete="off"><div id="devres'+id+'">'+devResults(t)+'</div>';
      if(t.pickDev&&d)h+='<button class="link" data-act="cancelpick" data-id="'+id+'">Cancel – keep '+esc(d.n)+'</button>';
    }else if(!t.unitId&&!t.newUnit){
      var us=unitsFor(t);
      h+='<div class="unit sel"><div class="ui">'+ic(d.isNew?'flag':'check',17)+'</div><div class="ut"><b>'+esc(d.n)+'</b><small>'+esc(d.isNew?'New device type · office review':d.cat)+'</small></div><button class="link" data-act="chgdev" data-id="'+id+'">Change</button></div>';
      h+='<div class="sq req">Which unit? <span class="muted">'+us.length+' on record at this site</span></div><div class="ulist">';
      h+=us.map(function(u){return '<button class="ub" data-act="unit" data-id="'+id+'" data-v="'+u.id+'"><b>'+esc((u.zone?'Zone '+u.zone+' · ':'')+u.loc)+'</b><small>'+esc(d.sn)+' · installed '+u.inst+' · '+(u.hist.length?u.hist.length+' past visit'+(u.hist.length>1?'s':''):'no past visits')+'</small></button>';}).join('');
      h+='<button class="ub new" data-act="newunit" data-id="'+id+'"><b>+ Add new unit</b><small>Not on record – pick where it is</small></button></div>';
    }else{
      h+=unitCard(t);
      if(t.newUnit){
        h+='<div class="sq req">Where is it?</div>'+optGrid(locsFor(t).concat([]),t.newUnit.loc,'nuloc',id,'loc');
        if(t.newUnit.loc==='Other')h+=txt('nu.locOther',t,'e.g. Unit 412 kitchen',shortOk,'Name the location');
        h+='<div class="sq">Zone (optional)</div>'+optGrid(zonesFor(t),t.newUnit.zone,'nuzone',id,'zone');
      }
    }
    if(d&&!t.pickDev&&(t.unitId||t.newUnit)){
      var lk=likely(t),cells=topN(condRanked(t),t.cond==='NONE'?'':t.cond,5);
      if(t.cond==='Other')cells[4]='Other';
      var items=cells.map(function(c){return [c,c==='Other'?'Other…':c,lk.indexOf(c)>=0?' lk':''];}).concat([['NONE',s.none,' none']]);
      h+='<div class="sq req">Condition'+(lk.length?' <span class="muted">● likely for “'+esc(t.issue)+'”</span>':'')+'</div>'+grid(items,t.cond,'cond',id,'cond');
      if(t.cond==='Other')h+='<div class="fu">'+txt('condOther',t,'Describe what you found',validText,'Add a few words describing what you found – “ok” or “yes” isn’t enough')+'</div>';
      else if(t.cond&&t.cond!=='NONE'){
        h+='<div class="fu"><div class="sq req">Cause</div>'+optGrid(fam(t).cause,t.cause,'cause',id,'cause');
        if(t.cause==='Other')h+=txt('causeOther',t,'What caused it?',validText,'Add a few words describing the cause');
        h+='</div>';
      }
      h+=photos(t);
    }
  }else if(i===2){
    h+='<div class="q">'+esc(s.fixQ)+'</div>';
    if(t.cond==='NONE')h+='<div class="grid">'+gb('x',s.noFix,t.fixedAuto,'norepair',id)+'<div class="gb empty"></div></div><div style="height:8px"></div>';
    if(!t.fixedAuto){
      h+=optGrid(fixList(t),t.fix,'fix',id,'fix');
      if(t.fix){
        h+='<div class="fu">';
        if(t.fix==='Other')h+=txt('fixOther',t,'Describe what you did',validText,'Add a few words describing what you did – “ok” or “done” isn’t enough');
        if(/^Replaced/.test(t.fix))h+='<div class="sq req">Part and qty</div><div class="row"><input type="text" data-in="part" data-id="'+id+'" placeholder="Part" value="'+esc(t.part)+'"><div class="qty"><button data-act="qty" data-id="'+id+'" data-v="-1">−</button><span id="qty'+id+'">'+t.qty+'</span><button data-act="qty" data-id="'+id+'" data-v="1">+</button></div></div>';
        h+='<div class="sq req">Verified</div>'+optGrid(fam(t).verify,t.verify,'verify',id,'verify')+'</div>';
      }
    }
    h+=photos(t);
  }else{
    h+='<div class="q">What is its current status?</div>'+optGrid(s.st,t.status,'status',id,null);
    if(t.status&&!GOOD[t.status]){
      h+='<div class="fu"><div class="sq req">Why</div>'+optGrid(REASONS,t.reason,'reason',id,'reason');
      if(t.reason==='Other')h+=txt('reasonOther',t,'Why is it not fully working?',validText,'Add a few words explaining why');
      h+='</div>';
    }
    if(FLAG[t.status])h+='<div class="badge">'+ic('flag',12)+'Office follow-up will be flagged</div>';
    if(photoMissing(t))h+='<div class="warn">A photo is required for “'+esc(t.status)+'”. <button class="link red" data-act="photo" data-id="'+id+'">'+ic('camera',17)+'Add photo</button></div>';
    else if(PHOTO_REQ[t.status])h+=photos(t);
  }
  h+='<div class="pv"><span class="lbl">This will read:</span><span id="pv'+id+'-'+i+'">'+pvHtml(SENT[i](t))+'</span></div>';
  h+=detailBox(t,i);
  h+='<div><button class="btn sm" id="cont'+id+'" data-act="cont" data-id="'+id+'" data-v="'+i+'"'+(canCont(t,i)?'':' disabled')+'>'+(i===0?'Confirm':'Continue')+'</button></div>';
  return h+'</div>';
}
function systemPicker(t,inSheet){
  var site=SYSTEMS.filter(function(s){return SITE.systems.indexOf(s.k)>=0;}),other=SYSTEMS.filter(function(s){return SITE.systems.indexOf(s.k)<0;});
  var g=t.guess?devByName(t.guess):null,gs=g?g.sys[0]:null;
  var mk=function(arr){return arr.map(function(s){return [s.k,s.n,s.k===gs&&!t.sys?' sug':''];});};
  var h='';
  if(gs&&!t.sys)h+='<div class="hintbox">Suggested from your description: <b>'+esc(sysName(gs))+'</b> (matched “'+esc(g.sn)+'”)</div>';
  h+='<div class="sq grp">At this site</div>'+grid(mk(site),t.sys,'pick_sys',t.id);
  h+='<div class="sq grp">Other systems</div>'+grid(mk(other),t.sys,'pick_sys',t.id);
  h+='<div class="sq grp">Service type</div>'+grid(SVC_LIST.map(function(s){return [s,s];}),t.svc,'pick_svc',t.id);
  return h;
}
function badgeRow(t){
  return '<div class="badges"><button class="bdg" data-act="info" data-id="'+t.id+'" id="bdg'+t.id+'">'+esc([sysName(t.sys),t.svc,t.issue].filter(Boolean).join(' · '))+' <span class="i">'+ic('info',15)+'</span></button><button class="link sm" data-act="chgsys" data-id="'+t.id+'">Wrong system? Change</button></div>';
}
function taskScreen(t,idx){
  var comp=taskComplete(t),s=svc(t),h='<div class="card'+(comp?' done':'')+'"><div class="ch"><div class="num">'+(comp?ic('check',16,3):idx+1)+'</div><div class="t">'+esc(t.title)+(t.added?'<span class="tag">Added by tech</span>':'')+'<small>Task '+(idx+1)+'</small></div><div class="prog">'+(t.sys?doneCount(t)+'/4':'')+'</div></div>';
  if(!t.sys){
    h+='<div class="step open"><div class="lbl">First · Which system?</div><div class="q">Which system is this task on?</div>'+systemPicker(t)+'</div>';
    if(t.added)h+='<div class="step"><button class="link red" data-act="deltask" data-id="'+t.id+'">Delete this task</button></div>';
    return h+'</div>';
  }
  h+='<div class="step">'+badgeRow(t)+'</div>';
  var LBL=['Checked','A) Found',s.fixLbl,'C) Status'];
  for(var i=0;i<4;i++){
    if(i===t.cur)h+=stepOpen(t,i);
    else if(stepDone(t,i))h+='<div class="step sum" data-act="edit" data-id="'+t.id+'" data-v="'+i+'"><span class="lbl">'+esc(LBL[i])+'</span><span class="v'+(i===2&&t.fixedAuto?' auto':'')+'"><span class="ok">'+ic('check',14,3)+'</span>'+esc(SENT[i](t))+'</span><span class="ed">Edit</span></div>';
    else h+='<div class="step lock">'+esc(LBL[i])+' · waiting</div>';
  }
  if(t.cur!==3&&photoMissing(t))h+='<div class="step"><div class="warn" style="margin:0">A photo is required for “'+esc(t.status)+'”. <button class="link red" data-act="photo" data-id="'+t.id+'">'+ic('camera',17)+'Add photo</button></div></div>';
  if(t.added)h+='<div class="step"><button class="link red" data-act="deltask" data-id="'+t.id+'">Delete this task</button></div>';
  return h+'</div>';
}
function moreScreen(){
  var na=S.tasks.filter(function(t){return !t.added;}).length;
  var h='<div class="sec"><h3>Assigned tasks done</h3><p>All '+na+' assigned tasks are filled in. Did you check anything else on this visit?</p>';
  h+=S.tasks.map(function(t,i){return '<div class="mini"><div class="num">'+(taskComplete(t)?ic('check',13,3):i+1)+'</div><span>'+esc((t.sys?sysName(t.sys)+' – ':'')+t.title)+(t.added?' <span class="tag">Added</span>':'')+'</span></div>';}).join('')+'</div>';
  if(S.adding){
    var bad=S.addText.trim()&&!validText(S.addText);
    h+='<div class="sec"><div class="lbl">Add task '+(S.tasks.length+1)+'</div><input type="text" id="addIn" data-in="addText" data-val="validText" data-msg="Add a few words describing what you checked" placeholder="What did you check?" value="'+esc(S.addText)+'"'+(bad?' class="bad"':'')+'><div class="err" id="e-addText">'+(bad?'Add a few words describing what you checked':'')+'</div><div class="row"><button class="btn ghost" data-act="addCancel">Cancel</button><button class="btn" id="addSave" data-act="addSave"'+(validText(S.addText)?'':' disabled')+'>Start task</button></div><p style="font-size:12px">Next you pick the system; then it gets the same Checked → Found → Fixed → Status screen.</p></div>';
  }else h+='<button class="addbtn" data-act="add">+ Add task</button>';
  return h;
}
function reviewScreen(){
  var h='<div class="sec" style="padding:10px 14px"><h3>Review &amp; complete</h3><p>Tap a task to edit it.</p></div>';
  h+=S.tasks.map(function(t,i){
    var c=taskComplete(t),u=linked(t);
    return '<div class="rv'+(c?'':' bad')+'" data-act="goto" data-v="'+i+'" id="rv'+t.id+'"><div class="h"><div class="num" style="background:'+(c?'var(--green)':'var(--red)')+';color:#fff">'+(c?ic('check',13,3):'!')+'</div><span class="t">'+(i+1)+') '+esc(t.title)+(t.added?' <span class="tag">Added</span>':'')+'<small>'+esc([sysName(t.sys),t.svc].filter(Boolean).join(' · '))+(u?' · '+esc(dev(t).sn+', '+unitWhere(u)):t.newUnit?' · new unit':'')+'</small></span><span class="ed">Edit</span></div>'+
      (c?'<ol><li><b>A)</b> '+esc(foundS(t))+'</li><li><b>B)</b> '+esc(fixedS(t))+'</li><li><b>C)</b> '+esc(statusS(t))+'</li></ol>':'<ol><li style="color:var(--red)">Needs: '+esc(needs(t).join(', '))+'</li></ol>')+
      (FLAG[t.status]&&c?'<div style="padding-left:32px"><span class="badge" style="margin-top:4px">'+ic('flag',12)+'Office follow-up</span></div>':'')+'</div>';
  }).join('');
  h+='<div class="sec"><h3>Tech notes (optional)</h3><textarea id="notes" data-in="notes" rows="3" placeholder="Anything else the office should know">'+esc(S.notes)+'</textarea></div>';
  h+='<div class="sec"><h3>Completion notes preview</h3><div style="font-size:12px;color:var(--grey)">Built automatically – every tech’s notes read the same way</div><div class="notes" id="preview"></div></div>';
  return h;
}
function flagLine(){var f=S.tasks.map(function(t,i){return FLAG[t.status]?'Task '+(i+1)+' ('+t.status+')':null;}).filter(Boolean);return f.length?'<div class="badge">'+ic('flag',12)+'Office follow-up flagged: '+esc(f.join(', '))+'</div>':'';}
function savedLines(){
  return S.tasks.map(function(t){var d=dev(t);if(!d)return '';var u=linked(t);
    if(u)return '<li><b>'+esc(d.sn)+' ('+esc(unitWhere(u))+')</b> – visit added; now '+(u.hist.length+1)+' visits on record</li>';
    return '<li><b>'+esc(d.sn)+' ('+esc(whereS(t))+')</b> – new unit record created; history starts with this visit</li>';}).join('');
}

/* ---------- sheets ---------- */
function sheetHtml(){
  var sh=S.sheet;if(!sh)return '';
  var t=sh.tid?T(sh.tid):null,h='<div class="shade" data-act="closesheet"></div><div class="sheet" id="sheet"><div class="grab"></div>';
  if(sh.kind==='info'){
    h+='<h3>Where the options come from</h3><p>The choices on this task come from the <b>'+esc(sysName(t.sys))+'</b> system on record for '+esc(SITE.name)+', the <b>'+esc(t.svc)+'</b> service type, and the issue'+(t.issue?' (<b>'+esc(t.issue)+'</b>)':'')+', which puts the most likely answers first.</p><p>Once you pick a device, the conditions, causes and fixes follow that device.</p><p>The office edits these lists in <b>Settings → Task options</b>.</p><button class="btn" style="width:100%" data-act="closesheet">Got it</button>';
  }else if(sh.kind==='system'){
    h+='<h3>Change system / service</h3><p>Changing the system clears this task’s Found and Fixed answers.</p>'+systemPicker(t,true)+'<button class="btn ghost" style="width:100%" data-act="closesheet">Cancel</button>';
  }else if(sh.kind==='hist'){
    var u=linked(t),r=repeatInfo(t),hs=u.hist.slice().sort(function(a,b){return a.date<b.date?1:-1;});
    h+='<h3>Past service · '+esc(dev(t).sn)+'</h3><p>'+esc(unitWhere(u))+' · installed '+u.inst+' · '+hs.length+' visits</p>'+(r?'<span class="rep">Repeat: '+esc(r.word)+' '+r.n+'× in 12 mo'+(r.incl?' (incl. today)':'')+'</span>':'');
    h+=hs.map(function(v){var dt=new Date(v.date+'T12:00:00');return '<div class="visit"><div class="vh">'+dt.toLocaleDateString('en-US',{month:'short',day:'numeric',year:'numeric'})+' · '+esc(v.tech)+' · Ticket '+esc(v.ticket)+'</div><div class="n2">A) Found: '+esc(v.f)+'</div><div class="n2">B) Fixed: '+esc(v.x)+'</div><div class="n2">C) Status: '+esc(v.s)+'</div></div>';}).join('');
    h+='<button class="btn" style="width:100%" data-act="closesheet">Close</button>';
  }else{
    var title={device:'All device types',cond:'All conditions',cause:'All causes',fix:'All fixes',verify:'All verifications',reason:'All reasons',loc:'All site locations',zone:'Zones on record'}[sh.field];
    h+='<h3>'+title+'</h3><input type="search" class="srch" id="sheetQ" data-in="sheetQ" placeholder="Search…" value="'+esc(sh.q||'')+'" autocomplete="off"><div id="sheetList">'+sheetList()+'</div><button class="btn ghost" style="width:100%" data-act="closesheet">Close</button>';
  }
  return h+'</div>';
}
function sheetGroups(t,f){
  var all=function(k){var a=[];Object.keys(FAM).forEach(function(n){FAM[n][k].forEach(function(x){if(a.indexOf(x)<0)a.push(x);});});return a;};
  var rest=function(a,b){return b.filter(function(x){return a.indexOf(x)<0;});};
  var dname=dev(t)?dev(t).sn:'';
  if(f==='cond'){var m=condRanked(t);return [['Most likely for '+dname,m],['Other conditions',rest(m,Object.keys(CP))],['',['Other']]];}
  if(f==='cause'){var c=fam(t).cause;return [['Common for '+dname,c],['Other causes',rest(c,all('cause'))],['',['Other']]];}
  if(f==='fix'){var x=fixList(t);var allf=all('fix');Object.keys(SVC).forEach(function(k){(SVC[k].fixes||[]).forEach(function(v){if(allf.indexOf(v)<0)allf.push(v);});});return [['Common for '+dname,x],['Other fixes',rest(x,allf)],['',['Other']]];}
  if(f==='verify'){var v=fam(t).verify;return [['For '+dname,v],['Other',rest(v,Object.keys(VFP))]];}
  if(f==='reason')return [['Reasons',REASONS],['',['Other']]];
  if(f==='loc'){var sl=[];SITE.units.forEach(function(u){if(u.sys===t.sys&&sl.indexOf(u.loc)<0)sl.push(u.loc);});return [[sysName(t.sys)+' equipment locations',sl],['Other site locations',rest(sl,siteLocs())],['',['Other']]];}
  if(f==='zone'){var z=zonesFor(t);return [['Zones',z]];}
  return [];
}
function sheetList(){
  var sh=S.sheet,t=T(sh.tid),q=(sh.q||'').toLowerCase().trim(),h='';
  if(sh.field==='device'){
    if(q)return devGroups(searchDevices(t,q),t,sh.q.trim(),'device');
    CATS.forEach(function(c){var ds=DEVICES.filter(function(d){return d.cat===c;});h+='<div class="sq grp">'+esc(c)+' ('+ds.length+')</div>'+grid(ds.map(function(d){return [d.n,d.n];}),t.device,'device',t.id);});
    return h;
  }
  var act={cond:'cond',cause:'cause',fix:'fix',verify:'verify',reason:'reason',loc:'nuloc',zone:'nuzone'}[sh.field];
  var cur={cond:t.cond,cause:t.cause,fix:t.fix,verify:t.verify,reason:t.reason,loc:t.newUnit&&t.newUnit.loc,zone:t.newUnit&&t.newUnit.zone}[sh.field];
  sheetGroups(t,sh.field).forEach(function(g){
    var items=g[1].filter(function(v){return !q||v.toLowerCase().indexOf(q)>=0||(v==='Other'&&'other'.indexOf(q)===0);});
    if(!items.length)return;
    if(g[0])h+='<div class="sq grp">'+esc(g[0])+'</div>';
    h+=grid(items.map(function(v){return [v,v==='Other'?'Other (describe)…':v];}),cur,act,t.id);
  });
  return h||'<div class="sq">Nothing matches “'+esc(sh.q)+'”. Pick Other to describe it.</div>'+grid([['Other','Other (describe)…']],null,act,t.id);
}

/* ---------- render ---------- */
function render(){
  var app=document.getElementById('app'),nav=document.getElementById('nav'),sw=document.getElementById('sheetWrap'),h='',n='';
  if(S.done){
    app.innerHTML='<div class="succ"><div class="big">'+ic('check',38,3)+'</div><h2>Job completed</h2><div class="toastWrap"><div class="toast" role="status">Saved to equipment history</div></div><p>Ticket #10482 · '+esc(SITE.name)+'</p>'+flagLine()+'<div class="saved"><b>Saved to equipment history</b><ul>'+savedLines()+'</ul></div><div class="notes" id="finalNotes">'+notesHtml()+'</div><button class="btn" data-act="reset">Reset demo</button></div>';
    nav.style.display='none';sw.innerHTML='';sw.className='';updateHeader();return;
  }
  nav.style.display='';
  if(S.screen==='task'){
    var t=S.tasks[S.idx],last=S.idx===S.tasks.length-1;
    h=taskScreen(t,S.idx);
    n='<div class="row"><button class="btn ghost" data-act="back"'+(S.idx===0&&!S.fromReview?' disabled':'')+'>Back</button><button class="btn" id="nextBtn" data-act="next">'+(S.fromReview?'Back to review':last?'Next: add or review':'Next task')+'</button></div><div class="hint" id="navHint"></div>';
  }else if(S.screen==='more'){
    h=moreScreen();
    n='<div class="row"><button class="btn ghost" data-act="back">Back</button><button class="btn" id="reviewBtn" data-act="review">Review &amp; complete</button></div>';
  }else{
    h=reviewScreen();
    n='<div id="needBox"></div><div class="row"><button class="btn ghost" data-act="back">Back</button><button class="complete" id="completeBtn" data-act="complete">Complete job</button></div>';
  }
  h+='<div class="foot"><button class="link" data-act="reset">Reset demo</button></div>';
  app.innerHTML=h;nav.innerHTML=n;
  sw.innerHTML=sheetHtml();sw.className=S.sheet?'open':'';
  if(S.screen==='more'&&S.adding){var a=document.getElementById('addIn');a.focus();a.setSelectionRange(a.value.length,a.value.length);}
  if(S.focus){var f=document.getElementById(S.focus);if(f){f.focus();f.setSelectionRange(f.value.length,f.value.length);}S.focus=null;}
  refresh();
}
function updateHeader(){
  var p=document.getElementById('hdrProg'),bar=document.getElementById('hdrBar'),hb=document.getElementById('hdrBack'),pc=document.getElementById('hdrCount');
  p.textContent=S.done?'Completed':S.screen==='task'?'Task '+(S.idx+1)+' of '+S.tasks.length:S.screen==='more'?'Add or review':'Review';
  var nd=S.tasks.filter(taskComplete).length;pc.textContent=S.done?'All done':nd+' of '+S.tasks.length+' tasks done';
  hb.disabled=S.done||(S.screen==='task'&&S.idx===0&&!S.fromReview);hb.style.visibility=S.done?'hidden':'visible';
  bar.innerHTML=S.tasks.map(function(t,i){return '<i class="'+(taskComplete(t)?'done ':'')+(S.screen==='task'&&i===S.idx&&!S.done?'cur':'')+'"></i>';}).join('');
}
function refresh(){
  updateHeader();if(S.done)return;
  if(S.screen==='task'){
    var t=S.tasks[S.idx];
    if(t.sys&&t.cur>=0){var pv=document.getElementById('pv'+t.id+'-'+t.cur);if(pv)pv.innerHTML=pvHtml(SENT[t.cur](t));var c=document.getElementById('cont'+t.id);if(c)c.disabled=!canCont(t,t.cur);}
    var nb=document.getElementById('nextBtn'),hint=document.getElementById('navHint'),ok=taskComplete(t);
    nb.disabled=!ok;hint.className='hint'+(ok?' okh':'');hint.textContent=ok?'Task '+(S.idx+1)+' complete':'Still needed: '+needs(t).join(', ');
  }else if(S.screen==='more'){var as=document.getElementById('addSave');if(as)as.disabled=!validText(S.addText);}
  else{
    document.getElementById('preview').innerHTML=notesHtml();
    document.getElementById('completeBtn').disabled=!allComplete();
    var bad=S.tasks.map(function(t,i){return taskComplete(t)?null:'Task '+(i+1);}).filter(Boolean);
    document.getElementById('needBox').innerHTML=bad.length?'<div class="need">Finish '+esc(bad.join(', '))+' before completing – tap it above.</div>':'';
  }
}

/* ---------- actions ---------- */
function T(id){id=+id;for(var i=0;i<S.tasks.length;i++)if(S.tasks[i].id===id)return S.tasks[i];}
function top(){var a=document.getElementById('app');if(a)a.scrollTop=0;}
function clearFound(t){t.cond='';t.condOther='';t.cause='';t.causeOther='';clearFix(t);}
function clearFix(t){t.fix='';t.fixOther='';t.part='';t.qty=1;t.verify='';t.fixedAuto=false;}
var A={
  cont:function(t,v){var i=+v;if(!canCont(t,i))return 'skip';if(i===0)t.confirmed=true;t.showD[i]=!!t.d[i];t.cur=firstOpen(t);},
  edit:function(t,v){t.cur=+v;},
  showd:function(t,v){t.showD[+v]=true;},
  info:function(t){S.sheet={kind:'info',tid:t.id};},
  chgsys:function(t){S.sheet={kind:'system',tid:t.id};},
  pick_sys:function(t,v){var was=t.sys;t.sys=v;S.sheet=null;
    if(!was){var g=t.guess?devByName(t.guess):null;t.cur=0;}
    else if(was!==v){t.device='';t.unitId=null;t.newUnit=null;t.prelinked=false;t.issue=t.issue;clearFound(t);if(t.cur>1||t.cur<0)t.cur=t.confirmed?1:0;}},
  pick_svc:function(t,v){if(t.svc===v){S.sheet=null;return;}t.svc=v;clearFix(t);t.status='';t.reason='';if(t.cond==='NONE')t.fixedAuto=true;S.sheet=null;if(t.cur>2||t.cur<0)t.cur=firstOpen(t);},
  more:function(t,v){S.sheet={kind:'opt',field:v,tid:t.id,q:''};S.focus='sheetQ';},
  closesheet:function(){S.sheet=null;},
  hist:function(t){S.sheet={kind:'hist',tid:t.id};},
  device:function(t,v){var ch=t.device!==v;t.device=v;t.newDevice='';t.pickDev=false;t.devQ='';S.sheet=null;if(ch){t.unitId=null;t.newUnit=null;t.prelinked=false;clearFound(t);}
    var us=unitsFor(t);if(ch&&!us.length)t.newUnit={loc:'',locOther:'',zone:''};},
  newdev:function(t){var q=(S.sheet&&S.sheet.q)||t.devQ;t.device='__new';t.newDevice=q.trim();t.pickDev=false;t.devQ='';t.unitId=null;t.prelinked=false;t.newUnit={loc:'',locOther:'',zone:''};clearFound(t);S.sheet=null;},
  chgdev:function(t){t.pickDev=true;t.devQ='';if(t.unitId||t.newUnit){/* go back to unit choice first if device kept */}S.focus='devq'+t.id;},
  cancelpick:function(t){t.pickDev=false;t.devQ='';},
  unit:function(t,v){t.unitId=v;t.newUnit=null;},
  newunit:function(t){t.unitId=null;t.newUnit={loc:'',locOther:'',zone:''};},
  nuloc:function(t,v){t.newUnit.loc=v;S.sheet=null;},
  nuzone:function(t,v){t.newUnit.zone=v;S.sheet=null;},
  cond:function(t,v){var wasNone=t.cond==='NONE';t.cond=v;S.sheet=null;
    if(v==='NONE'){t.cause='';if(!t.fix)t.fixedAuto=true;}else if(wasNone&&t.fixedAuto)t.fixedAuto=false;},
  cause:function(t,v){t.cause=v;S.sheet=null;},
  norepair:function(t){t.fixedAuto=!t.fixedAuto;if(t.fixedAuto){t.fix='';t.verify='';}},
  fix:function(t,v){t.fix=v;S.sheet=null;if(/^Replaced/.test(v))t.part=partDefault(v,t);},
  qty:function(t,v){t.qty=Math.max(1,t.qty+(+v));},
  verify:function(t,v){t.verify=v;S.sheet=null;},
  status:function(t,v){t.status=v;if(GOOD[v])t.reason='';},
  reason:function(t,v){t.reason=v;S.sheet=null;},
  photo:function(t){t.photos++;},
  delphoto:function(t){t.photos=Math.max(0,t.photos-1);},
  deltask:function(t){if(!confirm('Delete task “'+t.title+'”?'))return 'skip';var i=S.tasks.indexOf(t);S.tasks.splice(i,1);S.screen=S.fromReview?'review':'more';S.fromReview=false;S.idx=Math.max(0,i-1);top();},
  next:function(){var t=S.tasks[S.idx];if(!taskComplete(t))return 'skip';if(S.fromReview){S.screen='review';S.fromReview=false;}else if(S.idx<S.tasks.length-1)S.idx++;else{S.screen='more';S.adding=false;}top();},
  back:function(){if(S.screen==='task'){if(S.fromReview){S.screen='review';S.fromReview=false;}else if(S.idx>0)S.idx--;else return 'skip';}else if(S.screen==='more'){S.screen='task';S.idx=S.tasks.length-1;}else S.screen='more';top();},
  add:function(){S.adding=true;S.addText='';},
  addCancel:function(){S.adding=false;},
  addSave:function(){if(!validText(S.addText))return 'skip';var g=guessDevice(S.addText);S.tasks.push(newTask({title:S.addText.trim(),sys:'',svc:'Service',guess:g?g.n:null},true));S.adding=false;S.screen='task';S.idx=S.tasks.length-1;S.fromReview=false;top();},
  review:function(){S.screen='review';S.adding=false;top();},
  goto:function(t,v){S.idx=+v;S.screen='task';S.fromReview=true;var tk=S.tasks[S.idx];tk.cur=firstOpen(tk);top();},
  reset:function(){reset();return 'skip';},
  complete:function(){if(!allComplete())return 'skip';S.done=true;top();}
};
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-act]');if(!b||b.disabled)return;
  e.stopPropagation();
  var act=b.getAttribute('data-act'),id=b.getAttribute('data-id'),v=b.getAttribute('data-v');
  var sc=document.getElementById('app'),keepY=sc.scrollTop,r=A[act](id?T(id):null,v);
  if(r!=='skip'){render();if(['next','back','review','goto','addSave','deltask','complete','reset'].indexOf(act)<0)sc.scrollTop=keepY;}
});
var VAL={validText:validText,shortOk:shortOk};
document.addEventListener('input',function(e){
  var k=e.target.getAttribute('data-in');if(!k)return;
  var id=e.target.getAttribute('data-id'),val=e.target.value;
  if(k==='sheetQ'){S.sheet.q=val;document.getElementById('sheetList').innerHTML=sheetList();return;}
  if(id){var t=T(id);
    if(k==='devQ'){t.devQ=val;document.getElementById('devres'+id).innerHTML=devResults(t);return;}
    if(/^d\d$/.test(k)){t.d[+k[1]]=val;var okd=detailOk(val);e.target.classList.toggle('bad',!okd);document.getElementById('e-'+k+id).textContent=okd?'':'Add a few words, or leave it blank';}
    else if(k.indexOf('nu.')===0)t.newUnit[k.slice(3)]=val;
    else t[k]=val;}
  else S[k]=val;
  var vn=e.target.getAttribute('data-val');
  if(vn){var ok=!val.trim()||VAL[vn](val);e.target.classList.toggle('bad',!ok);var er=document.getElementById('e-'+k+(id||''));if(er)er.textContent=ok?'':e.target.getAttribute('data-msg');}
  refresh();
});
document.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target.id==='addIn'&&validText(S.addText)){A.addSave();render();}});
window.VT={state:function(){return S;},notes:notesText,devices:DEVICES,search:function(q,sys){return searchDevices({sys:sys||'fire'},q);}};
document.getElementById('hdrBack').innerHTML=ic('backarrow',18,2.4);
reset();
