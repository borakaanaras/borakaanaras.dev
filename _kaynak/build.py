"""borakaanaras sitesini parçalardan üretir: python3 build.py <çıktı klasörü>
[[Türkçe||English]] -> <span data-en="English">Türkçe</span>
{{i:isim}}          -> SVG ikon (Lucide, ISC lisansı)"""
import html, pathlib, re, sys
P = pathlib.Path(__file__).parent
OUT = pathlib.Path(sys.argv[1])

def svg(body, fill=False):
    a = 'fill="currentColor"' if fill else 'fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" {a} aria-hidden="true">{body}</svg>'

I = {
 'terminal': svg('<polyline points="4 17 10 11 4 5"/><line x1="12" x2="20" y1="19" y2="19"/>'),
 'sun': svg('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2m-7.07-14.07 1.41 1.41m11.32 11.32 1.41 1.41M2 12h2m16 0h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>').replace('<svg ', '<svg class="sun" ', 1),
 'moon': svg('<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>').replace('<svg ', '<svg class="moon" ', 1),
 'menu': svg('<line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="18" y2="18"/>'),
 'arrow-right': svg('<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>'),
 'arrow-up': svg('<path d="m5 12 7-7 7 7"/><path d="M12 19V5"/>'),
 'external': svg('<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>'),
 'calendar': svg('<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>'),
 'clock': svg('<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>'),
 'search': svg('<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>'),
 'code': svg('<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>'),
 'briefcase': svg('<rect width="20" height="14" x="2" y="7" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>'),
 'cap': svg('<path d="M22 10 12 5 2 10l10 5 10-5Z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/><path d="M22 10v6"/>'),
 'award': svg('<circle cx="12" cy="8" r="6"/><path d="M15.48 12.89 17 22l-5-3-5 3 1.52-9.11"/>'),
 'palette': svg('<circle cx="13.5" cy="6.5" r=".5" fill="currentColor"/><circle cx="17.5" cy="10.5" r=".5" fill="currentColor"/><circle cx="8.5" cy="7.5" r=".5" fill="currentColor"/><circle cx="6.5" cy="12.5" r=".5" fill="currentColor"/><path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c.93 0 1.65-.75 1.65-1.69 0-.44-.18-.83-.44-1.12-.29-.29-.44-.65-.44-1.13a1.64 1.64 0 0 1 1.67-1.67h2c3.05 0 5.55-2.5 5.55-5.55C21.97 6.01 17.46 2 12 2z"/>'),
 'server': svg('<rect width="20" height="8" x="2" y="2" rx="2"/><rect width="20" height="8" x="2" y="14" rx="2"/><line x1="6" x2="6.01" y1="6" y2="6"/><line x1="6" x2="6.01" y1="18" y2="18"/>'),
 'wrench': svg('<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>'),
 'bag': svg('<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/>'),
 'chart': svg('<path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>'),
 'phone': svg('<rect width="14" height="20" x="5" y="2" rx="2"/><path d="M12 18h.01"/>'),
 'plug': svg('<path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z"/>'),
 'layers': svg('<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>'),
 'chevron': svg('<path d="m9 18 6-6-6-6"/>'),
 'instagram': svg('<rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/>'),
 'behance': svg('<path d="M7.8 11.2c.9-.4 1.4-1.1 1.4-2.2 0-2-1.5-2.7-3.4-2.7H1v11.4h5c2 0 3.8-.9 3.8-3.2 0-1.4-.7-2.5-2-3.3zM3.3 8.2h2.2c.8 0 1.5.2 1.5 1.1 0 .8-.6 1.1-1.3 1.1H3.3V8.2zm2.4 7.6H3.3v-3.4h2.5c1 0 1.7.4 1.7 1.7 0 1.2-.8 1.7-1.8 1.7zM15.4 4.8h5.2v1.3h-5.2zm2.6 3.3c-2.6 0-4.4 2-4.4 4.6 0 2.7 1.7 4.5 4.4 4.5 2 0 3.4-.9 4-2.9h-2.1c-.2.7-1.1 1.1-1.8 1.1-1.3 0-2-.7-2-2h6c.2-2.7-1.3-5.3-4.1-5.3zm-1.9 3.8c.1-1.1.8-1.8 1.9-1.8 1.1 0 1.7.7 1.8 1.8h-3.7z"/>', fill=True),
 'mail': svg('<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>'),
 'pin': svg('<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>'),
 'send': svg('<path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/>'),
 'github': svg('<path d="M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.56v-2c-3.2.7-3.88-1.37-3.88-1.37-.52-1.33-1.28-1.69-1.28-1.69-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.69 0-1.26.45-2.29 1.19-3.1-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.84 1.19 3.1 0 4.42-2.7 5.39-5.26 5.68.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .5z"/>', fill=True),
 'linkedin': svg('<path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.34V9h3.42v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45z"/>', fill=True),
}

