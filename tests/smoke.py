import http.server,threading,json
from playwright.sync_api import sync_playwright
from PIL import Image
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=str(__import__('pathlib').Path(__file__).parents[1]),**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8129),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=1.5)
    c.add_init_script("if(!localStorage.getItem('mtg-life'))localStorage.setItem('mtg-life',JSON.stringify({v:3,n:2,start:20,el:754000,run:Date.now(),tf:true,first:1,seen:'2.4',ps:[{life:14,dmg:[0,0,0,0],c:{poison:3},f:{mon:true},a:['poison','mon']},{life:20,dmg:[0,0,0,0],c:{},f:{bls:true},a:[]}],hist:[],col:{}}))")
    c.add_init_script("window.__n=0;const O=AudioContext.prototype.createOscillator;AudioContext.prototype.createOscillator=function(){window.__n++;return O.call(this)}")
    g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' else 0)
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
        return g.evaluate("""[...document.querySelectorAll('.p')].map(p=>{const R=e=>{const q=document.createRange();q.selectNodeContents(e);if(e.matches('.sg'))return e.firstChild.getBoundingClientRect();if(e.matches('.num span')){const r=q.getBoundingClientRect(),od=(D=>D)(getComputedStyle(p.querySelector('.in')).getPropertyValue('--r')),v=parseFloat(od)%180===0,k=.14,w=v?0:r.width*k,h=v?r.height*k:0;return new DOMRect(r.x+w,r.y+h,r.width-2*w,r.height-2*h)}return e.matches('.tb,.tm')?e.getBoundingClientRect():q.getBoundingClientRect()},n=['.ro','.di','.cb','.tm','.note','.num b span','.nr em','.sg.pl','.sg.mi','.delta'].map(s=>[s,p.querySelector(s)]).filter(x=>x[1]&&x[1].textContent+x[1].children.length!=='0'&&getComputedStyle(x[1]).display!=='none'&&getComputedStyle(x[1]).opacity!=='0').map(x=>[x[0],R(x[1])]);const o=[];n.forEach(([a,x],i)=>n.slice(i+1).forEach(([b,y])=>{const w=Math.min(x.right,y.right)-Math.max(x.left,y.left),h=Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top);if(w>2&&h>2)o.push(a+'×'+b+' '+w.toFixed()+'x'+h.toFixed())}));return o.join(' / ')}).filter(Boolean)""")
    g.goto('http://127.0.0.1:8129/');g.wait_for_timeout(500);g.tap('#sheet [data-x=close]');g.wait_for_timeout(400)
    LOW=lambda:g.evaluate("[...document.querySelectorAll('.p')].map(p=>[...p.querySelectorAll('.low')].map(e=>(+getComputedStyle(e).opacity).toFixed(2)+(e.classList.contains('on')?'鼓動':'')).join(' ')).join(' | ')")
    print('引き継ぎ',V(),T(),LOW())
    menu('[data-life="20"]','[data-x=new]');g.tap('[data-p="1"] .cb');g.tap('[data-p="1"] .mk');g.wait_for_timeout(450);S('1');g.fill('#oname','<b>クリーチャー数');g.tap('[data-x=oadd]');S('2',700);print('作成',st()['own']);g.tap('[data-p="1"] [data-add=poison]');g.tap('[data-p="1"] [data-ok]');g.wait_for_timeout(300)
    for _ in range(3):g.tap('[data-p="1"] [data-s=u1] .pl')
    for _ in range(8):g.tap('[data-p="1"] [data-s=poison] .pl')
    for _ in range(3):g.tap('[data-p="0"] .bar [data-d="-5"]')
    g.wait_for_timeout(1700);print('毒8・ライフ5',LOW(),st()['ps'][1]['c']['u1'])
    fr=g.evaluate("""()=>new Promise(r=>{const e=document.querySelector('[data-p="1"] .low.g i'),o=[];const t0=performance.now();(function f(){o.push(+getComputedStyle(e).opacity);performance.now()-t0<1400?requestAnimationFrame(f):r([Math.min(...o).toFixed(2),Math.max(...o).toFixed(2),o.length])})()})""");print('鼓動の幅',fr);S('3',0);S('4',300)
    for _ in range(2):g.tap('[data-p="1"] [data-s=poison] .pl')
    g.tap('[data-p="0"] .bar [data-d="-5"]');g.wait_for_timeout(1700);print('敗北',LOW())
    g.tap('[data-a=menu]');g.wait_for_timeout(400);g.fill('#lwv','12');g.press('#lwv','Enter');g.wait_for_timeout(200);g.locator('#lwv').scroll_into_view_if_needed();S('5',300);g.tap('[data-x=own]');g.wait_for_timeout(300)
    for t in('クリーチャー数','トークン','墓地','呪文','土地','ドロー','七個目'):g.fill('#oname',t);g.tap('[data-x=oadd]');g.wait_for_timeout(120);print(t,'→',g.inner_text('#toast'))
    g.fill('[data-own=u2]','食物');g.press('[data-own=u2]','Enter');g.tap('[data-odel=u5]');S('6',400);print(st()['own']);g.tap('#sheet [data-x=close]');g.wait_for_timeout(400)
    g.tap('[data-p="0"] .bar [data-d="5"]');g.tap('[data-p="0"] .bar [data-d="5"]');g.wait_for_timeout(1600);print('しきい値12でライフ10',LOW());g.tap('[data-p="0"] .bar [data-d="5"]');g.wait_for_timeout(1600);print('15',LOW());g.reload();g.wait_for_timeout(500);print('開き直し',st()['own'],st()['low'],st()['ps'][1]['c'].get('u1'))
    # 色
    N=[]
    g.tap('[data-a=menu]');g.wait_for_timeout(400);g.tap('[data-x=color]');g.wait_for_timeout(400);S('7',300)
    face=lambda:g.evaluate("getComputedStyle(document.querySelector('.p')).getPropertyValue('--face')")
    for k,nm in enumerate(('白マナ','青マナ','黒マナ','赤マナ','緑マナ','無色','多色')):
        g.tap(f'[data-pal="{nm}"]');g.wait_for_timeout(500);g.tap('#sheet [data-x=close]');S('c%d'%k,600);g.tap('[data-a=menu]');g.wait_for_timeout(350);g.tap('[data-x=color]');g.wait_for_timeout(350)
    g.tap('[data-pal="青マナ"]');g.wait_for_timeout(200);a=face();r=g.locator('[data-adj=l]').bounding_box();cd=c.new_cdp_session(g);ev=lambda t,*p:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y} for x,y in p]})
    def sl(sel,f):
        r=g.locator(sel).bounding_box();x,y=r['x']+r['width']/2,r['y']+r['height']/2;ev('touchStart',(x,y));[ev('touchMove',(x+(f-.5)*r['width']*k/6,y)) for k in range(1,7)];ev('touchEnd');g.wait_for_timeout(300)
    sl('[data-adj=l]',.75);b1=face();v=st()['adj'];S('8',300);sl('[data-adj=s]',.1);b2=face();print('明度・彩度',a,b1,v,b2,st()['adj']);S('9',300);g.fill('#pname','自分色');g.tap('[data-x=psave]');g.wait_for_timeout(300);print('保存',st()['adj'],st()['pals'].get('自分色',{}).get('p0'));sl('[data-adj=l]',.95);S('10',300);g.tap('[data-x=adj0]');g.wait_for_timeout(200);print('戻す',face(),st()['adj']);g.tap('[data-pal="計器"]');g.tap('#sheet [data-x=close]');g.wait_for_timeout(400)
    # 音
    g.tap('[data-a=menu]');g.wait_for_timeout(400);g.tap('[data-down="1"]');g.wait_for_timeout(200);g.tap('[data-x=chime]');g.wait_for_timeout(1600);print('試し',g.evaluate('__n'));g.locator('[data-x=chime]').scroll_into_view_if_needed();S('11',300);g.fill('#tmv','1');g.press('#tmv','Enter');g.tap('#sheet [data-x=close]');g.wait_for_timeout(400)
    g.tap('[data-p="0"] .cb');
    S('12',400);g.tap('[data-p="0"] .no');menu('#sheet [data-n="4"]','[data-x=new]')
    pick(0,'u1','u2','dmg1','dmg2');pick(1,'u1','poison');S('13',500);print('重なり',over());g.tap('[data-p="2"] .cb');S('14',400);print('選ぶ画面',g.evaluate("(()=>{const e=document.querySelector('[data-p=\"2\"] .pg');return e.scrollHeight+'/'+e.clientHeight})()"));g.tap('[data-p="2"] .no')
    print('err',er,g.evaluate("localStorage.getItem('mtg-life-err')"));b.close()
def mk(l,w,h,c):
    o=Image.new('RGB',((w+8)*c,(h+8)*-(-len(l)//c)),'#777')
    for i,n in enumerate(l):o.paste(Image.open(f'u{n}.png').resize((w,h),1),(i%c*(w+8)+4,i//c*(h+8)+4))
    return o
mk(['1','2','3','4','5','6','7','8'],390,844,4).save('q1.png');mk(['c0','c1','c2','c3','c4','c5','c6','9'],390,844,4).save('q2.png');mk(['10','11','12','13','14'],390,844,5).save('q3.png')
