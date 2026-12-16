"""Builds the dashboard catalogue and the 3D demo gallery.
Uses the blog page shell (tools/blog.py) and texts from tools/dash_seo.py.

    python3 tools/hub.py
"""
import html, os, sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blog import base, localized_blog, ORIGIN, BRAND, ARROW, ROOT  # noqa: E402
from dash_seo import DASH  # noqa: E402

GROUPS = [
    ('sales', 'Продажи и воронки', 'Sales and funnels', ('sales-funnel', 'retail', 'product-analytics')),
    ('finance', 'Прибыль и деньги', 'Profit and cash flow', ('finance',)),
    ('construction', 'Сроки и смета стройки', 'Construction schedule and budget', ('construction',)),
    ('logistics', 'Рейсы и грузы', 'Trips and shipments', ('logistics', 'forwarding', 'sea-containers')),
    ('appointments', 'Запись и загрузка', 'Bookings and utilisation', ('beauty-salon', 'beauty-3d', 'dental', 'dental-3d')),
    ('team', 'Команда и задачи', 'Teams and tasks', ('staff-crm',)),
]
CATALOGUE_DEMOS = {
    **DASH,
    'construction': {
        **DASH['construction'],
        'en': {'h1': '3D construction site dashboard', 'card': 'Check work schedules, budget, cash flow, crews and deliveries on an interactive site.'},
    },
    'sales-funnel': {
        'path': '/dashboards/funnels/sales/',
        'service': DASH['retail']['service'],
        'ru': {'h1': 'Воронка продаж', 'card': 'Найдите, на каком этапе сделки останавливаются. Сравните источники лидов и выгрузите CSV.'},
        'en': {'h1': 'Sales funnel dashboard', 'card': 'See where deals stall, compare lead sources and export a CSV report.'},
    },
}

DEMOS_3D = {
    'beauty-3d': ('3D-дашборд салона красоты', 'Выберите зону салона, чтобы посмотреть загрузку мастеров, выручку и расход материалов.'),
    'dental-3d': ('3D-дашборд стоматологии', 'Нажмите на кабинет, чтобы проверить загрузку врачей и кресел. Через ресепшн откройте показатели визитов.'),
    'logistics': ('3D-дашборд автопарка', 'Выберите машину в 3D-парке, чтобы посмотреть её статус и показатели. Сравните расходы и маржу рейсов в отчёте.'),
    'sea-containers': ('3D-дашборд морских перевозок', 'Выберите судно на карте, чтобы посмотреть его маршрут. Сравните объём перевозок по портам и линиям в отчёте.'),
    'construction': ('3D-дашборд стройки', 'Нажмите на фасад, чтобы проверить сроки и смету. Через склад найдите задержанную поставку, а в офисе посмотрите ДДС.'),
}
DEMOS_3D_EN = {
    'beauty-3d': ('3D beauty salon dashboard', 'Choose an area of the salon to see staff utilisation, revenue and supply use.'),
    'dental-3d': ('3D dental clinic dashboard', 'Select a room to check dentist and chair utilisation. Reception shows appointment and visit metrics.'),
    'logistics': ('3D fleet dashboard', 'Choose a truck to see its status and metrics. Compare trip costs and margins in the report.'),
    'sea-containers': ('3D ocean freight dashboard', 'Select a vessel to see its route. Compare shipping volumes by port and carrier in the report.'),
    'construction': ('3D construction site dashboard', 'Choose the facade to check the schedule and budget. Find the delayed delivery at the storage yard and open cash flow at the office.'),
}

CSS = '''<style>
.hub-text{max-width:760px;font-size:17px;line-height:1.75;color:#24262c;margin:56px 0 0}
.hub-text h2{font-size:clamp(24px,3vw,34px);letter-spacing:-.035em;line-height:1.15;margin:40px 0 14px}
.hub-text p{margin:0 0 14px}.hub-text ul{margin:0 0 16px;padding-left:22px}.hub-text li{margin:0 0 8px}
.hub-text a{color:#1d63d8}
.post-card .go{margin-top:auto;font-size:13.5px;font-weight:650;color:#1d63d8}
.catalog-nav{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 32px;padding:0;list-style:none}
.catalog-nav a{display:block;padding:8px 13px;border:1px solid #dbe3f0;border-radius:999px;background:#fff;color:#1b54ab;text-decoration:none;font-size:14px}
.catalog-nav a:hover{background:#eef4ff}
.catalog-group{scroll-margin-top:110px;margin-bottom:34px}
.catalog-group h2{font-size:clamp(22px,3vw,30px);margin:0 0 12px;letter-spacing:-.025em}
.catalog-group h3{font-size:20px;line-height:1.25;margin:0;letter-spacing:-.02em}
.catalog-group .service-link{font-size:14px;color:#1b54ab}
.catalog-extras{display:flex;flex-wrap:wrap;gap:10px 22px;margin:0 0 36px}
</style>'''


