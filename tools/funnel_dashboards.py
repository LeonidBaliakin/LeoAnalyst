"""Generate AnalyticsBuild's funnel hub and interactive report pages."""
from html import escape
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "dashboards" / "funnels"
URL = "https://analyticsbuild.com"
ROUTE = "/dashboards/funnels/"


def pair(ru, en):
    return {"ru": ru, "en": en}


def stage(ru, en, action_ru, action_en):
    return {"name": pair(ru, en), "action": pair(action_ru, action_en)}


def segment(key, ru, en, counts, *amounts):
    return {"key": key, "name": pair(ru, en), "counts": counts, "amounts": amounts}


PAGES = {
    "sales": {
        "title": pair("Воронка продаж", "Sales funnel"),
        "seo_en_title": "Sales Funnel Dashboard from Lead to Payment",
        "description": pair(
            "Интерактивная воронка продаж от лида до оплаты. Сравните конверсию CRM по источникам и скачайте шаблон отчёта.",
            "Compare CRM conversion by lead source, see where deals are lost before payment and download a free sales funnel report template.",
        ),
        "intro": pair(
            "Сравните конверсию от лида до оплаты по источникам. Выберите источник и скачайте CSV с количеством сделок, конверсией и потерями на каждом этапе.",
            "Compare lead-to-payment conversion by source. Choose a source and download a CSV with deal counts, stage conversion and drop-offs.",
        ),
        "about": pair(
            "В одной когорте считаются уникальные сделки CRM, которые дошли до каждого этапа. Дата первого поступления определяет когорту. Статус «Выиграно» фиксирует согласованную сделку, а «Оплаты» подтверждаются поступлениями по этой же сделке.",
            "The cohort contains unique CRM deals grouped by the date they entered the funnel. Won deals have an agreed contract. A deal counts as paid when a payment is recorded against it.",
        ),
        "source_help": pair(
            ("Какие поля CRM нужны для шаблона", (
                "ID сделки и дата её создания определяют, какие сделки попадут в отчёт.",
                "Источник лида задаёт фильтр. Даты встречи, КП и выигрыша дают количество сделок на каждом этапе.",
                "ID заказа или счёта связывает сделку с датой и суммой первой оплаты. CSV содержит сводные показатели, которые можно перенести в Excel или Power BI.",
            )),
            ("Map your CRM fields to the report", (
                "Use the deal ID and creation date to identify unique deals and define the reporting cohort.",
                "Use lead source as the filter. Count deals by their meeting, proposal and won dates.",
                "Join the first payment date and amount to the deal using its order or invoice ID. Open the exported stage totals in Excel or load them into Power BI.",
            )),
        ),
        "blog": "analiz-voronki-prodazh",
        "dimension": pair("Источник лида", "Lead source"),
        "stages": [
            stage("Лиды", "Leads", "Сверьте идентификаторы CRM и исключите повторные заявки.", "Check CRM identifiers and remove duplicate enquiries."),
            stage("Встречи", "Meetings", "Проверьте время первого ответа и долю лидов, до которых менеджер дозвонился.", "Check first-response time and the share of leads the sales team reached."),
            stage("КП", "Proposals", "Посмотрите, по каким встречам не отправили КП, и проверьте время подготовки.", "Review meetings without a follow-up proposal and check preparation time."),
            stage("Выиграно", "Won deals", "Сопоставьте причины отказа и сроки ответа покупателей после отправки КП.", "Compare lost-deal reasons and buyer response times after proposals were sent."),
            stage("Оплаты", "Paid deals", "Сверьте выставленные счета с выпиской и проверьте просрочку по выигранным сделкам.", "Reconcile issued invoices with bank records and follow up on overdue won deals."),
        ],
        "metrics": [pair("Получено оплат", "Payment revenue")],
        "segments": [
            segment("inbound", "Входящие заявки", "Inbound", [100, 67, 38, 18, 15], [1350000, 13500]),
            segment("outbound", "Исходящие обращения", "Outbound", [82, 47, 24, 11, 9], [810000, 8100]),
            segment("referral", "Рекомендации", "Referrals", [58, 30, 16, 7, 6], [630000, 6300]),
        ],
    },
    "attribution": {
        "title": pair("Сквозная аналитика", "Marketing attribution"),
        "description": pair(
            "Демо сквозной аналитики от рекламного визита до оплаты. Сравните расходы, выручку и ROAS по каналам.",
            "Follow advertising visits through to payment and compare spend, paid revenue and ROAS by channel.",
        ),
        "intro": pair(
            "Проследите путь от рекламного визита до оплаты и сравните расходы, полученную выручку и ROAS по каналам.",
            "Follow an ad visit through to payment and compare advertising spend, received revenue and ROAS across channels.",
        ),
        "about": pair(
            "У каждого лида, сделки и оплаты в демо один рекламный канал. В реальном отчёте нужно связать идентификаторы визита и сделки с оплатой, а также зафиксировать модель атрибуции и окно конверсии. ROAS равен выручке от оплат, делённой на рекламные расходы.",
            "In this demo each lead, deal and payment is credited to one advertising channel. A live report needs to join visit and deal IDs to payments and document its attribution model and conversion window. ROAS divides paid revenue by advertising spend.",
        ),
        "blog": "skvoznaya-analitika-ot-reklamy-do-oplaty",
        "dimension": pair("Рекламный канал", "Advertising channel"),
        "stages": [
            stage("Визиты", "Visits", "Сверьте метки рекламных ссылок и убедитесь, что идентификатор визита передаётся в CRM.", "Audit campaign tags and confirm that visit IDs reach the CRM."),
            stage("Лиды", "Leads", "Разбейте визиты по посадочным страницам, проверьте формы и звонки с мобильных устройств.", "Break visits down by landing page and test forms and calls on mobile."),
            stage("Квалифицированные лиды", "Qualified leads", "Сопоставьте заявки с критериями квалификации и проверьте поисковые запросы по каналу.", "Review enquiries against qualification criteria and check actual search queries by channel."),
            stage("Выиграно", "Won deals", "Проверьте причины отказов и длительность обработки квалифицированных заявок.", "Review lost-deal reasons and lead handling time for qualified enquiries."),
            stage("Оплаты", "Paid deals", "Сверьте оплаты по сделкам и проверьте, учитываются ли платежи за пределами окна атрибуции.", "Reconcile deal payments and check how payments outside the attribution window are handled."),
        ],
        "metrics": [pair("Расходы на рекламу", "Ad spend"), pair("Выручка по оплатам", "Paid revenue")],
        "roas": True,
        "segments": [
            segment("search", "Поисковая реклама", "Paid search", [540, 45, 25, 10, 8], [96000, 960], [640000, 6400]),
            segment("social", "Реклама в соцсетях", "Paid social", [420, 30, 14, 6, 5], [54000, 540], [350000, 3500]),
            segment("partners", "Партнёрская реклама", "Partner ads", [240, 21, 9, 5, 5], [60000, 600], [450000, 4500]),
        ],
    },
    "ecommerce": {
        "title": pair("Воронка интернет-магазина", "Online store funnel"),
        "description": pair(
            "Демо воронки интернет-магазина от просмотра товара до оплаты. Сравните конверсию по устройствам и скачайте CSV.",
            "Explore an ecommerce funnel from product view to payment, compare conversion by device and download a CSV.",
        ),
        "intro": pair(
            "Сравните путь от карточки товара до покупки на разных устройствах. Проверьте отдельно добавление в корзину, оформление и оплату.",
            "Compare the path from a product page to purchase by device. Inspect cart additions, checkout starts and payments separately.",
        ),
        "about": pair(
            "В демо один покупатель попадает на каждый этап максимум один раз. Разрез определяется устройством первого просмотра. В рабочем отчёте полезно сверять события оформления с заказами и подтверждёнными платежами из магазина.",
            "A shopper is counted once per stage in the demo. The device segment comes from their first product view. For a live report, reconcile checkout events against store orders and confirmed payments.",
        ),
        "blog": "voronka-internet-magazina",
        "dimension": pair("Устройство", "Device"),
        "stages": [
            stage("Посмотрели товар", "Product viewers", "Проверьте, что события просмотра передают идентификатор товара и посетителя.", "Check that product-view events carry both product and visitor IDs."),
            stage("Добавления в корзину", "Added to cart", "Проверьте наличие популярных вариантов, видимость кнопки и стоимость доставки на карточке.", "Check availability of popular variants, add-to-cart visibility and delivery information on product pages."),
            stage("Начало оформления", "Started checkout", "Попробуйте перейти к оформлению как гость и проверьте, видна ли итоговая стоимость.", "Try checking out as a guest and check whether the final cost is visible."),
            stage("Оплатившие", "Paid shoppers", "Сопоставьте отказы с ошибками платёжных методов и полями формы по устройствам.", "Match drop-offs against payment errors and form fields by device."),
        ],
        "metrics": [pair("Выручка по оплатам", "Paid revenue")],
        "segments": [
            segment("mobile", "Смартфоны", "Mobile", [2200, 425, 190, 84], [504000, 5040]),
            segment("desktop", "Компьютеры", "Desktop", [1200, 245, 144, 82], [574000, 5740]),
            segment("tablet", "Планшеты", "Tablet", [200, 50, 26, 14], [98000, 980]),
        ],
    },
    "hiring": {
        "title": pair("Воронка подбора персонала", "Recruitment funnel"),
        "description": pair(
            "Интерактивная воронка найма от отклика до выхода сотрудника. Сравните конверсию по источникам кандидатов.",
            "Explore a hiring funnel from application to start date and compare conversion by candidate source.",
        ),
        "intro": pair(
            "Сравните источники откликов и найдите этап, на котором чаще всего выбывают кандидаты, от скрининга до выхода на работу.",
            "Compare application sources and find where candidates most often drop out between screening and their first day.",
        ),
        "about": pair(
            "Единица учёта в демо — кандидат на конкретную вакансию. Выход фиксируется по фактическому первому рабочему дню. При сравнении источников имеет смысл проверять схожесть вакансий и учитывать срок от отклика до выхода.",
            "The demo counts a candidate for a specific vacancy. A start means the candidate actually worked their first day. When comparing sources, use similar vacancies and allow for the time between application and start.",
        ),
        "blog": "voronka-podbora-personala",
        "dimension": pair("Источник кандидата", "Candidate source"),
        "stages": [
            stage("Отклики", "Applications", "Проверьте дубли по кандидату и вакансии и наличие источника отклика в карточке.", "Check for duplicate candidate–vacancy pairs and missing application source fields."),
            stage("Скрининг", "Screened", "Проверьте скорость обработки откликов и требования, которые отсекают больше всего кандидатов.", "Check application response times and which requirements screen out the most candidates."),
            stage("Собеседования", "Interviewed", "Посмотрите, сколько собеседований сорвалось из-за расписания и сколько отменили сами кандидаты.", "Compare interviews missed because of scheduling with those candidates cancelled."),
            stage("Офферы", "Offers", "Сопоставьте критерии интервьюеров и время между собеседованием и оффером.", "Compare interviewer criteria and the time between interviews and offers."),
            stage("Выходы", "Starts", "Разберите отказы от офферов, задержки согласования и срывы после принятия предложения.", "Review declined offers, approval delays and withdrawals after acceptance."),
        ],
        "metrics": [],
        "segments": [
            segment("boards", "Сайты вакансий", "Job boards", [100, 20, 9, 2, 1]),
            segment("careers", "Карьерный сайт", "Careers site", [90, 28, 13, 4, 3]),
            segment("referrals", "Рекомендации", "Referrals", [50, 24, 14, 6, 4]),
        ],
    },
    "marketplaces": {
        "title": pair("Воронка продаж на маркетплейсах", "Marketplace sales funnel"),
        "description": pair(
            "Демо воронки маркетплейсов от просмотра карточки до выкупа. Сравните площадки, конверсию и долю выкупа.",
            "Explore a marketplace funnel from listing views to completed purchases, and compare conversion across marketplaces.",
        ),
        "intro": pair(
            "Сравните площадки по переходам от просмотра карточки к корзине, заказу и выкупу. Отдельно посмотрите долю выкупленных заказов.",
            "Compare marketplaces from listing views through carts and orders to completed purchases. Inspect the share of orders shoppers completed.",
        ),
        "about": pair(
            "Демо использует согласованные этапы для трёх площадок. Выкуп — покупка, подтверждённая данными площадки. Для рабочего отчёта согласуйте определение просмотров и выкупов и дождитесь окончания окна возврата заказов, если метрика учитывает возвраты.",
            "The demo uses aligned stages across three marketplaces. A completed purchase is confirmed by the marketplace. For a live report, align the definitions of views and completed purchases and wait for the return window when the metric includes returns.",
        ),
        "blog": "voronka-prodazh-marketpleysov",
        "dimension": pair("Маркетплейс", "Marketplace"),
        "stages": [
            stage("Просмотры карточек", "Listing views", "Сверьте метод подсчёта просмотров в отчётах площадок.", "Check how each marketplace counts listing views."),
            stage("Добавления в корзину", "Cart additions", "Сравните наличие вариантов, цену и качество карточек по площадкам.", "Compare variant availability, pricing and listing quality on each marketplace."),
            stage("Заказы", "Orders", "Проверьте остатки в популярных регионах, сроки доставки и цену в корзине.", "Check regional stock, delivery estimates and cart prices."),
            stage("Выкупы", "Completed purchases", "Разберите отмены, отказы при получении и возвраты по SKU и складам.", "Review cancellations, collection refusals and returns by SKU and warehouse."),
        ],
        "metrics": [pair("Сумма выкупов", "Completed purchase value")],
        "segments": [
            segment("wb", "Wildberries", "Wildberries", [5200, 430, 170, 118], [413000, 4130]),
            segment("ozon", "Ozon", "Ozon", [3500, 270, 110, 88], [334400, 3344]),
            segment("market", "Яндекс Маркет", "Yandex Market", [1300, 100, 40, 34], [136000, 1360]),
        ],
    },
}


