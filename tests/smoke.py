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
    g.goto('http://127.0.0.1:8129/');g.wait_for_timeout(500);g.tap('#sheet [data-x=close]');S('1');print('引き継ぎ',V(),T(),[x['a'] for x in st()['ps']],[x['f'] for x in st()['ps']])
    print('遅い2回',dbl(0,600),'速い2回→',dbl(0),'もう一度',dbl(0));g.tap('[data-p="0"] .sg.pl');print('+1',V(),[(h.get('from'),h.get('to')) for h in st()['hist'][:3]])
    g.tap('[data-a=menu]');g.wait_for_timeout(450);S('2',0);g.fill('#stv','35');g.press('#stv','Enter');g.wait_for_timeout(100);g.tap('[data-st="1"]');shut();print('36へ',dbl(0),dbl(1))
    g.tap('[data-a=menu]');g.wait_for_timeout(450);g.fill('#stv','0');g.press('#stv','Enter');print('0は拒否',g.input_value('#stv'),g.inner_text('#toast'));g.tap('[data-life="20"]');shut()
    # flags
    fl=lambda:[(x['a'],[k for k in x['f'] if x['f'][k]]) for x in st()['ps']]
    pick(1,'mon','ini','exp','tax');S('3');print('追加直後',fl());g.tap('[data-p="1"] [data-s=mon]');S('4');print('相手がオン',fl());g.tap('[data-p="1"] [data-s=mon]');g.tap('[data-p="0"] [data-s=mon]');print('戻す',fl())
    g.tap('[data-p="0"] .cb');g.tap('[data-p="0"] [data-add=energy]');S('5');g.tap('[data-p="0"] .no');print('やめる',fl()[0]);pick(0,'energy','poison','ini');print('追加と外す',fl()[0],[ (h.get('note'),h.get('path')) for h in st()['hist'][:2]])
    # timer
    g.tap('.pp');t=T();g.wait_for_timeout(1300);S('6',0);print('停止',t==T(),T());g.tap('.pp');g.wait_for_timeout(1300);print('再開',T());g.tap('[data-a=finish]');S('7');g.tap('[data-a=finish]');g.wait_for_timeout(400);print('新規',V(),T(),fl())
    # dice
    for i,n in((0,'8'),(1,'9')):
        g.tap(f'[data-p="{i}"] .di');g.wait_for_timeout(1700);S(n,0);g.touchscreen.tap(12,300);g.wait_for_timeout(400)
    print('重なり n2',over())
    g.tap('[data-ro="0"]');S('10',800);print('横向き',over());g.tap('[data-p="0"] .di');g.wait_for_timeout(500);g.tap('[data-cnt="6"]');g.wait_for_timeout(1800);S('11',0);g.touchscreen.tap(12,300);g.wait_for_timeout(400)
    menu('[data-opt=cs]','#sheet [data-n="4"]','[data-x=new]');S('12');print('n4',over(),V())
    pick(0,'mon','ini','poison');pick(1,'dmg0','dmg2','dmg3','poison','energy','ini');pick(2,'mon');g.tap('[data-p="2"] [data-s=mon]')
    for _ in range(13):g.tap('[data-p="0"] .bar [data-d="5"]')
    for _ in range(8):g.tap('[data-p="2"] .bar [data-d="-5"]')
    g.tap('[data-p="3"] .cb');S('13');g.tap('[data-p="3"] .no');print('n4+',over());g.tap('[data-p="1"] .di');g.wait_for_timeout(400);g.tap('[data-k=first]');g.wait_for_timeout(1700);S('14',0);g.touchscreen.tap(8,300);g.wait_for_timeout(400);g.tap('[data-ro="3"]');g.wait_for_timeout(700);S('15');print('n4縦長',over())
    menu('#sheet [data-n="3"]','[data-x=new]');S('16');print('n3',over())
    menu('#sheet [data-n="1"]','[data-x=new]');pick(0,'poison','energy','mon','ini','tax');g.tap('[data-s=mon]');S('17');print('n1',over(),dbl(0))
    menu('[data-ori=land]');g.set_viewport_size({'width':844,'height':390});S('18');print('n1横',over());menu('#sheet [data-n="2"]','[data-x=new]');pick(1,'poison','mon');S('19');g.tap('[data-p="1"] .di');g.wait_for_timeout(1700);S('20',0);g.touchscreen.tap(400,8);g.wait_for_timeout(400);menu('#sheet [data-n="4"]','[data-x=new]');S('21');print('n4横',over())
    # 向き
    NR=lambda:g.evaluate("getComputedStyle(document.querySelector('nav')).getPropertyValue('--nr')")
    g.set_viewport_size({'width':390,'height':844});menu('[data-ori=port]','#sheet [data-n="2"]','[data-x=new]');print('nav 向かい合わせ',NR());g.tap('[data-ro="0"]');g.wait_for_timeout(700);print('ばらばら',NR());g.tap('[data-ro="0"]');S('22',900);print('全員180',NR(),over())
    for i in(0,1):g.tap(f'[data-ro="{i}"]');g.wait_for_timeout(650)
    S('23',900);print('全員270',NR(),over());g.reload();g.wait_for_timeout(500);print('開き直し',NR())
    for i in(0,1):g.tap(f'[data-ro="{i}"]');g.wait_for_timeout(650)
    S('24',900);print('全員0',NR())
    menu('#sheet [data-n="4"]','[data-x=new]')
    for i in range(4):
        while g.evaluate(f"document.querySelector('[data-p=\"{i}\"] .in').style.getPropertyValue('--r')")!='0deg':g.tap(f'[data-ro="{i}"]');g.wait_for_timeout(700)
    menu('[data-opt=cs]');pick(1,'poison','mon','energy','rad');g.tap('.pp');g.evaluate("(()=>{})()");S('25');print('n4全員0',over());g.tap('.pp')
    g.evaluate("document.querySelectorAll('.tm').forEach(e=>{e.classList.add('h','ms');e.firstChild.textContent='1:23:45';e.children[1].hidden=false;e.children[1].textContent='.67'})");g.tap('[data-a=pause]');print('時:分:秒の幅',g.evaluate("[...document.querySelectorAll('.tm')].map(e=>e.scrollWidth+'/'+e.clientWidth).join()"))
    print('err',er,g.evaluate("localStorage.getItem('mtg-life-err')"));b.close()
def mk(l,w,h,c):
    o=Image.new('RGB',((w+8)*c,(h+8)*-(-len(l)//c)),'#777')
    for i,n in enumerate(l):o.paste(Image.open(f'u{n}.png').resize((w,h),1),(i%c*(w+8)+4,i//c*(h+8)+4))
    return o
mk(['1','2','3','4','5','6','7','8'],390,844,4).save('q1.png');mk(['9','10','11','12','13','14','15','16'],390,844,4).save('q2.png');mk(['18','19','20','21'],844,390,2).save('q3.png');mk(['17','22','23','24','25'],390,844,5).save('q4.png')
