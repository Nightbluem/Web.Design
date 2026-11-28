"""Bilingual navigation for the Nordic-inspired design."""
from html import escape
from build import T, brand

# Each panel contains topic columns followed by one illustrated destination.
PANELS = [
    (("Yazılımlar", "Software"), [
        (("Model üretimi", "Model authoring"), [
            ("Revit", "Revit", "Modelden plan ve kesit üretimi.", "Produce plans and sections from the model.", "https://www.autodesk.com/products/revit/overview"),
            ("Archicad", "Archicad", "Mimari tasarım ve dokümantasyon.", "Architectural design and documentation.", "https://www.graphisoft.com/solutions/archicad"),
        ]),
        (("Koordinasyon", "Coordination"), [
            ("Navisworks", "Navisworks", "Disiplin modellerini birlikte inceleyin.", "Review discipline models together.", "https://www.autodesk.com/products/navisworks/overview"),
            ("Solibri", "Solibri", "IFC modellerinde kural tabanlı kontrol.", "Rule-based checks on IFC models.", "https://www.solibri.com/"),
        ]),
        (("Otomasyon", "Automation"), [
            ("Dynamo", "Dynamo", "Görsel programlama ile iş akışları kurun.", "Build workflows with visual programming.", "https://dynamobim.org/"),
            ("Proje uygulamaları", "Project workflows", "Parametre ve teslim kontrollerini otomatikleştirin.", "Automate parameter and delivery checks.", "hizmet-otomasyon.html"),
        ]),
    ], ("pavilion.webp", "Modelleme hizmeti", "BIM modelling", "Bir BIM modelinden hangi teslimleri alabilirsiniz?", "What can your team deliver from one BIM model?", "hizmet-modelleme.html")),
    (("Sektörler", "Industries"), [
        (("Proje türleri", "Project types"), [
            ("Sağlık", "Healthcare", "Hastanede tesisat ve tavan boşlukları.", "Services and ceiling voids in a hospital.", "proje-ornek-hastane.html"),
            ("Konut", "Residential", "Tip katlarda model ve çizim tutarlılığı.", "Consistent models and drawings across typical floors.", "proje-ornek-konut.html"),
            ("Lojistik", "Logistics", "Depolarda çelik sistem ve tesisat geçişleri.", "Steelwork and service routes in a warehouse.", "proje-ornek-lojistik.html"),
        ]),
        (("Birlikte çalıştığımız ekipler", "Project teams"), [
            ("Mimarlar", "Architects", "Model yapısını ve çizim setini planlayın.", "Plan model structure and drawing sets.", "hizmet-modelleme.html"),
            ("Yükleniciler", "Contractors", "Çakışmaları sahaya çıkmadan çözün.", "Resolve clashes before work begins on site.", "hizmet-koordinasyon.html"),
            ("İşverenler", "Owners", "Teslimde ihtiyaç duyulan bilgiyi tanımlayın.", "Define the information needed at handover.", "hizmet-strateji.html"),
        ]),
    ], ("logistics.svg", "Uygulama örnekleri", "Application examples", "Üç proje türünde BIM kararlarını inceleyin.", "Explore BIM decisions across three building types.", "projeler.html")),
    (("Hizmetler", "Services"), [
        (("Planlama", "Planning"), [
            ("BIM stratejisi", "BIM strategy", "Rolleri, kapsamı ve teslimleri belirleyin.", "Define roles, scope and deliverables.", "hizmet-strateji.html"),
            ("Bilgi yönetimi", "Information management", "Ortak veri ortamı ve revizyon düzeni kurun.", "Set up a common data environment and revision workflow.", "hizmet-cde.html"),
        ]),
        (("Proje teslimi", "Project delivery"), [
            ("BIM modelleme", "BIM modelling", "Disiplin modellerini ve çizimleri üretin.", "Develop discipline models and drawings.", "hizmet-modelleme.html"),
            ("Koordinasyon", "Coordination", "Çakışmaları atayın ve çözümünü izleyin.", "Assign clashes and track their resolution.", "hizmet-koordinasyon.html"),
        ]),
        (("Ekip desteği", "Team support"), [
            ("Uygulamalı eğitim", "Practical training", "Kendi projeniz üzerinde birlikte çalışın.", "Learn together on your own project.", "hizmet-egitim.html"),
            ("Otomasyon", "Automation", "Tekrarlanan model kontrollerini hızlandırın.", "Speed up repetitive model checks.", "hizmet-otomasyon.html"),
        ]),
    ], ("pavilion.webp", "Tüm hizmetler", "All services", "Projenizin aşamasına uygun desteği seçin.", "Find support for your stage of the project.", "hizmetler.html")),
    (("Eğitim", "Training"), [
        (("Uygulama konuları", "Training topics"), [
            ("Modelleme", "Modelling", "Katlar, görünümler ve teslim çizimleri.", "Levels, views and delivery drawings.", "hizmet-modelleme.html"),
            ("Model kontrolü", "Model checking", "Çakışma kuralları ve konu takibi.", "Clash rules and issue tracking.", "hizmet-koordinasyon.html"),
        ]),
        (("Ekibiniz için", "For your team"), [
            ("Dosya paylaşımı", "File sharing", "Dosya adları, revizyonlar ve onaylar.", "File naming, revisions and approvals.", "hizmet-cde.html"),
            ("Eğitim ihtiyacınızı tanımlayın", "Plan a training brief", "Ekibin hedefini ve proje aşamasını belirtin.", "Describe your team’s goals and project stage.", "iletisim.html"),
        ]),
    ], ("building.svg", "Uygulamalı BIM eğitimi", "Hands-on BIM training", "Eğitim sürecini ve ekip desteğini inceleyin.", "Explore the training process and team support.", "hizmet-egitim.html")),
    (("Öğrenciler", "Students"), [
        (("Başlangıç kaynakları", "Getting started"), [
            ("Autodesk Education", "Autodesk Education", "Öğrenciler için yazılım erişim koşulları.", "Software access and eligibility for students.", "https://www.autodesk.com/education/edu-software/overview"),
            ("Dynamo Primer", "Dynamo Primer", "Görsel programlamaya örneklerle başlayın.", "Start visual programming with worked examples.", "https://primer2.dynamobim.org/"),
        ]),
        (("Modeli okumak", "Reading a model"), [
            ("Tip kat örneği", "Typical floor example", "Bir konut katında model ve çizimi ilişkilendirin.", "Relate the model to drawings on a residential floor.", "proje-ornek-konut.html"),
            ("Disiplinler arası çalışma", "Working across disciplines", "Bir hastanede tesisatın nasıl koordine edildiğini görün.", "See how building services are coordinated in a hospital.", "proje-ornek-hastane.html"),
        ]),
    ], ("residential.svg", "Örneklerle öğrenin", "Learn by example", "Bir proje türü seçin ve çalışma adımlarını izleyin.", "Choose a project type and follow the workflow.", "projeler.html")),
    (("Keşfet", "Explore"), [
        (("Rehberler", "Guides"), [
            ("BIM yaklaşımımız", "Our BIM approach", "İlk toplantıdan model teslimine kadar çalışma biçimimiz.", "How we work from the first meeting to handover.", "hakkimizda.html"),
            ("openBIM", "openBIM", "buildingSMART ile açık standartları keşfedin.", "Explore open standards with buildingSMART.", "https://www.buildingsmart.org/about/openbim/"),
        ]),
        (("Projenizi hazırlayın", "Prepare your project"), [
            ("Uygulama örnekleri", "Application examples", "Konut, sağlık ve lojistik senaryoları.", "Residential, healthcare and logistics scenarios.", "projeler.html"),
            ("Proje özeti", "Project brief", "Hedefleri ve beklenen teslimleri bir araya getirin.", "Bring goals and expected deliverables together.", "iletisim.html"),
        ]),
    ], ("healthcare.svg", "Hastanede koordinasyon", "Hospital coordination", "Tavan boşluğunda üç disiplinin buluştuğu bir senaryo.", "A ceiling void where three disciplines meet.", "proje-ornek-hastane.html")),
]