HUB = {
    "title": pair("Интерактивные воронки", "Interactive funnel dashboards"),
    "description": pair(
        "Пять интерактивных примеров воронок для бизнеса. Продажи, сквозная аналитика, интернет-магазин, найм и маркетплейсы.",
        "Five interactive funnel examples for sales, marketing attribution, ecommerce, recruitment and marketplaces.",
    ),
    "intro": pair(
        "Пять примеров того, как измерять конверсию по этапам, сравнивать сегменты и находить причины потерь.",
        "Five examples of measuring conversion by stage, comparing segments and investigating drop-offs.",
    ),
}


LABELS = {
    "catalog": pair("Все дашборды", "All dashboards"),
    "demo": pair("Демонстрационные данные", "Sample data"),
    "all": pair("Все сегменты", "All segments"),
    "article": pair("Читать статью", "Read the guide"),
    "articles": pair("Статьи по аналитике", "Analytics articles"),
    "service": pair("Аналитика продаж", "Sales analytics services"),
    "reporting": pair("Управленческая отчётность", "Management reporting"),
    "export": pair("Скачать шаблон CSV", "Download CSV template"),
    "export_help": pair(
        "В CSV войдут этапы и показатели выбранного сегмента.",
        "The CSV includes stages and metrics for the selected segment.",
    ),
    "conversion": pair("Итоговая конверсия", "Overall conversion"),
    "conversion_help": pair("Последний этап ÷ первый", "Final stage ÷ first stage"),
    "flow": pair("Этапы воронки", "Funnel stages"),
    "hint": pair("Длина полосы показывает долю от первого этапа. Выберите этап, чтобы посмотреть переход.", "Bar length represents the share of stage one. Select a stage to inspect its transition."),
    "dropoff": pair("Максимальная потеря · %", "Largest drop-off · %"),
    "selected": pair("Выбранный этап", "Selected stage"),
    "action": pair("Что проверить", "What to check"),
    "stage": pair("Этап", "Stage"),
    "count": pair("Количество", "Count"),
    "step": pair("От предыдущего", "From previous"),
    "overall": pair("От первого", "From first"),
    "lost": pair("Потеря", "Drop-off"),
    "table": pair("Таблица переходов", "Stage conversion table"),
    "compare": pair("Сравнение сегментов", "Segment comparison"),
    "roas": pair("ROAS", "ROAS"),
    "about": pair("Как читать отчёт", "How to read the report"),
    "dash_link": pair("Все воронки", "All funnels"),
    "skip": pair("К содержанию", "Skip to content"),
    "data_note": pair(
        "Все числа вымышлены. В шаблонах CSV сохраняются показатели текущего сегмента.",
        "All figures are synthetic. CSV templates contain the metrics for the active segment.",
    ),
}


