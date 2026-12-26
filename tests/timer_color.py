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
    LV=lambda:g.evaluate("[...document.querySelectorAll('.p')].map(p=>[...p.querySelectorAll('.low')].map(e=>e.className.replace('low','').trim()+':'+e.style.opacity).join(' ')).join(' | ')")
    menu('[data-life="20"]','[data-x=new]')
    def digits(i=0): # 実際に描かれた数字の上下(3倍で撮る)
        import io,numpy as np
        out=[]
        for q in('.tt','small'):
            r=g.evaluate("([i,q])=>{const e=document.querySelectorAll('.p')[i].querySelector('.tm '+q);if(e.offsetWidth===0)return null;const c=document.createRange();c.selectNodeContents(e);const b=c.getBoundingClientRect(),t=e.closest('.tm').getBoundingClientRect();return [b.x,t.y+2,b.width,t.height-4,t.y]}",[i,q])
            if not r:out.append(None);continue
            im=Image.open(io.BytesIO(g.screenshot(clip={'x':r[0],'y':r[1],'width':r[2],'height':r[3]}))).convert('L');a=np.asarray(im).astype(int);bg=a[0,0];ys=np.where((abs(a-bg)>90).any(axis=1))[0];k=im.height/r[3];out.append(tuple(float(round(v,1)) for v in(ys[0]/k+2,(ys[-1]+1)/k+2,(ys[-1]+1-ys[0])/k)))
        return out
    print('数字(上端,下端,高さ)',digits());S('1',0);menu('[data-opt=cs]');g.wait_for_timeout(200)
    for f in('std','bold','round','digi','sf','serif','dot','pen'):
        menu(f'[data-font={f}]');print(f,digits())
    menu('[data-font=std]');S('2',200);g.evaluate("(()=>{})()")
    # 色
    g.tap('[data-p="1"] .co');S('3',500);g.tap('[data-p="1"] [data-cp="青マナ"]');S('4',300);g.tap('[data-p="1"] [data-cx]');g.wait_for_timeout(300);print('✕で戻る',st()['pc']);g.tap('[data-p="1"] .co');g.tap('[data-p="1"] [data-cp="赤緑"]');g.tap('[data-p="1"] [data-ck]');g.wait_for_timeout(300);g.tap('[data-p="0"] .co');g.tap('[data-p="0"] [data-cp="白マナ"]');g.tap('[data-p="0"] [data-ck]');S('5',400);print('OK',[bool(x) for x in st()['pc']],g.locator('.cg').count());g.tap('[data-p="0"] .cb');g.wait_for_timeout(300);print('カウンター画面',g.locator('[data-p="0"] [data-add]').count());g.tap('[data-p="0"] .no')
    # 出始める数
    g.tap('[data-a=menu]');g.wait_for_timeout(400);g.tap('[data-sec=warn]');S('6',900);g.fill('#tpv','3');g.press('#tpv','Enter');g.wait_for_timeout(150);g.tap('[data-tc="-1"]');g.fill('#tcv','30');g.press('#tcv','Enter');g.wait_for_timeout(150);print('範囲外',g.inner_text('#toast'),st()['th']);g.tap('#sheet [data-x=close]');g.wait_for_timeout(400)
    pick(0,'dmg1');o=[]
    for k in range(3):g.tap('[data-p="0"] [data-s=poison] .pl');o.append(LV().split(' | ')[0])
    print(o)
    for k in range(17):g.tap('[data-p="0"] [data-s=dmg1] .pl')
    print('17点',LV().split(' | ')[0]);S('7',1200)
    menu('#sheet [data-n="4"]','[data-x=new]');S('8',300);print('4人',digits(),over());g.tap('[data-p="2"] .co');S('9',500);g.tap('[data-p="2"] [data-cp="黒緑"]');g.tap('[data-p="2"] [data-ck]');g.tap('[data-ro="3"]');g.wait_for_timeout(700);g.tap('[data-p="3"] .co');S('10',500);g.tap('[data-p="3"] [data-cx]');g.tap('[data-p="3"] .sg.pl');g.tap('[data-p="0"] .bar [data-d="-5"]');S('11',500);print(digits(),over())
    # 1時間を超えたとき
    L=[]
    for W,H in((390,844),(390,664),(360,640),(320,568),(430,932)):
        g.set_viewport_size({'width':W,'height':H})
        for nn in(1,2,4):
            menu(f'#sheet [data-n="{nn}"]','[data-x=new]')
            for t in('1:23:45','+12:34','+1:23:45'):
                g.evaluate("t=>document.querySelectorAll('.tm').forEach(e=>{e.firstChild.textContent=t;e.classList.toggle('h',t.length>5);e.classList.toggle('x',t.length>7);e.children[1].textContent='.67'})",t)
                w=g.evaluate("[...document.querySelectorAll('.tm')].filter(e=>e.scrollWidth>e.clientWidth).length");v=over()
                if w or v:print(W,H,nn,t,'はみ出し',w,v)
    print('err',er,g.evaluate("localStorage.getItem('mtg-life-err')"));b.close()
def mk(l,w,h,c):
    o=Image.new('RGB',((w+8)*c,(h+8)*-(-len(l)//c)),'#777')
    for i,n in enumerate(l):o.paste(Image.open(f'u{n}.png').resize((w,h),1),(i%c*(w+8)+4,i//c*(h+8)+4))
    return o
mk([str(k) for k in range(1,12)],390,844,4).save('q1.png')