def header(page):
    def link_attrs(url):
        current = ' aria-current="page"' if url == page.name else ''
        return f'href="{escape(url, quote=True)}"{current}'

    menus = []
    for title, groups, feature in PANELS:
        columns = []
        for heading, entries in groups:
            links = []
            for tr, en, desc_tr, desc_en, url in entries:
                links.append(f'<a {link_attrs(url)}><strong>{T(tr, en)}</strong><small>{T(desc_tr, desc_en)}</small></a>')
            columns.append(f'<div class="mega-group"><h2>{T(*heading)}</h2>{"".join(links)}</div>')
        img, tr, en, desc_tr, desc_en, url = feature
        card = f'''<a class="mega-feature" {link_attrs(url)}><img src="assets/{img}" alt="" loading="lazy">
          <strong>{T(tr, en)}</strong><small>{T(desc_tr, desc_en)}</small><b aria-hidden="true">→</b></a>'''
        menus.append(f'''<details class="mega-item" name="bim-menu"><summary>{T(*title)}</summary>
          <div class="mega-panel"><div class="mega-grid">{"".join(columns)}{card}</div></div></details>''')

    return f'''<header class="bim-header"><div class="container bim-mast">
      <div class="bim-utility"><a {link_attrs("hakkimizda.html")}>{T("Yaklaşımımız", "Our approach")}</a>
      <div class="language" role="group" aria-label="Dil / Language"><button type="button" data-lang="tr" aria-pressed="true">TR</button><button type="button" data-lang="en" aria-pressed="false">EN</button></div></div>
      <div class="bim-row">{brand()}<button class="bim-toggle" type="button" aria-controls="bim-nav" aria-expanded="false">{T("Menü", "Menu")}</button>
      <nav id="bim-nav" aria-label="Ana menü / Main navigation">{"".join(menus)}</nav>
      <a class="bim-contact" {link_attrs("iletisim.html")}>{T("Projenizi anlatın", "Discuss a project")} <span aria-hidden="true">↗</span></a></div></div></header>
      <div class="mega-shade" hidden></div>'''