def build_catalogue():
    url = f'{ORIGIN}/dashboards/'
    def layout(lang):
        en = lang == 'en'
        suffix = '?lang=en' if en else ''
        title = 'Business dashboard examples' if en else 'Примеры дашбордов для бизнеса'
        desc = ('Explore interactive dashboard examples for sales, profit, construction, logistics, bookings and team workload.'
                if en else 'Интерактивные примеры дашбордов для продаж, финансов, стройки, логистики, записи клиентов и управления командой.')
        intro = ('Choose a task and open an interactive demo with sample data.'
                 if en else 'Выберите задачу и откройте интерактивный пример на вымышленных данных.')
        home, choose, open_demo = ('Home', 'Choose a task', 'Open demo') if en else ('Главная', 'Выбрать по задаче', 'Открыть демо')
        service_intro = ('We connect accounting, CRM and spreadsheet data, validate the figures and train your team.'
                         if en else 'Подключаем 1С, CRM и таблицы, сверяем цифры и обучаем команду. Дашборд под ключ — от 65 000 ₽, срок от 2 до 8 недель.')
        service_title = 'Get a dashboard for your business' if en else 'Дашборд под ваш бизнес'
        extra_links = [
            ('/3d-dashboards/', '3D-дашборды', '3D dashboards'),
            ('/dashboards/funnels/', 'Все примеры воронок', 'All funnel examples'),
        ]
        e = html.escape
        nav, sections, parts = [], [], []
        for key, ru_label, en_label, slugs in GROUPS:
            label = en_label if en else ru_label
            nav.append(f'<li><a href="#{key}">{e(label)}</a></li>')
            cards = []
            for slug in slugs:
                demo = CATALOGUE_DEMOS[slug]
                path = demo.get('path', f'/dashboards/{slug}/') + suffix
                name, details = demo[lang]['h1'], demo[lang]['card']
                service, service_ru, service_en = demo['service']
                cards.append(f'''<article class="post-card">
 <h3>{e(name)}</h3><span class="d">{e(details)}</span>
 <a class="go" href="{path}" aria-label="{e(f'{open_demo} · {name}')}">{open_demo} →</a>
 <a class="service-link" href="{service}{suffix}">{e(service_en if en else service_ru)}</a>
</article>''')
                parts.append({'@type': 'WebPage', 'name': name, 'url': ORIGIN + path})
            sections.append(f'<section class="catalog-group" id="{key}"><h2>{e(label)}</h2><div class="post-grid">{"".join(cards)}</div></section>')
        extras = []
        for path, rus, eng in extra_links:
            name = eng if en else rus
            extras.append(f'<a href="{path}{suffix}">{name} →</a>')
            parts.append({'@type': 'WebPage', 'name': name, 'url': ORIGIN + path + suffix})
        service_links = (
            f'<a href="/1c-power-bi/{suffix}">Power BI and 1C</a>' if en
            else '<a href="/1c-power-bi/">Дашборды из 1С и Power BI</a>'
        )
        content = f'''{CSS}
 <section class="blog"><div class="container">
  <div class="blog-head"><p class="blog-crumbs"><a href="/{suffix}">{home}</a> / {title}</p>
   <h1>{title}</h1><p>{intro}</p>
  </div>
  <nav aria-label="{choose}"><ul class="catalog-nav">{"".join(nav)}</ul></nav>
  <div class="catalog-extras">{"".join(extras)}</div>
  {"".join(sections)}
  <div class="hub-text"><h2>{service_title}</h2><p>{service_intro}</p><p>{service_links}</p></div>
 </div></section>'''
        schema = [
            {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title,
             'url': url + suffix, 'description': desc, 'inLanguage': lang, 'hasPart': parts},
            {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'AnalyticsBuild' if en else BRAND, 'item': f'{ORIGIN}/{suffix}'},
                {'@type': 'ListItem', 'position': 2, 'name': title, 'item': url + suffix}]},
        ]
        return {'title': title, 'desc': desc}, schema, content

    ru, ru_schema, ru_content = layout('ru')
    en, en_schema, en_content = layout('en')
    out = localized_blog(url, ru, en, ru_schema, en_schema, ru_content, en_content)
    Path(ROOT, 'dashboards', 'index.html').write_text(out, encoding='utf-8')
    print('built /dashboards/')


