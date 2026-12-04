"""Builds /dashboards/ - catalogue of example dashboards (Russian).
Uses the blog page shell (tools/blog.py) and texts from tools/dash_seo.py.

    python3 tools/hub.py
"""
import html, os, sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blog import base, cta, ORIGIN, BRAND, ARROW, ROOT  # noqa: E402
from dash_seo import DASH  # noqa: E402

ORDER = ['finance', 'retail', 'beauty-salon', 'beauty-3d', 'dental', 'dental-3d', 'logistics', 'forwarding', 'sea-containers', 'construction', 'product-analytics', 'staff-crm']
TAGS = {'finance': 'Финансы', 'retail': 'Опт и розница', 'beauty-salon': 'Салоны красоты', 'beauty-3d': 'Салоны красоты · 3D', 'dental': 'Стоматология', 'dental-3d': 'Стоматология · 3D',
        'logistics': 'Логистика · 3D', 'forwarding': 'Экспедирование', 'sea-containers': 'Морские перевозки · 3D',
        'construction': 'Стройка · 3D', 'product-analytics': 'Продуктовая аналитика', 'staff-crm': 'Команда и задачи'}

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
</style>'''


def build_catalogue():
    url = f'{ORIGIN}/dashboards/'
    cards = '\n'.join(
        f'   <a class="post-card" href="/dashboards/{s}/"><span class="post-tag">{TAGS[s]}</span><b>{DASH[s]["ru"]["h1"]}</b>'
        f'<span class="d">{DASH[s]["ru"]["card"]}</span><span class="go">Открыть пример →</span></a>' for s in ORDER)
    content = f'''{CSS}
 <section class="blog"><div class="container">
  <div class="blog-head"><p class="blog-crumbs"><a href="/">Главная</a> / Примеры дашбордов</p><h1>Примеры дашбордов для бизнеса</h1>
  <p>{len(ORDER)} интерактивных дашбордов для разных отраслей: финансы, торговля, салоны красоты, стоматология, логистика, стройка, продуктовая аналитика и команда. В примерах можно открывать отчёты, проверять показатели и менять параметры. Данные вымышленные.</p>
  <p style="margin-top:16px"><a href="/3d-dashboards/">Смотреть примеры 3D-дашбордов →</a></p>
  <p style="margin-top:12px"><a href="/dashboards/funnels/">Воронки продаж, сайта, подбора и маркетплейсов →</a></p></div>
  <div class="post-grid">
{cards}
  </div>
  <div class="hub-text">
   <h2>Что такое дашборд и зачем он бизнесу</h2>
   <p>Дашборд - это один экран, на котором собраны главные цифры бизнеса: выручка, прибыль, продажи, клиенты, остатки, загрузка сотрудников. Данные подтягиваются сами из 1С, CRM, кассы, банка и таблиц, поэтому не нужно каждую неделю собирать отчёт вручную.</p>
   <p>Хороший дашборд отвечает на конкретные вопросы руководителя: где теряются деньги, какой отдел не выполняет план, какие клиенты перестали покупать. Поэтому каждый пример выше построен вокруг вопросов отрасли, а не вокруг красивых графиков.</p>
   <h2>Как мы делаем дашборд под ваш бизнес</h2>
   <ul>
    <li>Созваниваемся на 15 минут и выясняем, какие решения вы принимаете и каких цифр не хватает.</li>
    <li>За 48 часов собираем прототип на ваших выгрузках или на одном из примеров.</li>
    <li>Подключаем источники данных и сверяем цифры с бухгалтерией.</li>
    <li>Запускаем, учим команду, первый месяц дорабатываем бесплатно.</li>
   </ul>
   <h2>Сколько стоит разработка дашборда</h2>
   <p>Создание дашборда под ключ - от 65 000 ₽, срок от 2 до 8 недель. Цена зависит от числа источников данных и разделов. Точную стоимость называем после первого созвона. Подробнее по направлениям: <a href="/management-reporting/">управленческая отчётность</a>, <a href="/financial-dashboard/">финансовый анализ</a>, <a href="/1c-power-bi/">дашборды из 1С и Power BI</a>, <a href="/sales-analytics/">аналитика продаж</a>, <a href="/logistics-analytics/">аналитика для логистики</a>, <a href="/dashboard-salona-krasoty/">дашборд для салона красоты</a>, <a href="/dashboard-stomatologii/">дашборд для стоматологии</a> и <a href="/construction-analytics/">дашборд для строительной компании</a>.</p>
  </div>
 </div></section>{cta()}'''
    funnel_hub = {"@type": "WebPage", "name": "Примеры дашбордов по воронкам", "url": f"{ORIGIN}/dashboards/funnels/"}
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Примеры дашбордов для бизнеса", "url": url, "inLanguage": "ru",
           "hasPart": [{"@type": "WebPage", "name": DASH[s]['ru']['h1'], "url": f"{ORIGIN}/dashboards/{s}/"} for s in ORDER] + [funnel_hub]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": BRAND, "item": f"{ORIGIN}/"},
              {"@type": "ListItem", "position": 2, "name": "Примеры дашбордов", "item": url}]}]
    out = base(f'Примеры дашбордов для бизнеса: {len(ORDER)} интерактивных демо',
               'Интерактивные примеры дашбордов: финансы, торговля, салоны красоты, стоматология, логистика, стройка и продуктовая аналитика.',
               url, ld, content)
    open(os.path.join(ROOT, 'dashboards', 'index.html'), 'w', encoding='utf-8').write(out)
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