L = './images/Logos/'
# Blog yazıları. date=None -> "Yakında". Yazıyı yayınlayınca date/read/href doldur.
POSTS = [
 dict(cat='mobile', cat_tr='Mobil', cat_en='Mobile', home=True,
      cover='./images/onearth-cover.jpg',
      logos=[L+'react.png', L+'firebase.png'],
      tr='React Native ve Firebase ile Şehir Rehberi: On Earth Nasıl Geliştirildi?',
      en='A City Guide with React Native and Firebase: Building On Earth',
      ex_tr='Fikirden beta sürümüne: veri modeli, Firebase yapısı, ekran akışları ve yayına hazırlanırken karşılaştığım sorunlar.',
      ex_en='From idea to beta: the data model, Firebase setup, screen flows and the problems I hit while getting ready to launch.'),
 dict(cat='commerce', cat_tr='E-Ticaret', cat_en='E-Commerce', home=True,
      cover='./images/duckandpuff-cover.jpg', cover_pos='center 30%',
      glyphs=['bag'],
      tr='Sıfırdan Giyim Markası: Duck&amp;Puff\'ın E-Ticaret Operasyonu',
      en='A Clothing Brand from Scratch: Running Duck&amp;Puff\'s E-Commerce',
      ex_tr='Kumaş tedariği, atölye planlaması, Shopier mağaza kurulumu ve sipariş-stok-kargo-iade akışını tek kişiyle yönetmek.',
      ex_en='Fabric sourcing, workshop planning, setting up the Shopier store and handling orders, stock, shipping and returns solo.'),
 dict(cat='erp', cat_tr='ERP &amp; IT', cat_en='ERP &amp; IT', home=True,
      glyphs=['layers'],
      tr='Teknik Ekip ile İş Birimi Arasında Köprü: ERP (SAP, Logo) Deneyimim',
      en='Bridging Tech and Business: My ERP Experience with SAP and Logo',
      ex_tr='Süreç analizi, kullanıcı yönetimi ve ERP projelerinde iki tarafın dilini konuşmanın neden bu kadar önemli olduğu.',
      ex_en='Process analysis, user management and why speaking both languages matters so much in ERP projects.'),
 dict(cat='mobile', cat_tr='Mobil', cat_en='Mobile',
      glyphs=['phone'],
      tr='App Store Yayın Süreci ve Beta Geri Bildirimlerini Okumak',
      en='Shipping to the App Store and Reading Beta Feedback',
      ex_tr='TestFlight, inceleme süreci, hata kayıtlarını (error logs) analiz etmek ve kullanıcı geri bildirimini iyileştirmeye çevirmek.',
      ex_en='TestFlight, app review, analysing error logs and turning user feedback into real improvements.'),
 dict(cat='web', cat_tr='Web &amp; Backend', cat_en='Web &amp; Backend',
      logos=[L+'firebase.png'], glyphs=['plug'],
      tr='Firebase, Veritabanı ve REST API: Mobil ve Web\'i Birlikte Çalıştırmak',
      en='Firebase, Databases and REST APIs: Making Mobile and Web Work Together',
      ex_tr='Freelance projelerde front-end, Firebase ve dış API entegrasyonlarını uyumlu kurarken izlediğim yol.',
      ex_en='How I wire up front ends, Firebase and third-party APIs so they play well together in freelance projects.'),
 dict(cat='commerce', cat_tr='E-Ticaret', cat_en='E-Commerce',
      glyphs=['chart'],
      tr='Küçük Bir Marka İçin Meta Ads ve Google Ads Optimizasyonu',
      en='Meta Ads and Google Ads Optimisation for a Small Brand',
      ex_tr='Kampanya kurgusu, hedef kitle segmentasyonu, bütçe yönetimi ve satış verisine göre karar almak.',
      ex_en='Campaign structure, audience segmentation, budgeting and making decisions from sales data.'),
]