def build_3d():
    url = f'{ORIGIN}/3d-dashboards/'
    title = 'Интерактивные 3D-дашборды для бизнеса'
    desc = 'Интерактивные 3D-дашборды с демо-данными: салон красоты, стоматология, автопарк, морские перевозки и стройка. Откройте отчёты прямо из 3D-сцены.'
    en_title = 'Interactive 3D Business Dashboards'
    en_desc = 'Explore five live 3D dashboards: beauty salon, dental clinic, fleet, ocean freight and construction. Open reports directly from the scene.'
    translations = {
        'ru': {
            'galleryHome':'Главная', 'galleryCatalogue':'Примеры дашбордов', 'galleryTitle':'Интерактивные 3D‑дашборды для бизнеса',
            'galleryIntro':'Откройте демо на вымышленных данных. Нажмите на кабинет, машину, судно или объект стройки в 3D-сцене, чтобы перейти к связанным показателям.',
            'galleryOpen':'Открыть демо', 'galleryUse':'Когда 3D помогает читать отчёт',
            'galleryUseText':'3D удобно, когда важно видеть, к какому помещению, машине или маршруту относятся цифры. Например, управляющий клиникой может выбрать кабинет на плане и сразу проверить его загрузку. Для сравнения показателей за период пригодятся графики и таблицы.',
            'galleryConstructionIntro':'На стройке клик по фасаду открывает график работ и показывает, какой поставки не хватает.',
            'galleryConstructionLink':'Дашборд для строительной компании',
            'galleryCTA':'Покажем на цифрах, что происходит в вашем бизнесе',
            'galleryCTADetail':'Созвонимся на 15 минут, разберём вашу ситуацию и назовём стоимость до начала работ.',
        },
        'en': {
            'galleryHome':'Home', 'galleryCatalogue':'Dashboard examples', 'galleryTitle':en_title,
            'galleryIntro':'Open a demo with sample data. Choose a room, a truck, a vessel or a construction area in the scene to see its metrics.',
            'galleryOpen':'Open demo', 'galleryUse':'When a 3D view helps',
            'galleryUseText':'A 3D view ties numbers to a room, vehicle or route. A clinic manager can choose a treatment room on the plan and check utilisation. Charts and tables make it easier to compare metrics over time.',
            'galleryConstructionIntro':'Choose the facade on the construction site to see the work schedule and the delivery causing a delay.',
            'galleryConstructionLink':'Construction company dashboard',
            'galleryCTA':'See what is happening in your business',
            'galleryCTADetail':'In a 15-minute call, we’ll review your situation and give you a price before any work starts.',
        },
    }
    def copy(key, element='span'):
        return f'<{element} data-i18n="{key}">{html.escape(translations["ru"][key])}</{element}>'

    cards = []
    for index, (slug, (name, scenario)) in enumerate(DEMOS_3D.items()):
        loading = 'eager' if index < 2 else 'lazy'
        card_title = f'galleryDemo{index}Title'
        card_text = f'galleryDemo{index}Text'
        translations['ru'][card_title], translations['ru'][card_text] = name, scenario
        translations['en'][card_title], translations['en'][card_text] = DEMOS_3D_EN[slug]
        cards.append(f'''   <a class="post-card demo-3d-card" href="/dashboards/{slug}/" data-svc>
     <img src="/3d-dashboards/media/{slug}.webp" width="864" height="540" alt="" loading="{loading}">
     <div>{copy(card_title, "h2")}{copy(card_text, "p")}<span class="go">{copy("galleryOpen")} <span aria-hidden="true">→</span></span></div>
   </a>''')
    cards_html = '\n'.join(cards)
    content = f'''{CSS}
 <style>
 .demo-3d-grid{{grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;max-width:1080px}}
 .demo-3d-card{{gap:0;padding:0;overflow:hidden}}
 .demo-3d-card:focus-visible{{outline:3px solid #1d63d8;outline-offset:4px}}
 .demo-3d-card img{{display:block;width:100%;height:auto;aspect-ratio:16/10;object-fit:cover;background:#edf1f7;border-bottom:1px solid #e7e8ec}}
 .demo-3d-card>div{{display:flex;flex:1;flex-direction:column;gap:10px;padding:clamp(18px,2.6vw,28px)}}
 .demo-3d-card h2{{font-size:clamp(20px,2.4vw,26px);letter-spacing:-.025em;line-height:1.2;margin:0}}
 .demo-3d-card p{{font-size:15px;color:#535660;line-height:1.55;margin:0 0 6px}}
 .demo-3d-info{{margin-top:42px}}
 @media(max-width:600px){{.demo-3d-grid{{grid-template-columns:1fr;gap:16px}}}}
 </style>
 <section class="blog"><div class="container">
  <div class="blog-head"><p class="blog-crumbs"><a href="/">{copy("galleryHome")}</a> / <a href="/dashboards/">{copy("galleryCatalogue")}</a> / 3D</p>
   {copy("galleryTitle", "h1")}
   {copy("galleryIntro", "p")}
  </div>
  <div class="post-grid demo-3d-grid">
{cards_html}
  </div>
  <div class="hub-text demo-3d-info">
   {copy("galleryUse", "h2")}
   {copy("galleryUseText", "p")}
   <p>{copy("galleryConstructionIntro")} <a href="/construction-analytics/" data-svc>{copy("galleryConstructionLink")}</a></p>
  </div>
 </div></section>
 <section class="blog-cta"><div class="container"><div class="blog-card">
  <div>{copy("galleryCTA", "h2")}{copy("galleryCTADetail", "p")}</div>
  <button type="button" class="solid-btn" data-open-lead><span data-i18n="ctaDiscuss">Оставить заявку</span>{ARROW}</button>
 </div></div></section>'''
    ld = [
        {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title,
         'description': desc, 'url': url, 'inLanguage': 'ru',
         'hasPart': [{'@type': 'WebPage', 'name': info[0], 'url': f'{ORIGIN}/dashboards/{slug}/'}
                     for slug, info in DEMOS_3D.items()]},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': index, 'name': name, 'item': target}
            for index, (name, target) in enumerate(((BRAND, f'{ORIGIN}/'),
                                                   ('Примеры дашбордов', f'{ORIGIN}/dashboards/'),
                                                   (title, url)), start=1)]},
    ]
    en_url = url+'?lang=en'
    en_ld = [
        {'@context':'https://schema.org', '@type':'CollectionPage', 'name':en_title,
         'description':en_desc, 'url':en_url, 'inLanguage':'en',
         'hasPart':[{'@type':'WebPage', 'name':name, 'url':f'{ORIGIN}/dashboards/{slug}/?lang=en'}
                    for slug,(name,_) in DEMOS_3D_EN.items()]},
        {'@context':'https://schema.org', '@type':'BreadcrumbList', 'itemListElement':[
            {'@type':'ListItem', 'position':1, 'name':'AnalyticsBuild', 'item':f'{ORIGIN}/?lang=en'},
            {'@type':'ListItem', 'position':2, 'name':'Dashboard examples', 'item':f'{ORIGIN}/dashboards/'},
            {'@type':'ListItem', 'position':3, 'name':en_title, 'item':en_url},
        ]},
    ]
    destination = Path(ROOT, '3d-dashboards', 'index.html')
    destination.parent.mkdir(exist_ok=True)
    destination.write_text(base(f'{title} — {len(DEMOS_3D)} демо | AnalyticsBuild', desc, url, ld, content,
                                en=(f'{en_title} | AnalyticsBuild', en_desc), translations=translations, en_ld=en_ld),
                           encoding='utf-8')
    print('built /3d-dashboards/')


if __name__ == '__main__':
    build_catalogue()
    build_3d()
