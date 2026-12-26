"""src/ の部品から、配信用の index.html・manifest.webmanifest・sw.js を作る。
使い方: python3 build.py"""
import json, pathlib, re
R = pathlib.Path(__file__).parent
read = lambda p: (R / 'src' / p).read_text(encoding='utf-8')
s = read('app.html')
ver = re.search(r"const VER='([\d.]+)'", s).group(1)
s = (s.replace('@@FONTFACE@@\n', read('fonts.css')).replace('@@FONTNAMES@@', read('font-names.json')).replace('@@ICONS@@', read('icons.json'))
     .replace('<!--PWA-->', '<link rel="manifest" href="manifest.webmanifest">\n<link rel="icon" href="icon-192.png">\n<link rel="apple-touch-icon" href="icon-180.png">'))
assert '@@' not in s
(R / 'index.html').write_text(s, encoding='utf-8')
sw = (R / 'sw.js').read_text(encoding='utf-8')
(R / 'sw.js').write_text(re.sub(r"mtg-life-[\d.]+'", f"mtg-life-{ver}'", sw, count=1), encoding='utf-8')
print('Ver.' + ver)
