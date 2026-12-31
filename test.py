import os,shutil,sys
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__));os.makedirs(HERE+'/shots',exist_ok=True)
with sync_playwright() as p:
  b=p.chromium.launch(executable_path=shutil.which('google-chrome'),args=['--no-sandbox'])
  pg=b.new_page(viewport={'width':411,'height':890});errs=[]
  pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text));pg.on('requestfailed',lambda r:errs.append(r.url))
  pg.goto('file://'+HERE+'/web/index.html');pg.wait_for_timeout(900)
  R=pg.evaluate('''()=>{const S=salon,out={games:0,fail:[],rules:{},len:{}};
  for(let l=1;l<=4;l++)for(let k=0;k<1500;k++){const c=S.mkCode(l);const g=S.build(c),g2=S.build(c);if(JSON.stringify([g.man.keys,g.man.tel,g.env,g.mods])!==JSON.stringify([g2.man.keys,g2.man.tel,g2.env,g2.mods]))out.fail.push('nondet');
   out.games++;for(const x of g.mods){const m=S.BY[x.id];if(m.page(g.man[x.id]).match(/undefined|NaN/)||m.art(x.s).match(/undefined|NaN/))out.fail.push('txt '+x.id);const sol=m.sol(x.s);let r;(out.len[x.id]??=[99,0]);out.len[x.id]=[Math.min(out.len[x.id][0],sol.length),Math.max(out.len[x.id][1],sol.length)];
    if(x.id==='wires')out.rules[x.s.rule]=(out.rules[x.s.rule]||0)+1;
    sol.forEach((a,i)=>{r=m.act(x.s,a);if(r==='bad'||(x.id!=='btn'&&(r==='ok')!==(i===sol.length-1)))out.fail.push(x.id+c+a+r)});
    if(x.id==='btn'){if(m.down(x.s)==='bad')out.fail.push('btn');x.s.h-=1200*(x.s.n-1)+500;if(m.up(x.s)!=='ok')out.fail.push('btnup')}
    if(x.id==='gauge'&&(x.s.w<5||x.s.w>95||x.s.w%5))out.fail.push('gauge '+x.s.w)}}
  out.fail=out.fail.slice(0,5);return out}''');print(R)
  if R['fail']:sys.exit(1)
  sh=lambda n:pg.screenshot(path=f'{HERE}/shots/{n}.png')
  sh('home');pg.click('[data-go=levels]');sh('levels');pg.click('[data-lv="4"]');sh('ready')
  code=pg.evaluate('salon.G.code');pg.click('[data-go=start]');pg.wait_for_timeout(400);sh('bomb')
  def solve(i):
    id=pg.evaluate(f'salon.G.mods[{i}].id')
    for a in pg.evaluate(f'salon.BY[salon.G.mods[{i}].id].sol(salon.G.mods[{i}].s)'):pg.click(f'.modw [data-a="{a}"]')
    if id=='btn':
      n=pg.evaluate(f'salon.G.mods[{i}].s.n');pg.hover('[data-h]');pg.mouse.down();pg.wait_for_timeout(300);sh('hold');pg.wait_for_timeout(1200*(n-1)+100);pg.mouse.up()
    return id
  for i in range(8):
    pg.click(f'[data-t="{i}"]');pg.wait_for_timeout(200);id=pg.evaluate(f'salon.G.mods[{i}].id');sh('m_'+id)
    solve(i);pg.wait_for_timeout(60);sh('n_'+id);ok=pg.evaluate(f'salon.G.mods[{i}]?.ok');print(id,ok,pg.evaluate('salon.G.bad'),end='; ');
    if i<7:pg.wait_for_timeout(900)
    if i==4:
      sh('half');pg.evaluate('salon.set(g=>{g.calls[0].at=9999})');pg.wait_for_timeout(500);sh('call')
      a=pg.evaluate('(()=>{const G=salon.G;return G.man.tel[G.call.c][G.call.q]})()');pg.click(f'[data-an="{a}"]')
  pg.wait_for_timeout(300);sh('win');won=pg.evaluate('salon.G.res');print(won)
  pg.click('[data-go=enter]')
  for d in code:pg.click(f'[data-n="{d}"]')
  pg.wait_for_timeout(200);sh('toc')
  for m in 'wires keys sw gauge scope btn pcb sel tel'.split():
    pg.click(f'[data-pg={m}]');pg.wait_for_timeout(120);sh('p_'+m)
    print(m,pg.evaluate("(()=>{const e=document.querySelector('main');return [e.scrollHeight,e.scrollWidth-e.clientWidth,e.scrollTop]})()"),end=' ');pg.click('header button')
  pg.click('header button');pg.click('[data-go=leave]');pg.click('[data-go=levels]');pg.click('[data-lv="1"]');pg.click('[data-go=start]')
  pg.wait_for_timeout(200);sh('easy');pg.evaluate('salon.set(g=>{g.end=Date.now()+900})');pg.wait_for_timeout(1450);sh('boom1');pg.wait_for_timeout(5000);sh('boom2')
  pg.set_viewport_size({'width':360,'height':640});pg.click('[data-go=levels]');pg.click('[data-lv="4"]');pg.click('[data-go=start]');pg.wait_for_timeout(200);sh('x_bomb');pg.click('[data-t="0"]');pg.wait_for_timeout(200);sh('x_mod')
  # self update card
  q=b.new_page(viewport={'width':411,'height':890});q.on('pageerror',lambda e:errs.append(str(e)))
  q.add_init_script("window.Droid={code:()=>4,update:u=>{window.asked=u}}")
  J=lambda r,s:r.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*'},body=s)
  q.route('**/hub/feed.json*',lambda r:J(r,'{"versionCode":5,"versionName":"0.5.0","apk":"https://x/y.apk"}'));q.route('**/changelog.json*',lambda r:J(r,'[{"changes_el":["Πρώτη αλλαγή","<b>δεύτερη</b>"]}]'))
  q.goto('file://'+HERE+'/web/index.html');q.wait_for_selector('#upd');q.screenshot(path=HERE+'/shots/update1.png')
  assert q.locator('#upd b').count()==0
  q.click('[data-go=upd]');assert q.evaluate('window.asked')=='https://x/y.apk'
  q.evaluate("salon.updated('get',42)");q.screenshot(path=HERE+'/shots/update2.png');q.evaluate("salon.updated('allow',0)");q.screenshot(path=HERE+'/shots/update3.png')
  q.click('[data-go=later]');assert q.locator('#upd').count()==0
  z=b.new_page();z.add_init_script("window.Droid={code:()=>5,update:u=>0}");z.route('**/hub/feed.json*',lambda r:J(r,'{"versionCode":5,"versionName":"0.5.0","apk":"x"}'));z.goto('file://'+HERE+'/web/index.html');z.wait_for_timeout(500);assert z.locator('#upd').count()==0
  print('update card ok')
  print(errs)
  sys.exit(0 if won=='win' and not errs else 1)