def post_card(p):
    logos = ''.join(f'<img src="{s}" alt="" />' for s in p.get('logos', []))
    logos += ''.join(I[g].replace('<svg ', '<svg class="glyph" ', 1) for g in p.get('glyphs', []))
    if p.get('cover'):
        media = f'<img class="cover-img" src="{p["cover"]}" alt="" loading="lazy" style="object-position: {p.get("cover_pos", "center")}" />'
    else:
        media = f'<div class="logos">{logos}</div>'
    return f'''          <article class="card post reveal" data-cat="{p['cat']}">
            <div class="post-cover">
              {media}
              <span class="cat">[[{p['cat_tr']}||{p['cat_en']}]]</span>
            </div>
            <div class="post-body">
              <h3>[[{p['tr']}||{p['en']}]]</h3>
              <div class="post-meta"><span>{{{{i:calendar}}}}[[Yakında||Coming soon]]</span><span>{{{{i:clock}}}}[[Taslak||Draft]]</span></div>
              <p>[[{p['ex_tr']}||{p['ex_en']}]]</p>
              <span class="soon">[[Hazırlanıyor||In progress]]</span>
            </div>
          </article>'''

PAGES = {
 'index.html': ('index.body', 'Bora Kaan Aras - Yazılım Geliştirici', 'Bora Kaan Aras - Software Developer',
                'Yazılım geliştirici ve e-ticaret girişimcisi Bora Kaan Aras\'ın kişisel sitesi.', 'Personal site of Bora Kaan Aras, software developer and e-commerce founder.'),
 'blog.html': ('blog.body', 'Blog - Bora Kaan Aras', 'Blog - Bora Kaan Aras',
               'Mobil geliştirme, entegrasyonlar, e-ticaret ve ERP üzerine yazılar.', 'Writing on mobile development, integrations, e-commerce and ERP.'),
 'projects.html': ('projects.body', 'Projeler - Bora Kaan Aras', 'Projects - Bora Kaan Aras',
                   'Bora Kaan Aras\'ın projeleri.', 'Projects by Bora Kaan Aras.'),
 'aboutme.html': ('about.body', 'Hakkımda - Bora Kaan Aras', 'About - Bora Kaan Aras',
                  'Bora Kaan Aras hakkında: deneyim, teknolojiler ve eğitim.', 'About Bora Kaan Aras: experience, technologies and education.'),
 'contact.html': ('contact.body', 'İletişim - Bora Kaan Aras', 'Contact - Bora Kaan Aras',
                  'Bora Kaan Aras ile iletişime geç.', 'Get in touch with Bora Kaan Aras.'),
}

def i18n(m):
    tr, en = m.group(1), m.group(2)
    return f'<span data-en="{html.escape(en, quote=True)}">{tr}</span>'

head, foot = (P/'head.html').read_text(), (P/'foot.html').read_text()
posts_all = '\n'.join(post_card(p) for p in POSTS)
posts_home = '\n'.join(post_card(p) for p in POSTS if p.get('home'))
for out, (body, t_tr, t_en, d_tr, d_en) in PAGES.items():
    page = head + (P/body).read_text() + foot
    page = page.replace('{{POSTS_ALL}}', posts_all).replace('{{POSTS_HOME}}', posts_home)
    page = page.replace('{{TITLE}}', t_tr).replace('{{TITLE_EN}}', t_en).replace('{{DESC}}', d_tr).replace('{{DESC_EN}}', d_en)
    page = re.sub(r'\{\{i:([a-z-]+)\}\}', lambda m: I[m.group(1)], page)
    page = re.sub(r'\[\[(.+?)\|\|(.+?)\]\]', i18n, page, flags=re.S)
    assert '{{' not in page and '[[' not in page and '||' not in page, out
    (OUT/out).write_text(page)
    print('wrote', out)