def href(path, lang):
    return path + ("?lang=en" if lang == "en" else "")


def encode(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def number(value, lang):
    return f"{value:,}".replace(",", "\u00a0") if lang == "ru" else f"{value:,}"


def money(value, lang):
    return number(value, lang) + "\u00a0₽" if lang == "ru" else "$" + number(value, lang)


def rate(current, previous, lang):
    shown = f"{100 * current / previous:.1f}" if previous else "0.0"
    if lang == "ru":
        return shown.replace(".", ",") + "\u00a0%"
    return shown + "%"


def roas(spend, revenue, lang):
    shown = f"{revenue / spend:.2f}"
    return (shown.replace(".", ",") if lang == "ru" else shown) + "×"


def nav(lang, is_hub):
    labels = {key: label[lang] for key, label in LABELS.items()}
    trail = f'<a href="{href("/dashboards/", lang)}">{labels["catalog"]}</a>'
    if not is_hub:
        trail += f'<a href="{href(ROUTE, lang)}">{labels["dash_link"]}</a>'
    return f"""  <div class="container header-inner" data-page-locale="{lang}" lang="{lang}">
    <a class="skip" href="#main">{labels["skip"]}</a>
    <a href="{href("/", lang)}" class="brand"><span class="brand-icon" aria-hidden="true"><i></i><i></i><i></i><i></i></span>AnalyticsBuild</a>
    <nav aria-label="{labels["catalog"]}">{trail}</nav>
  </div>"""


def footer(lang):
    labels = {key: label[lang] for key, label in LABELS.items()}
    return f"""<div class="container site-footer" data-page-locale="{lang}" lang="{lang}">
  <a href="{href("/blog/", lang)}">{labels["articles"]}</a>
  <a href="{href("/sales-analytics/", lang)}">{labels["service"]}</a>
  <a href="{href("/management-reporting/", lang)}">{labels["reporting"]}</a>
</div>"""


def hub(lang):
    labels = {key: label[lang] for key, label in LABELS.items()}
    cards = []
    for slug, page in PAGES.items():
        stages = " <span aria-hidden=\"true\">→</span> ".join(escape(page["stages"][index]["name"][lang]) for index in (0, -1))
        cards.append(f"""    <li class="hub-card">
      <p class="card-stages">{stages}</p>
      <h2><a href="{href(ROUTE + slug + "/", lang)}">{escape(page["title"][lang])}<span aria-hidden="true">↗</span></a></h2>
      <p>{escape(page["intro"][lang])}</p>
      <a class="card-guide" href="{href("/blog/" + page["blog"] + "/", lang)}">{labels["article"]}</a>
    </li>""")
    cards = "\n".join(cards)
    return f"""  <section class="page-intro hub-intro">
    <h1>{HUB["title"][lang]}</h1>
    <p>{HUB["intro"][lang]}</p>
    <p class="data-note">{labels["data_note"]}</p>
  </section>
  <ul class="hub-grid">
{cards}
  </ul>"""


def column_headers(labels, keys):
    return "".join(f'<th scope="col">{labels[key]}</th>' for key in keys)


def dashboard(page, lang):
    label = {key: copy[lang] for key, copy in LABELS.items()}
    stages = [stage["name"][lang] for stage in page["stages"]]
    parts = page["segments"]
    totals = [sum(values) for values in zip(*(part["counts"] for part in parts), strict=True)]
    notes = [stage["action"][lang] for stage in page["stages"]]
    default_stage = min(range(1, len(stages)), key=lambda index: totals[index] / totals[index - 1])
    default_lost = rate(totals[default_stage - 1] - totals[default_stage], totals[default_stage - 1], lang)
    options = "".join(f'<option value="{part["key"]}">{escape(part["name"][lang])}</option>' for part in parts)
    stage_buttons = []
    stage_rows = []
    for index, (name, raw_count) in enumerate(zip(stages, totals, strict=True)):
        previous = totals[index - 1] if index else None
        count = number(raw_count, lang)
        overall = rate(raw_count, totals[0], lang)
        step = rate(raw_count, previous, lang) if previous is not None else "—"
        lost = number(previous - raw_count, lang) if previous is not None else "—"
        pressed = str(index == default_stage).lower()
        stage_buttons.append(f"""        <li>
          <button type="button" class="stage-button" data-stage="{index}" aria-pressed="{pressed}" disabled>
            <span class="stage-name">{escape(name)}</span><span class="chart-value"><b data-stage-count>{count}</b> <span data-stage-rate>{overall}</span></span>
            <span class="track" aria-hidden="true"><span class="bar" style="--value: {100 * raw_count / totals[0]:.4f}%"></span></span>
          </button>
        </li>""")
        stage_rows.append(f"""        <tr data-stage-row><th scope="row">{escape(name)}</th><td>{count}</td><td>{step}</td><td>{overall}</td><td>{lost}</td></tr>""")

    comparison_rows = []
    metric_headers = "".join(f'<th scope="col">{escape(metric[lang])}</th>' for metric in page["metrics"])
    if page.get("roas"):
        metric_headers += f'<th scope="col">{label["roas"]}</th>'
    for part in parts:
        amounts = [amount[1 if lang == "en" else 0] for amount in part["amounts"]]
        financial = "".join(f'<td>{money(amount, lang)}</td>' for amount in amounts)
        if page.get("roas"):
            financial += f'<td>{roas(*amounts, lang)}</td>'
        metric = rate(part["counts"][-1], part["counts"][0], lang)
        comparison_rows.append(f"""        <tr data-segment-row="{part["key"]}"><th scope="row">{escape(part["name"][lang])}</th><td>{number(part["counts"][0], lang)}</td><td>{number(part["counts"][-1], lang)}</td><td>{metric}</td>{financial}</tr>""")

    stage_buttons = "\n".join(stage_buttons)
    stage_rows = "\n".join(stage_rows)
    comparison_rows = "\n".join(comparison_rows)
    source_help = ""
    if "source_help" in page:
        heading, points = page["source_help"][lang]
        items = "".join(f"<li>{escape(point)}</li>" for point in points)
        source_help = f"<h3>{escape(heading)}</h3><ul>{items}</ul>"
    return f"""  <section class="page-intro">
    <p class="eyebrow"><span></span>{label["demo"]}</p>
    <h1>{escape(page["title"][lang])}</h1>
    <p>{escape(page["intro"][lang])}</p>
  </section>

  <div class="toolbar" data-toolbar hidden>
    <div class="segment-filter">
      <label for="{lang}-segment">{escape(page["dimension"][lang])}</label>
      <select id="{lang}-segment" data-segment>
        <option value="all">{label["all"]}</option>{options}
      </select>
    </div>
    <div class="export">
      <button type="button" data-export aria-describedby="{lang}-csv-help"><span aria-hidden="true">↓</span> {label["export"]}</button>
      <span id="{lang}-csv-help" class="visually-hidden">{label["export_help"]}</span>
    </div>
  </div>

  <dl class="kpis" aria-live="polite">
    <div><dt>{escape(stages[0])}</dt><dd data-kpi="start">{number(totals[0], lang)}</dd></div>
    <div><dt>{escape(stages[-1])}</dt><dd data-kpi="end">{number(totals[-1], lang)}</dd></div>
    <div class="conversion"><dt>{label["conversion"]}</dt><dd data-kpi="conversion">{rate(totals[-1], totals[0], lang)}</dd><dd class="kpi-note">{label["conversion_help"]}</dd></div>
  </dl>

  <div class="chart-grid">
    <section class="panel chart" aria-labelledby="{lang}-chart">
      <h2 id="{lang}-chart">{label["flow"]}</h2>
      <p class="panel-description">{label["hint"]}</p>
      <ol class="stages">
{stage_buttons}
      </ol>
    </section>
    <section class="diagnostic panel" aria-labelledby="{lang}-diagnostic">
      <h2 id="{lang}-diagnostic">{label["selected"]}</h2>
      <div aria-live="polite">
        <p class="transition" data-transition>{escape(stages[default_stage - 1])} → {escape(stages[default_stage])}</p>
        <dl class="transition-metrics">
          <div><dt>{label["step"]}</dt><dd data-transition-rate>{rate(totals[default_stage], totals[default_stage - 1], lang)}</dd></div>
          <div><dt>{label["lost"]}</dt><dd data-transition-lost>{number(totals[default_stage - 1] - totals[default_stage], lang)} · {default_lost}</dd></div>
        </dl>
        <h3>{label["action"]}</h3>
        <p data-action-note>{escape(notes[default_stage])}</p>
        <p class="bottleneck">{label["dropoff"]}<br><strong data-bottleneck>{escape(stages[default_stage - 1])} → {escape(stages[default_stage])} · {default_lost}</strong></p>
      </div>
    </section>
  </div>

  <section class="panel tables">
    <h2 id="{lang}-stage-table">{label["table"]}</h2>
    <div class="table-scroll" tabindex="0" role="region" aria-labelledby="{lang}-stage-table">
      <table aria-labelledby="{lang}-stage-table">
        <thead><tr>{column_headers(label, ("stage", "count", "step", "overall", "lost"))}</tr></thead>
        <tbody>
{stage_rows}
        </tbody>
      </table>
    </div>
    <h2 id="{lang}-comparison-table">{label["compare"]}</h2>
    <div class="table-scroll" tabindex="0" role="region" aria-labelledby="{lang}-comparison-table">
      <table aria-labelledby="{lang}-comparison-table">
        <thead><tr><th scope="col">{escape(page["dimension"][lang])}</th><th scope="col">{escape(stages[0])}</th><th scope="col">{escape(stages[-1])}</th><th scope="col">{label["conversion"]}</th>{metric_headers}</tr></thead>
        <tbody>
{comparison_rows}
        </tbody>
      </table>
    </div>
  </section>
  <section class="about">
    <h2>{label["about"]}</h2>
    <p>{escape(page["about"][lang])} {label["data_note"]}</p>
    {source_help}
    <a href="{href("/blog/" + page["blog"] + "/", lang)}">{label["article"]} <span aria-hidden="true">↗</span></a>
  </section>"""


def document(slug, page):
    is_hub = slug == ""
    canonical = URL + (ROUTE if is_hub else ROUTE + slug + "/")
    seo = {
        lang: {"title": page["title"][lang] + " | AnalyticsBuild", "description": page["description"][lang]}
        for lang in ("ru", "en")
    }
    if "seo_en_title" in page:
        seo["en"]["title"] = page["seo_en_title"] + " | AnalyticsBuild"
    body = "\n".join(
        f'<div data-page-locale="{lang}" lang="{lang}">\n{hub(lang) if is_hub else dashboard(page, lang)}\n</div>'
        for lang in ("ru", "en")
    )
    header = "\n".join(nav(lang, is_hub) for lang in ("ru", "en"))
    footer_html = "\n".join(footer(lang) for lang in ("ru", "en"))
    data = ""
    if not is_hub:
        model = {key: page[key] for key in ("title", "dimension", "stages", "segments", "metrics")}
        model.update({"slug": slug, "labels": LABELS, "roas": page.get("roas", False)})
        data = f'<script type="application/json" id="funnel-data">{encode(model)}</script>\n<script src="/dashboards/funnels/funnel.js" defer></script>\n'
    title = escape(seo["ru"]["title"])
    description = escape(seo["ru"]["description"])
    return f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#f4f7fb">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="ru" href="{canonical}">
  <link rel="alternate" hreflang="en" href="{canonical}?lang=en">
  <link rel="alternate" hreflang="x-default" href="{canonical}?lang=en">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="AnalyticsBuild">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="ru_RU">
  <meta property="og:image" content="{URL}/og-image.png">
  <script type="application/json" id="seo-i18n">{encode(seo)}</script>
  <script src="/dashboards/_shared/geo-locale.js?v=4"></script>
  <link rel="stylesheet" href="/dashboards/funnels/funnel.css">
</head>
<body>
<header class="site-header">
{header}
</header>
<main class="container" id="main" tabindex="-1">
{body}
</main>
<footer>
{footer_html}
</footer>
{data}</body>
</html>
"""


def main():
    for slug, page in {"": HUB, **PAGES}.items():
        destination = ROOT / slug / "index.html"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(document(slug, page), encoding="utf-8")


if __name__ == "__main__":
    main()
