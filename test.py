from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
server=ThreadingHTTPServer(('127.0.0.1',0),SimpleHTTPRequestHandler)
Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 t=b.new_page(viewport={'width':960,'height':720})
 t.on('pageerror',lambda e:print(e))
 t.goto(f'http://127.0.0.1:{server.server_port}/index.html')

 t.click('nav button')
 t.click('nav button')
 assert t.evaluate("""()=>{
 mute=true
 const click=s=>{let a=[...ui.querySelectorAll('button')].find(x=>x.textContent.includes(s)&&!x.disabled);if(!a)throw Error(s+ui.innerText);a.click()}
 for(let z=0;z<=4;z++){
 for(let i of [...locals(z),...(z<4?[20+z]:[])]){
 if(S.people[i])continue
 click(i>=20?'ボス戦':N(i))
 for(let n=0;n<100&&ui.innerText.includes('次の敵');n++){
 if(!B.boss&&B.h<=B.max/2)click('名刺を')
 else if(heavy())click('防御')
 else if(B.q==3&&B.boss)click('★3')
 else click('攻撃')
 }
 if(ui.innerText.includes('電池'))return [i,'lost',S]
 while(ui.innerText.includes('次へ'))click('次へ')
 if(count()==20)break
 click('育成')
 click(N(0))
 while(S.cash>=100&&L(0)<20)click('研修')
 while(L(0)-1>S.people[0].power+S.people[0].life)click(S.people[0].power>S.people[0].life?'HP＋':'攻撃＋')
 click('戻る');click('街へ')
 }
 }
 return [S.stage,count()]
 }""")==[4,20]
 t.reload()
 assert t.evaluate('[S.stage,count()]')==[4,20]
