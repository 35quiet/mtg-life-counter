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
    n=lambda f:(lambda a:(f(),g.wait_for_timeout(250),g.evaluate('__n')-a)[2])(g.evaluate('__n'))
    LOW=lambda:g.evaluate("[...document.querySelectorAll('.p')].map(p=>[...p.querySelectorAll('.low')].map(e=>(+getComputedStyle(e).opacity).toFixed(2)+(e.classList.contains('on')?'鼓動':'')).join(' ')).join(' | ')")
    cd=c.new_cdp_session(g);ev=lambda t,*p:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y} for x,y in p]})
    def drag(sel,dx,dy):
        r=g.locator(sel).bounding_box();x,y=r['x']+r['width']/2,r['y']+r['height']/2;ev('touchStart',(x,y))
        for k in range(1,9):ev('touchMove',(x+dx*k/8,y+dy*k/8));g.wait_for_timeout(35)
        ev('touchEnd');g.wait_for_timeout(700)
    menu('[data-life="20"]','[data-x=new]');g.wait_for_timeout(2700);S('1')
    print('音 +',n(lambda:g.tap('[data-p="0"] .sg.pl')),'−5',n(lambda:g.tap('[data-p="0"] .bar [data-d="-5"]')),'ダイヤル',n(lambda:drag('[data-r="0"]',-40,0)),'回転',n(lambda:g.tap('[data-ro="0"]')),'開始',n(lambda:g.tap('[data-a=finish]')),'制限時間',n(lambda:g.tap('[data-a=limit]')),T());S('2',300);print('そろえる',n(lambda:drag('[data-al]',0,60)),'メニュー',n(lambda:g.tap('[data-a=menu]')));g.wait_for_timeout(300);S('3',0);S('4',0);print('オフ後 書体',n(lambda:g.tap('[data-font=bold]')));g.tap('[data-font=std]');g.tap('#sheet [data-x=close]');g.wait_for_timeout(400);print('オフで+',n(lambda:g.tap('[data-p="0"] .sg.pl')))
    print('終了',n(lambda:g.tap('[data-a=finish]')),'リセット',n(lambda:g.tap('[data-a=finish]')));print('ダイス',n(lambda:g.tap('[data-p="0"] .di')));g.wait_for_timeout(1500);g.touchscreen.tap(12,300);g.wait_for_timeout(400)
    # 絵つきカウンター
    g.tap('[data-p="0"] .cb');g.tap('[data-p="0"] .mk');g.wait_for_timeout(450);g.fill('#oname','ドラゴン');g.tap('[data-ic=o_dragon-head]');S('5',300);g.tap('[data-x=oadd]');g.wait_for_timeout(500);g.tap('[data-p="0"] [data-add=dmg1]');g.tap('[data-p="0"] [data-ok]');g.wait_for_timeout(300)
    g.tap('[data-a=menu]');g.wait_for_timeout(400);g.tap('[data-x=own]');g.wait_for_timeout(300);g.fill('#oname','食物');g.tap('[data-x=oadd]');g.wait_for_timeout(200);g.tap('[data-oic=u2]');g.wait_for_timeout(150);g.tap('[data-ic=o_shiny-apple]');S('6',300);print('絵',st()['oic'],st()['own']);g.tap('#sheet [data-x=close]');g.wait_for_timeout(400);pick(1,'u2','poison','u1')
    for _ in range(18):g.tap('[data-p="0"] [data-s=dmg1] .pl')
    g.wait_for_timeout(1500);print('統率者18',LOW());
    for _ in range(9):g.tap('[data-p="1"] [data-s=poison] .pl')
    g.wait_for_timeout(1300)
    # 拍ごとの見え方
    for k,f in enumerate((0,.13,.35,.8)):
        g.evaluate("f=>document.getAnimations().filter(a=>a.animationName==='bt').forEach(a=>{a.pause();a.currentTime=1400*(3+f)+(+a.effect.getTiming().delay)})",f);S('b%d'%k,60)
    g.evaluate("document.getAnimations().filter(a=>a.animationName==='bt').forEach(a=>a.play())")
    for _ in range(3):g.tap('[data-p="0"] [data-s=dmg1] .pl')
    g.wait_for_timeout(1300);print('21',LOW())
    # 色
    menu('[data-x=new]');g.tap('[data-a=menu]');g.wait_for_timeout(400);g.tap('#sheet [data-bt="2"]');g.tap('#sheet [data-bs="2"]');S('7',300);print('速さ強さ',st()['bt'],st()['bs']);g.tap('[data-x=color]');g.wait_for_timeout(400);S('8',200);g.tap('[data-cw="0"]');g.tap('[data-pal="赤マナ"]');g.tap('[data-cw="1"]');g.tap('[data-pal="青黒"]');S('9',500);print(st()['pc'][:2]);g.tap('#sheet [data-x=close]');S('10',600);g.tap('[data-p="1"] .di');S('11',1800);g.touchscreen.tap(12,300);g.wait_for_timeout(400)
    g.tap('[data-a=menu]');g.wait_for_timeout(350);g.tap('[data-x=color]');g.wait_for_timeout(350);g.tap('[data-x=pc0]') if g.locator('[data-x=pc0]').count() else print('全員側');g.tap('[data-cw="-1"]');names=['白青','青黒','黒赤','赤緑','緑白','白黒','青赤','黒緑','赤白','緑青']
    for k,nm in enumerate(names):
        g.tap(f'[data-pal="{nm}"]');g.wait_for_timeout(450);g.evaluate("document.querySelector('#stage').classList.remove('open')");S('d%d'%k,500);g.evaluate("document.querySelector('#stage').classList.add('open')");g.wait_for_timeout(450)
    print('全員で個別は解除',st()['pc'],st()['col']['duo']);print('コントラスト',g.evaluate("""[...document.querySelectorAll('.p')].map(p=>getComputedStyle(p).getPropertyValue('--fg'))"""));g.tap('[data-pal="計器"]');g.tap('#sheet [data-x=close]');g.wait_for_timeout(400)
    menu('#sheet [data-n="4"]','[data-x=new]');g.tap('[data-a=menu]');g.wait_for_timeout(350);g.tap('[data-x=color]');g.wait_for_timeout(350)
    for i,nm in enumerate(('白マナ','青赤','緑マナ','黒マナ')):g.tap(f'[data-cw="{i}"]');g.tap(f'[data-pal="{nm}"]')
    g.tap('#sheet [data-x=close]');g.wait_for_timeout(400);pick(0,'u1','dmg1');pick(1,'u2','u1','poison','mon');S('12',500);print('重なり',over());g.reload();g.wait_for_timeout(400);print('記憶',[bool(q) for q in st()['pc']],st()['oic'],T())
    menu('[data-ori=land]');g.set_viewport_size({'width':844,'height':390});S('13');print(over());g.set_viewport_size({'width':320,'height':568});menu('[data-ori=port]');S('14');print('320幅',over(),g.evaluate("[...document.querySelectorAll('nav button')].map(e=>{const r=e.getBoundingClientRect();return Math.round(r.left)+'-'+Math.round(r.right)}).join()"))
    print('err',er,g.evaluate("localStorage.getItem('mtg-life-err')"));b.close()
def mk(l,w,h,c):
    o=Image.new('RGB',((w+8)*c,(h+8)*-(-len(l)//c)),'#777')
    for i,n in enumerate(l):o.paste(Image.open(f'u{n}.png').resize((w,h),1),(i%c*(w+8)+4,i//c*(h+8)+4))
    return o
mk(['1','2','3','4','5','6','7','8'],390,844,4).save('q1.png');mk(['b0','b1','b2','b3','9','10','11','12'],390,844,4).save('q2.png');mk(['d%d'%k for k in range(10)],312,675,5).save('q3.png');Image.open('u13.png').save('q4.png');Image.open('u14.png').save('q5.png')
