import base64,json,io
from fontTools.ttLib import TTFont
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
B='/home/claude/app/package/files/barlow-condensed-latin-600-normal.woff2'
F=dict(std=('標準',B),bold=('太字','fontsource-anton-5.3.1/package/files/anton-latin-400-normal.woff2'),round=('丸文字','fontsource-nunito-5.3.1/package/files/nunito-latin-900-normal.woff2'),
 digi=('デジタル','dseg-0.46.0/package/fonts/DSEG7-Classic/DSEG7Classic-Bold.ttf'),sf=('近未来','fontsource-orbitron-5.3.1/package/files/orbitron-latin-700-normal.woff2'),
 serif=('明朝風','fontsource-dm-serif-display-5.3.1/package/files/dm-serif-display-latin-400-normal.woff2'),dot=('ドット','fontsource-press-start-2p-5.3.1/package/files/press-start-2p-latin-400-normal.woff2'),pen=('手書き','fontsource-permanent-marker-5.3.1/package/files/permanent-marker-latin-400-normal.woff2'))
base=TTFont(B);CH='0123456789+−-.:→ '
def bounds(gs,n):
    p=BoundsPen(gs);gs[n].draw(p);return p.bounds
css='';names={}
for key,(nm,path) in F.items():
    f=TTFont(path);cm=f.getBestCmap();gs=f.getGlyphSet();up=f['head'].unitsPerEm
    ds=[cm[ord(c)] for c in '0123456789'];bs=[bounds(gs,d) for d in ds]
    H=max(b[3] for b in bs)-min(b[1] for b in bs);y0=min(b[1] for b in bs);W=max(gs[d].width for d in ds)
    s=min(700/H,500/W);dy=350-(y0+H/2)*s;A=round(W*s)
    gl={'.notdef':TTGlyphPen(None).glyph()};mt={'.notdef':(A,0)};cmap={}
    for i,c in enumerate(CH):
        g,src,ss,dd=cm.get(ord(c)),gs,s,dy
        if c in '→' or g is None or (c in '+−-' and key in('digi','pen')):
            g,src=base.getBestCmap().get(ord(c)),base.getGlyphSet();ss,dd=1000/base['head'].unitsPerEm,0
            if g is None: continue
        w=src[g].width*ss;adv=A if c.isdigit() else round(max(w,190) if c in '.:' else w)
        if c in '.:' and key=='digi': # 7セグは記号の幅が0なので自前で点を打つ
            adv=200;p=TTGlyphPen(None)
            for y in((0,) if c=='.' else (160,440)):
                p.moveTo((55,y));p.lineTo((55,y+90));p.lineTo((145,y+90));p.lineTo((145,y));p.closePath()
            gl[f'g{i}']=p.glyph()
        else:
            p=TTGlyphPen(None);rp=DecomposingRecordingPen(src);src[g].draw(rp);rp.replay(TransformPen(Cu2QuPen(p,1.0,reverse_direction=False),(ss,0,0,ss,(adv-w)/2,dd)));gl[f'g{i}']=p.glyph()
        mt[f'g{i}']=(adv,0);cmap[ord(c)]=f'g{i}'
    fb=FontBuilder(1000,isTTF=True);fb.setupGlyphOrder(list(gl));fb.setupCharacterMap(cmap);fb.setupGlyf(gl)
    fb.setupHorizontalMetrics({k:(v[0],fb.font['glyf'][k].xMin if fb.font['glyf'][k].numberOfContours else 0) for k,v in mt.items()})
    fb.setupHorizontalHeader(ascent=950,descent=-250);fb.setupNameTable(dict(familyName='LifeNum '+key,styleName='Regular'));fb.setupOS2(sTypoAscender=950,sTypoDescender=-250,sTypoLineGap=0,usWinAscent=950,usWinDescent=250,fsSelection=0xC0);fb.setupPost()
    fb.font.flavor='woff2';o=io.BytesIO();fb.save(o);b=o.getvalue()
    css+=f'@font-face{{font-family:N-{key};src:url(data:font/woff2;base64,{base64.b64encode(b).decode()}) format("woff2");font-weight:600}}\n';names[key]=nm;print(key,len(b),'幅',A,'高さ',round(H*s))
open('fonts.css','w').write(css);open('names.json','w').write(json.dumps(names,ensure_ascii=False))
h='<style>'+css+'body{background:#111;color:#eee;margin:10px}div{display:inline-block;width:190px;margin:4px;border:1px solid #444;text-align:center}b{font-weight:600;font-size:70px;line-height:1;display:block;outline:1px dotted #555}</style>'+''.join(f'<div style="font-family:N-{k}"><b>20</b><b style="font-size:34px">1396:47</b><b style="font-size:34px">08:59.42</b><b style="font-size:30px">−5 +10→</b></div>' for k in F)
open('p.html','w').write(h)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=840,height=400));g.goto('file:///home/claude/fonts/p.html');g.wait_for_timeout(300);g.screenshot(path='p.png')
