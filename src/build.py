"""Rebuild ../index.html from app.src.html. Run: python3 build.py"""
import base64, pathlib
here = pathlib.Path(__file__).parent
s = (here / 'app.src.html').read_text(encoding='utf-8')
css = ''.join(
    "@font-face{font-family:Inter;font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"
    % (w, base64.b64encode((here / 'fonts' / f'inter-latin-{w}-normal.woff2').read_bytes()).decode())
    for w in (400, 600, 700))
photo = base64.b64encode((here / 'photo.jpg').read_bytes()).decode()
s = s.replace('url(PHOTO)', f'url(data:image/jpeg;base64,{photo})')
(here.parent / 'index.html').write_text(s.replace('/*FONTS*/', css), encoding='utf-8')
