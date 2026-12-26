import http.server,threading,json
from playwright.sync_api import sync_playwright
from PIL import Image
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=str(__import__('pathlib').Path(__file__).parents[1]),**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8129),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=1.5)
    c.add_init_script("if(!localStorage.getItem('mtg-life'))localStorage.setItem('mtg-life',JSON.stringify({v:3,n:2,start:20,el:754000,run:Date.now(),tf:true,first:1,seen:'2.4',ps:[{life:14,dmg:[0,0,0,0],c:{poison:3},f:{mon:true},a:['poison','mon']},{life:20,dmg:[0,0,0,0],c:{},f:{bls:true},a:[]}],hist:[],col:{}}))")
    c.add_init_script('window.__n=0;const O=AudioContext.prototype.createOscillator;AudioContext.prototype.createOscillator=function(){window.__n++;return O.call(this)}');g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' else 0)
    def S(n,w=600):g.wait_for_timeout(w);g.screenshot(path=f'u{n}.png')
    V=lambda:g.evaluate("[...document.querySelectorAll('.num b span:first-child')].map(x=>x.textContent).join()")
    T=lambda:g.evaluate("[...document.querySelectorAll('.tm')].map(x=>x.innerText.replace(/\\n/g,'')).join()")
    def st():g.wait_for_timeout(300);return json.loads(g.evaluate("localStorage.getItem('mtg-life')"))
    def dbl(i,gap=90):
        r=g.locator(f'[data-z="{i}"]').bounding_box();x,y=r['x']+r['width']/2,r['y']+r['height']/2;g.touchscreen.tap(x,y);g.wait_for_timeout(gap);g.touchscreen.tap(x,y);g.wait_for_timeout(500);return V()
    def shut():
        if g.evaluate("document.querySelector('#stage').classList.contains('open')"):g.tap('#sheet [data-x=close]');g.wait_for_timeout(450)
    def menu(*sel):
        g.tap('[data-a=menu]');g.wait_for_timeout(450)
        for s in sel:g.tap(s)
        g.wait_for_timeout(500);shut()
    def pick(i,*ks):
        g.tap(f'[data-p="{i}"] .cb')
        for k in ks:g.tap(f'[data-p="{i}"] [data-add={k}]')
        g.tap(f'[data-p="{i}"] [data-ok]');g.wait_for_timeout(400)
    def over(): # ボタン・時間・表示どうしの重なり
        return g.evaluate("""[...document.querySelectorAll('.p')].map(p=>{const R=e=>{const q=document.createRange();q.selectNodeContents(e);if(e.matches('.sg'))return e.firstChild.getBoundingClientRect();if(e.matches('.num span')){const r=q.getBoundingClientRect(),od=(D=>D)(getComputedStyle(p.querySelector('.in')).getPropertyValue('--r')),v=parseFloat(od)%180===0,k=.14,w=v?0:r.width*k,h=v?r.height*k:0;return new DOMRect(r.x+w,r.y+h,r.width-2*w,r.height-2*h)}return e.matches('.tb,.tm')?e.getBoundingClientRect():q.getBoundingClientRect()},n=['.ro','.co','.di','.cb','.tm','.note','.num b span','.nr em','.sg.pl','.sg.mi','.delta'].map(s=>[s,p.querySelector(s)]).filter(x=>x[1]&&x[1].textContent+x[1].children.length!=='0'&&getComputedStyle(x[1]).display!=='none'&&getComputedStyle(x[1]).opacity!=='0').map(x=>[x[0],R(x[1])]);const o=[];n.forEach(([a,x],i)=>n.slice(i+1).forEach(([b,y])=>{const w=Math.min(x.right,y.right)-Math.max(x.left,y.left),h=Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top);if(w>2&&h>2)o.push(a+'×'+b+' '+w.toFixed()+'x'+h.toFixed())}));return o.join(' / ')}).filter(Boolean)""")
    g.goto('http://127.0.0.1:8129/');g.wait_for_timeout(500);S('0',300);g.tap('#sheet [data-x=close]');g.wait_for_timeout(400)
    H=lambda:g.evaluate("document.querySelector('#sheet').scrollHeight")
    vis=lambda i:g.evaluate("i=>{const p=document.querySelector(`[data-sec=${i}]`).getBoundingClientRect();return [Math.round(p.top),Math.round(p.bottom)]}",i)
    g.tap('[data-a=menu]');S('1',900);print('閉じた高さ',H());L=['0','1']
    for i in('time','warn','cnt','dice','font','disp'):
        g.tap(f'[data-sec={i}]');S(i,900);L.append(i);print(i,H(),vis(i),g.evaluate("document.querySelectorAll('.sec.on').length"),'はみ出し',g.evaluate("[...document.querySelectorAll('#sheet *')].filter(e=>e.offsetParent&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline'&&!e.matches('.scr')).map(e=>e.className||e.tagName).join()"))
    print('覚える',st()['sec']);g.tap('[data-opt=vib]') if g.evaluate("!document.querySelector('[data-opt=vib]').disabled") else 0;g.tap('#sheet [data-x=close]');g.wait_for_timeout(400);g.reload();g.wait_for_timeout(400);g.tap('[data-a=menu]');g.wait_for_timeout(500);print('開き直しても',g.evaluate("document.querySelector('.sec.on button')?.dataset.sec"))
    g.tap('[data-sec=time]');g.wait_for_timeout(700);g.tap('[data-down="1"]');g.tap('[data-min="40"]');g.wait_for_timeout(200);print('要約',g.inner_text('[data-sec=time]').replace('\n',' '),T());g.tap('[data-sec=time]');g.wait_for_timeout(500);print('畳む',g.evaluate("document.querySelectorAll('.sec.on').length"),st()['sec'])
    g.tap('[data-x=color]');S('c0',900);L.append('c0');print('色',H())
    for i in('adj','more','part','move'):g.tap(f'[data-sec={i}]');S('c'+i,900);L.append('c'+i)
    g.tap('[data-sec=part]');g.wait_for_timeout(700);g.tap('[data-part=acc]');S('csw',500);L.append('csw');g.tap('[data-sw="#4FC3F7"]');print(st()['col']['acc']);g.tap('[data-sec=part]');g.wait_for_timeout(500);print('見本の帯',g.locator('.sws').count())
    g.tap('[data-x=menu]');g.wait_for_timeout(300);g.tap('[data-x=news]');S('n',900);L.append('n');g.tap('[data-sec=old]');S('n2',900);L.append('n2')
    g.tap('#sheet [data-x=close]');g.wait_for_timeout(400);menu('[data-ori=land]') if 0 else 0;g.set_viewport_size({'width':320,'height':568});g.tap('[data-a=menu]');g.wait_for_timeout(400);g.tap('[data-sec=warn]');S('320',900)
    print('err',er,g.evaluate("localStorage.getItem('mtg-life-err')"));b.close()
def mk(l,w,h,c):
    o=Image.new('RGB',((w+8)*c,(h+8)*-(-len(l)//c)),'#777')
    for i,n in enumerate(l):o.paste(Image.open(f'u{n}.png').resize((w,h),1),(i%c*(w+8)+4,i//c*(h+8)+4))
    return o
mk(L[:8],390,844,4).save('q1.png');mk(L[8:],390,844,4).save('q2.png');Image.open('u320.png').save('q3.png')
