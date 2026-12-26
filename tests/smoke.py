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
    cd=c.new_cdp_session(g);ev=lambda t,*p:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y} for x,y in p]})
    def flick(dx,dy,shot=None):
        r=g.locator('[data-al]').bounding_box();x,y=r['x']+26,r['y']+26;ev('touchStart',(x,y))
        for k in range(1,5):ev('touchMove',(x+dx*k/4,y+dy*k/4))
        if shot:S(shot,350)
        ev('touchEnd');g.wait_for_timeout(1000);return DR()
    DR=lambda:g.evaluate("[...document.querySelectorAll('.in')].map(e=>((parseFloat(e.style.getPropertyValue('--r'))%360)+360)%360).join()+' nav'+document.querySelector('nav').style.getPropertyValue('--nr')+' ov'+document.querySelector('#ov').style.getPropertyValue('--od')")
    LB=lambda:g.inner_text('nav [data-a=finish]').strip()+'/'+T()+'/'+g.evaluate("document.querySelector('.nr em').textContent")
    def big():r=0
    # 開始→終了→リセット
    print('起動(前の続き)',LB());g.tap('[data-a=finish]');g.wait_for_timeout(300);print('終了',LB());g.tap('[data-a=finish]');S('1');print('リセット',LB(),V());g.wait_for_timeout(1300);print('待っても',LB());g.tap('[data-a=finish]');g.wait_for_timeout(1300);print('開始',LB());g.reload();g.wait_for_timeout(500);print('開き直し',LB())
    menu('[data-x=new]');print('新しい対戦',LB());g.tap('.pp');g.wait_for_timeout(1300);print('真ん中で開始',LB());g.tap('.pp');print('止める',LB());g.tap('.pp')
    # 向き
    print('下',flick(0,60,'2'));g.tap('[data-al]');S('3',500);print('左',flick(-60,5));S('4');g.tap('[data-a=menu]');S('5');g.tap('#sheet [data-x=close]');g.wait_for_timeout(400);print('上',flick(4,-60));g.tap('[data-a=menu]');S('6');g.tap('#sheet [data-n="4"]');g.tap('[data-x=new]');g.wait_for_timeout(500);print('4人 右',flick(60,0));S('7');print('重なり',over());print('短いなぞり',flick(5,5))
    print('記憶',st()['dir']);g.tap('[data-ro="0"]');g.wait_for_timeout(700);print('1人だけ回す',DR());flick(0,60)
    # カウントダウン
    g.tap('[data-a=menu]');g.wait_for_timeout(450);g.tap('[data-down="1"]');g.wait_for_timeout(200);g.locator('#tmv').scroll_into_view_if_needed();S('8');g.tap('#sheet [data-n="2"]');g.tap('[data-x=new]');g.wait_for_timeout(500);print('50分',LB());g.tap('[data-a=finish]');[(g.wait_for_timeout(500),print('動く',LB(),json.loads(g.evaluate("localStorage.getItem('mtg-life')"))['run'],g.evaluate('Date.now()'))) for _ in range(5)]
    def warp(el):
        g.evaluate("(el)=>{const s=JSON.parse(localStorage.getItem('mtg-life'));s.el=el;s.run=Date.now();window.__s=JSON.stringify(s);}",el);z=g.evaluate("window.__s");h=c.new_page();h.goto('http://127.0.0.1:8129/書体ライセンス.txt');g.goto('about:blank');h.evaluate("z=>localStorage.setItem('mtg-life',z)",z);h.close();g.goto('http://127.0.0.1:8129/');g.wait_for_timeout(300)
    st();warp(45*60000-1500);print('残り5分前',LB());S('9',1700);print('5分',LB(),g.inner_text('#toast'),g.evaluate("document.querySelector('.tm').className"))
    st();warp(50*60000-1000);S('10',1700);print('0',LB(),g.inner_text('#toast'),g.evaluate("document.querySelector('.tm').className"))
    menu('[data-opt=cs]');print('重なり',over(),g.evaluate("[...document.querySelectorAll('.tm')].map(e=>e.scrollWidth+'/'+e.clientWidth).join()"))
    # 低ライフ
    menu('[data-life="20"]','[data-down="0"]','[data-opt=cs]','[data-x=new]')
    for _ in range(3):g.tap('[data-p="0"] .bar [data-d="-5"]')
    for _ in range(4):g.tap('[data-p="1"] .bar [data-d="-5"]')
    g.wait_for_timeout(300);a=g.evaluate("getComputedStyle(document.querySelector('.low')).opacity");S('11',1800);print('5以下 途中',a,'最後',g.evaluate("[...document.querySelectorAll('.low')].map(e=>getComputedStyle(e).opacity).join()"));g.tap('[data-p="0"] .sg.pl');g.wait_for_timeout(1900);print('6',g.evaluate("getComputedStyle(document.querySelector('.low')).opacity"));g.tap('[data-p="0"] .sg.mi')
    menu();g.tap('[data-a=menu]');g.wait_for_timeout(400);g.tap('[data-x=color]');g.wait_for_timeout(300);g.tap('[data-pal="白黒"]');g.tap('#sheet [data-x=close]');S('12',1900)
    menu('[data-ori=land]');g.set_viewport_size({'width':844,'height':390});S('13');print('横 右',flick(60,0));g.tap('[data-a=menu]');S('14');g.tap('#sheet [data-x=close]');g.wait_for_timeout(400);print('横 左',flick(-60,0));S('15');print('重なり',over())
    g.set_viewport_size({'width':360,'height':640});menu('[data-ori=port]');S('16');print('360幅',over(),g.evaluate("[...document.querySelectorAll('nav button')].map(e=>{const r=e.getBoundingClientRect();return Math.round(r.left)+'-'+Math.round(r.right)}).join()"))
    # 端末だけ横にした(中の並びは縦のまま)
    print('err',er,g.evaluate("localStorage.getItem('mtg-life-err')"));b.close()
def mk(l,w,h,c):
    o=Image.new('RGB',((w+8)*c,(h+8)*-(-len(l)//c)),'#777')
    for i,n in enumerate(l):o.paste(Image.open(f'u{n}.png').resize((w,h),1),(i%c*(w+8)+4,i//c*(h+8)+4))
    return o
mk(['1','2','3','4','5','6','7','8'],390,844,4).save('q1.png');mk(['9','10','11','12'],390,844,4).save('q2.png');mk(['13','14','15'],844,390,2).save('q3.png');Image.open('u16.png').save('q4.png')
