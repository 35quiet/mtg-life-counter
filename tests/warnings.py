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
    _tap=g.tap
    def tap(q,**k): # 折り畳まれた項目の中なら、先に開く
        if q.startswith('[data-') or q.startswith('#sheet'):
            h=g.evaluate("q=>{const e=document.querySelector(q),s=e&&e.closest('.sec');return s&&!s.classList.contains('on')&&!e.matches('.sh')?s.firstChild.dataset.sec:null}",q)
            if h:_tap(f'[data-sec={h}]');g.wait_for_timeout(750)
        _tap(q,**k)
    g.tap=tap
    g.goto('http://127.0.0.1:8129/');g.wait_for_timeout(500);g.tap('#sheet [data-x=close]');g.wait_for_timeout(400)
    LV=lambda:g.evaluate("[...document.querySelectorAll('.p')].map(p=>[...p.querySelectorAll('.low')].map(e=>e.className.replace('low','').trim()+':'+e.style.opacity+(e.dataset.h!=null?' h'+(+e.dataset.h).toFixed(2):'')).join(' ')).join(' | ')")
    AN=lambda i=0:g.evaluate("i=>document.querySelectorAll('.p')[i].querySelector('.low.g').getAnimations({subtree:true}).filter(a=>a.playState==='running').length",i)
    at=lambda f:g.evaluate("f=>document.getAnimations().filter(a=>['bt','rg'].includes(a.animationName)).forEach(a=>{a.pause();a.currentTime=1400*3+f*1400})",f)
    menu('[data-life="20"]','[data-x=new]');pick(1,'poison','mon');pick(0,'dmg1');print('初期',LV(),st()['ws'])
    P='[data-p="1"] [data-s=poison]'
    for k in range(4):g.tap(P+' .pl')
    print('毒が変わった直後の動き',AN(1));S('1',250);g.wait_for_timeout(3600);print('落ち着いた後',AN(1),LV());S('2',0)
    for k in range(4):g.tap(P+' .pl')
    g.wait_for_timeout(3500);S('3',0);g.tap(P+' .mi');print('減らす',AN(1),LV());g.wait_for_timeout(3500);[g.tap(P+' .pl') for _ in range(3)];g.wait_for_timeout(1500);S('4',0);print('毒10',LV())
    for _ in range(18):g.tap('[data-p="0"] [data-s=dmg1] .pl')
    g.wait_for_timeout(1000);at(.2);S('5',0);print('統率者18+ライフ2',LV());g.evaluate("document.getAnimations().forEach(a=>a.play())")
    menu('[data-x=new]');[g.tap('[data-p="0"] .bar [data-d="-5"]') for _ in range(3)];g.wait_for_timeout(1200);
    for k,f in((6,.1),(7,.5)):at(f);S(str(k),0)
    g.evaluate("document.getAnimations().forEach(a=>a.play())")
    g.tap('[data-a=menu]');g.wait_for_timeout(400);g.wait_for_timeout(200);S('8',300);g.tap('[data-ws=l4]');g.tap('[data-ws=p3]');g.tap('[data-ws=c2]');print('変更',st()['ws']);S('9',200);g.tap('#sheet [data-x=close]');g.wait_for_timeout(600);S('10',800);print(LV())
    [g.tap(P+' .pl') for _ in range(8)];[g.tap('[data-p="0"] [data-s=dmg1] .pl') for _ in range(3)];g.wait_for_timeout(900);at(.12);S('11',0);print('毒8を点',LV());g.evaluate("document.getAnimations().forEach(a=>a.play())");g.reload();g.wait_for_timeout(400);print('記憶',st()['ws'])
    menu('[data-ws=l3]','[data-ws=p4]','[data-ws=c5]','#sheet [data-n="4"]','[data-x=new]')
    for i,n in((0,3),(1,5),(2,8),(3,9)):
        pick(i,'poison');[g.tap(f'[data-p="{i}"] [data-s=poison] .pl') for _ in range(n)]
    g.wait_for_timeout(3000);S('12',0);print('4人',LV());g.tap('[data-ro="1"]');g.wait_for_timeout(1000);S('13',0);print('重なり',over())
    menu('#sheet [data-n="1"]','[data-x=new]');pick(0,'poison') if g.locator('[data-s=poison]').count()==0 else 0;[g.tap('[data-s=poison] .pl') for _ in range(6)];g.wait_for_timeout(3000);S('14',0);g.tap('[data-ro="0"]');g.wait_for_timeout(1000);S('15',0)
    print('err',er,g.evaluate("localStorage.getItem('mtg-life-err')"));b.close()
def mk(l,w,h,c):
    o=Image.new('RGB',((w+8)*c,(h+8)*-(-len(l)//c)),'#777')
    for i,n in enumerate(l):o.paste(Image.open(f'u{n}.png').resize((w,h),1),(i%c*(w+8)+4,i//c*(h+8)+4))
    return o
mk([str(k) for k in range(1,16)]+['15'],300,649,8).save('q1.png');mk(['8','9'],390,844,2).save('q2.png')
