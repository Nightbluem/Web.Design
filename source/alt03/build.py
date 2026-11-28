"""Build the third design using the shared bilingual service pages."""
from pathlib import Path
from shutil import copy2
import sys

SOURCE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE))
import build as shared

OUT = SOURCE.parent / 'Alt_03'
BASE = shared.URL + '/Alt_03'
T = shared.T

def version_links(page):
    suffix = '' if page.stem == 'index' else page.name
    links = []
    for name in ('Alt_01','Alt_02','Alt_03'):
        active = ' aria-current="page"' if name == 'Alt_03' else ''
        links.append(f'<a href="../{name}/{suffix}"{active}>{name}</a>')
    return ' · '.join(links)

def local_page(page):
    from re import sub
    content = shared.render(page).replace(shared.URL+'/', BASE+'/')
    if page.stem == 'index':
        home = (SOURCE/'alt03'/'home.html').read_text()
        content = sub(r'(<main[^>]*>).*?</main>', lambda m: m[1]+home+'</main>', content, flags=__import__('re').S)
    content = sub(r'(<nav aria-label="Tasarım alternatifleri / Design alternatives">).*?</nav>', lambda m:m[1]+version_links(page)+'</nav>', content)
    current = ' aria-current="page"' if page.stem == 'hizmet-egitim' else ''
    training = '<a href="hizmet-egitim.html"'+current+'>'+T('Eğitim','Training')+'</a>'
    content = content.replace('<a class="mobile-contact"',training+'<a class="mobile-contact"')
    content = content.replace('<link rel="stylesheet" href="assets/style.css">','<link rel="stylesheet" href="assets/style.css"><link rel="stylesheet" href="assets/nord.css">')
    return content

(OUT/'assets').mkdir(parents=True,exist_ok=True)
for asset in (SOURCE/'assets').iterdir():
    if asset.is_file():copy2(asset,OUT/'assets'/asset.name)
for page in (SOURCE/'src').glob('*.html'):
    (OUT/page.name).write_text(local_page(page))
