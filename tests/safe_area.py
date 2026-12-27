import http.server,threading,json
from playwright.sync_api import sync_playwright
from PIL import Image
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=str(__import__('pathlib').Path(__file__).parents[1]),**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8129),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=2)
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
    cd=c.new_cdp_session(g);TOP=lambda q=g:q.evaluate("[...document.querySelectorAll('.tb,.tm,.bar button,nav button')].map(e=>e.getBoundingClientRect()).reduce((a,r)=>[Math.min(a[0],r.top),Math.max(a[1],r.right),Math.max(a[2],r.bottom),Math.min(a[3],r.left)],[9e9,0,0,9e9]).map(Math.round)")
    ins=lambda t,r,b,l:cd.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':t,'right':r,'bottom':b,'left':l}})
    g.wait_for_timeout(2600);print('よける幅0',TOP());ins(59,0,34,0);g.wait_for_timeout(300);print('遅れて届いた(大きさの変化なし)',TOP());S('1',0);n=g.evaluate("(()=>{window.__b=document.querySelector('.p');return 1})()")
    ins(59,0,34,0);g.wait_for_timeout(300);print('同じ値なら作り直さない',g.evaluate("window.__b===document.querySelector('.p')"))
    menu('#sheet [data-n="4"]','[data-x=new]');print('4人',TOP(),over());g.tap('[data-a=menu]');g.wait_for_timeout(500);S('2',0);g.tap('#sheet [data-x=close]');g.wait_for_timeout(400)
    g.set_viewport_size({'width':844,'height':390});ins(0,59,21,59);g.wait_for_timeout(500);print('端末を横',TOP());S('3',0);g.set_viewport_size({'width':390,'height':844});ins(59,0,34,0);g.wait_for_timeout(500);print('縦に戻す',TOP())
    # 2回押し
    DR=lambda:g.evaluate("[...document.querySelectorAll('.in')].map(e=>((parseFloat(e.style.getPropertyValue('--r'))%360)+360)%360).join()")
    ev=lambda t,*p:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y} for x,y in p]})
    def flick(dx,dy):
        r=g.locator('[data-al]').bounding_box();x,y=r['x']+26,r['y']+26;ev('touchStart',(x,y));[ev('touchMove',(x+dx*k/4,y+dy*k/4)) for k in range(1,5)];ev('touchEnd');g.wait_for_timeout(900)
    for nn in(1,2,3,4):
        menu(f'#sheet [data-n="{nn}"]','[data-x=new]');d0=DR();flick(0,60);g.tap('[data-ro="0"]');g.wait_for_timeout(700);d1=DR()
        g.tap('[data-al]');g.wait_for_timeout(700);d2=DR();m=g.inner_text('#toast');g.tap('[data-al]');g.wait_for_timeout(80);g.tap('[data-al]');g.wait_for_timeout(1000);print(nn,'最初',d0,'変更',d1,'1回押し',d2==d1,'2回押し',DR(),DR()==d0,st()['dir'],g.inner_text('#toast'),over())
    print(m);g.reload();g.wait_for_timeout(500);print('開き直し',DR());print('err',er)
    # iPhone をホーム画面から開き、値が0のまま届いた場合
    for L,W in((852,393),(844,390),(874,402),(667,375)):
        k=b.new_context(viewport={'width':W,'height':L},screen={'width':W,'height':L},has_touch=True,is_mobile=True,user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X)');k.add_init_script("Object.defineProperty(navigator,'standalone',{value:true})");q=k.new_page();q.goto('http://127.0.0.1:8129/');q.wait_for_timeout(500);print('起動直後',L,TOP(q))
        if L==852:
            z=k.new_cdp_session(q);z.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':59,'right':0,'bottom':34,'left':0}});q.wait_for_timeout(300);print('正しい値が届いた後',TOP(q))
        k.close()
    b.close()
def mk(l,w,h,c):
    o=Image.new('RGB',((w+8)*c,(h+8)*-(-len(l)//c)),'#777')
    for i,n in enumerate(l):o.paste(Image.open(f'u{n}.png').resize((w,h),1),(i%c*(w+8)+4,i//c*(h+8)+4))
    return o
mk(['1','2'],390,844,2).save('q1.png');Image.open('u3.png').save('q2.png')
