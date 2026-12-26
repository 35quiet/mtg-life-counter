import http.server,threading,json
from playwright.sync_api import sync_playwright
from PIL import Image
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=str(__import__('pathlib').Path(__file__).parents[1]),**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8128),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=1.5)
    c.add_init_script("if(!localStorage.getItem('mtg-life'))localStorage.setItem('mtg-life',JSON.stringify({v:3,n:2,start:20,t0:Date.now()-754000,first:-1,seen:'2.3',ps:[{life:14,dmg:[0,0,0,0],c:{poison:3},f:{},a:['poison']},{life:20,dmg:[0,0,0,0],c:{},f:{},a:[]}],hist:[],col:{}}))")
    g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' else 0)
    def S(n,w=500):g.wait_for_timeout(w);g.screenshot(path=f'u{n}.png')
    V=lambda:g.evaluate("[...document.querySelectorAll('.num b span:first-child')].map(x=>x.textContent).join()")
    T=lambda:g.inner_text('#time .tv').replace('\n','')
    def st():g.wait_for_timeout(300);return json.loads(g.evaluate("localStorage.getItem('mtg-life')"))
    cd=c.new_cdp_session(g)
    ev=lambda t,*pts:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y} for x,y in pts]})
    def mid(sel):
        r=g.locator(sel).bounding_box();return r['x']+r['width']/2,r['y']+r['height']/2
    def tapd(i,dx,dy=8):
        x,y=mid(f'[data-r="{i}"]');g.touchscreen.tap(x+dx,y+dy);g.wait_for_timeout(750);return V()
    def drag(sel,dx,dy,n=10,hold=0,wait=0):
        x,y=mid(sel);ev('touchStart',(x,y))
        for i in range(1,n+1):
            ev('touchMove',(x+dx*i/n,y+dy*i/n))
            if wait:g.wait_for_timeout(wait)
        if hold:g.wait_for_timeout(hold)
        ev('touchEnd');g.wait_for_timeout(1300)
    def menu(*sel):
        g.tap('[data-a=menu]');g.wait_for_timeout(450)
        for s in sel:g.tap(s)
        g.wait_for_timeout(500)
        if g.evaluate("document.querySelector('#stage').classList.contains('open')"):g.tap('#sheet [data-x=close]');g.wait_for_timeout(450)
    def pick(i,*ks):
        for k in ks:g.tap(f'[data-p="{i}"] .cb');g.tap(f'[data-p="{i}"] [data-add={k}]');g.wait_for_timeout(330)
    g.goto('http://127.0.0.1:8128/');g.wait_for_timeout(500);g.tap('#sheet [data-x=close]');S('1');print('引き継ぎ',V(),T())
    menu('[data-x=new]');W=g.evaluate("document.querySelector('[data-r=\"0\"]').clientWidth");import math
    off=lambda n:W/2*math.sin(n*.085)
    print('幅',W,'右の30の数字→',tapd(0,off(10),-16),'左へ3目盛り→',tapd(0,off(-3)),'右へ7→',tapd(0,off(7)),'向かい(逆さ)の30→',tapd(1,-off(10),16),'履歴',[ (h.get('from'),h.get('to')) for h in st()['hist'][:4]])
    x,y=mid('[data-r="0"]');g.touchscreen.tap(x+off(10),y-16);S('2',90);g.wait_for_timeout(700)
    R=[]
    for w in(0,1,2):
        menu('[data-x=new]');menu(f'[data-wt="{w}"]');drag('[data-r="0"]',-40,0,n=5,wait=8);R.append(V().split(',')[0])
    print('重さ 軽い/普通/重い 同じはじき方で',R);menu('[data-wt="1"]')
    # timer
    menu('[data-x=new]');bx=lambda:g.evaluate("[...document.querySelectorAll('nav>*,#time>button,.p,.tb,.bar')].map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(v=>v.toFixed(1)).join()}).join('|')")
    a=bx();g.wait_for_timeout(1300);print('時間が進んでも配置は不変',a==bx(),T());g.tap('[data-a=pause]');t=T();g.wait_for_timeout(1300);print('一時停止',t,T(),a==bx());S('3',0);g.reload();g.wait_for_timeout(400);print('開き直しても停止',T());g.tap('[data-a=pause]');g.wait_for_timeout(1300);print('再開',T())
    menu('[data-opt=cs]');q=[T() for _ in range(3) if not g.wait_for_timeout(60)];print('1/100',q,'配置不変',a==bx());S('4',0);g.tap('[data-p="0"] .sg.mi');g.tap('[data-a=finish]');t=T();S('5',600);print('終了',t,T(),st()['over']);g.tap('[data-a=pause]');g.wait_for_timeout(300);print('終了を取り消して再開',st()['over']);g.tap('[data-a=finish]');g.wait_for_timeout(200);g.tap('[data-a=finish]');g.wait_for_timeout(400);print('新しい対戦',V(),T())
    g.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('mtg-life'));s.run=Date.now()-3600000*2-1234000;localStorage.setItem('x',JSON.stringify(s))})()")
    menu('[data-opt=cs]')
    # dice
    g.tap('[data-a=dice]');g.wait_for_timeout(1600);S('6',0);g.tap('[data-cnt="3"]');g.wait_for_timeout(700);mv=g.evaluate("[...document.querySelectorAll('.die b')].map(x=>x.textContent).join()");g.wait_for_timeout(1000);r=g.evaluate("[...document.querySelectorAll('.die b')].map(x=>+x.textContent)");print('3個',r,sum(r),g.inner_text('.dt').replace('\n',' '));S('7',0);g.tap('[data-cnt="6"]');g.wait_for_timeout(1700);S('8',0);g.tap('[data-k=coin]');g.wait_for_timeout(1800);S('9',0);print(g.inner_text('.dt').replace('\n',' '));g.touchscreen.tap(20,20);g.wait_for_timeout(350)
    # layout
    pick(0,'poison','energy');pick(1,'rad','tax','mon','exp');S('10')
    menu('#sheet [data-n="1"]','[data-x=new]');S('11');pick(0,'poison');S('12');pick(0,'energy','rad','dmg1','mon');B0=g.locator('.box').bounding_box();S('13');pick(0,'ticket','tax','storm','ring','speed','exp','dmg2');print('カウンターを足しても面は不変',B0==g.locator('.box').bounding_box());S('14')
    g.tap('[data-ro="0"]');S('15',800);g.tap('[data-ro="0"]');S('16',800);g.tap('[data-ro="0"]');g.wait_for_timeout(700);g.tap('[data-ro="0"]');g.wait_for_timeout(700)
    menu('[data-ori=land]');g.set_viewport_size({'width':844,'height':390});S('17');menu('#sheet [data-n="4"]','[data-x=new]');pick(0,'dmg1','dmg2','dmg3','poison');pick(1,'energy');menu('[data-opt=cs]');S('18');g.tap('[data-a=dice]');g.wait_for_timeout(1700);S('19',0);g.touchscreen.tap(8,8);g.wait_for_timeout(300);g.set_viewport_size({'width':390,'height':844});menu('[data-ori=port]');S('20')
    i=0
    for f in('bold','round','digi','sf','serif','dot','pen'):
        g.tap('[data-a=menu]');g.wait_for_timeout(300);g.tap(f'[data-font={f}]');
        if f=='bold':S('21',200)
        g.tap('#sheet [data-x=close]');g.wait_for_timeout(350)
        if f=='bold':menu('#sheet [data-n="2"]','[data-x=new]');[g.tap('[data-p="0"] .bar [data-d="5"]') for _ in range(17)]
        S('f'+f,300)
    g.reload();g.wait_for_timeout(400);print('書体の記憶',st()['font'],'err',er)
    b.close()
def mk(l,w,h,c):
    o=Image.new('RGB',((w+8)*c,(h+8)*-(-len(l)//c)),'#777')
    for i,n in enumerate(l):o.paste(Image.open(f'u{n}.png').resize((w,h),1),(i%c*(w+8)+4,i//c*(h+8)+4))
    return o
mk(['1','2','4','5','6','7','8','9'],390,844,4).save('q1.png');mk(['10','11','12','13','14','15','16','20'],390,844,4).save('q2.png');mk(['17','18','19'],780,360,2).save('q3.png');mk(['21','fbold','fround','fdigi','fsf','fserif','fdot','fpen'],390,844,4).save('q4.png')
