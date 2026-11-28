"""Build the bilingual static site from src/ and assets/; no dependencies required."""
from pathlib import Path
from html import escape
import json, re, shutil

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / 'site.json').read_text())
URL = CONFIG['url'].rstrip('/')
OUT = ROOT / 'out' / 'deploy'

def T(tr, en):
    return f'<span lang="tr">{tr}</span><span lang="en">{en}</span>'

NAV = [('hizmetler.html','Hizmetler','Services','hizmetler'), ('projeler.html','Uygulamalar','Applications','projeler'), ('hakkimizda.html','Yaklaşımımız','Our approach','hakkimizda')]

def brand():
    return f'<a class="brand" href="./" aria-label="{escape(CONFIG["name"])}"><img src="assets/logo.svg" width="44" height="40" alt=""><span><strong>{escape(CONFIG["short_name"])}</strong><small>BIM Consulting</small></span></a>'

def header(meta):
    nav=''.join(f'<a href="{href}"'+(' aria-current="page"' if meta['nav']==key else '')+f'>{T(tr,en)}</a>' for href,tr,en,key in NAV)
    return f'''<a class="skip" href="#main">{T('İçeriğe geç','Skip to content')}</a>
<header class="site-header"><div class="container header-inner">{brand()}
<button class="menu-toggle" type="button" aria-controls="main-nav" aria-expanded="false"><span class="menu-icon" aria-hidden="true"></span>{T('Menü','Menu')}</button>
<nav id="main-nav" class="main-nav" aria-label="Ana menü / Main navigation">{nav}<a class="mobile-contact" href="iletisim.html">{T('İletişim','Contact')}</a></nav>
<div class="header-actions"><div class="language" role="group" aria-label="Dil / Language"><button type="button" data-lang="tr" aria-pressed="true">TR</button><button type="button" data-lang="en" aria-pressed="false">EN</button></div><a class="button button-small" href="iletisim.html">{T('Projenizi anlatın','Tell us about your project')}</a></div></div></header>'''

def footer(page):
    suffix = "" if page.stem == "index" else page.name
    links=''.join(f'<a href="{href}">{T(tr,en)}</a>' for href,tr,en,_ in NAV)
    return f'''<footer class="site-footer"><div class="container"><div class="footer-top"><div>{brand()}<p>{T('Doğru bilgi. Birlikte çalışan ekipler.','Clear information. Connected teams.')}</p></div><nav aria-label="Alt menü / Footer navigation">{links}<a href="iletisim.html">{T('İletişim','Contact')}</a></nav></div><div class="footer-bottom"><nav aria-label="Tasarım alternatifleri / Design alternatives"><a href="Alt_01/{suffix}">Alt_01</a> · <a href="Alt_02/{suffix}">Alt_02</a> · <a href="Alt_03/{suffix}">Alt_03</a></nav><span>© 2026 {escape(CONFIG['name'])}</span><span>{T('BIM stratejisi · Modelleme · Koordinasyon','BIM strategy · Modelling · Coordination')}</span></div></div></footer>'''

def render(path):
    source=path.read_text()
    meta=json.loads(re.search(r'<!--meta (.*?)-->',source,re.S).group(1))
    meta['title']=meta['title'].replace('Firma Adı BIM',CONFIG['name'])
    main=re.search(r'<main\b.*?</main>',source,re.S).group(0)
    titles={'index':'BIM consultancy & coordination','hizmetler':'BIM services','hakkimizda':'Our approach','projeler':'BIM application scenarios','iletisim':'Tell us about your project','hizmet-strateji':'BIM strategy','hizmet-modelleme':'BIM modelling','hizmet-koordinasyon':'BIM coordination','hizmet-cde':'Information management & CDE','hizmet-otomasyon':'BIM automation','hizmet-egitim':'Training & team support','proje-ornek-hastane':'Healthcare BIM scenario','proje-ornek-konut':'Residential BIM scenario','proje-ornek-lojistik':'Logistics BIM scenario'}
    title_en=titles[path.stem]+' | '+CONFIG['name']
    main=main.replace('<main id="main">', '<main id="main" data-title-tr="'+escape(meta['title'],quote=True)+'" data-title-en="'+escape(title_en,quote=True)+'">')
    contact=''
    if CONFIG.get('email'):
        email=escape(CONFIG['email'],quote=True)
        contact+=f'<a href="mailto:{email}">{email}</a>'
    if CONFIG.get('phone'):
        phone=escape(CONFIG['phone'])
        dial=''.join(c for c in CONFIG['phone'] if c in '+0123456789')
        contact+=f'<a href="tel:{dial}">{phone}</a>'
    if not contact:
        contact='<p class="notice">'+T('Şirketin doğrudan iletişim bilgileri henüz eklenmedi. Proje özetinizi hazırlayıp daha sonra paylaşmak üzere saklayabilirsiniz.','Direct company contact details have not been added yet. You can prepare a project brief and keep it to share later.')+'</p>'
    main=main.replace('{{CONTACT_DETAILS}}',contact).replace('{{CONTACT_EMAIL}}',escape(CONFIG.get('email',''),quote=True))
    canonical=URL+'/'+('' if path.stem=='index' else path.name)
    policy="default-src 'self'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'; upgrade-insecure-requests"
    return f'''<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{policy}"><meta name="referrer" content="strict-origin-when-cross-origin">
<title>{escape(meta['title'])}</title><meta name="description" content="{escape(meta['desc'])}">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(meta['title'])}"><meta property="og:description" content="{escape(meta['desc'])}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{URL}/assets/logo.png"><link rel="canonical" href="{canonical}">
<link rel="icon" type="image/svg+xml" href="assets/logo.svg"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="assets/style.css">
<script src="assets/site.js" defer></script></head><body>{header(meta)}{main}{footer(path)}</body></html>'''

def build():
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/'assets').mkdir(exist_ok=True)
    for name in ('style.css','site.js','logo.svg','logo.png','building.svg','healthcare.svg','residential.svg','logistics.svg'):
        shutil.copy2(ROOT/'assets'/name,OUT/'assets'/name)
    pages=sorted((ROOT/'src').glob('*.html'))
    for page in pages:(OUT/page.name).write_text(render(page))
    (OUT/'.nojekyll').write_text('')
    (OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
    locs=''.join(f'<url><loc>{URL}/{"" if p.stem=="index" else p.name}</loc></url>' for p in pages)
    (OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+locs+'</urlset>\n')
    print(f'Built {len(pages)} pages into {OUT}')

if __name__=='__main__':build()
