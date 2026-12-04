"""Russian and English articles for the industry funnel dashboards."""

FUNNEL_INDUSTRY_POSTS = [
    {
        'slug': 'voronka-internet-magazina',
        'date': '2026-12-04',
        'date_ru': '4 декабря 2026',
        'read': '3 минуты',
        'tag': 'Интернет-магазины',
        'title': 'Воронка интернет-магазина от просмотра товара до оплаты',
        'desc': 'Как собрать воронку интернет-магазина, посчитать конверсию корзины и оформления заказа и найти шаг, на котором уходят покупатели.',
        'lead': 'Покупатели добавляют товары в корзину, а оплаченных заказов меньше, чем ожидалось. Чтобы понять, где искать причину, проследите путь от карточки товара до подтверждённой оплаты и посчитайте конверсию каждого перехода.',
        'service': ('/sales-analytics/', 'Аналитика продаж', 'Свяжем события сайта с заказами и платежами. В дашборде будут видны конверсии по устройствам и каналам, а также этапы, на которых покупатели чаще прерывают оформление.'),
        'body': '''
<h2>Какие события включить в воронку</h2>
<p>Для первого отчёта достаточно четырёх этапов. Покупатель открыл карточку товара, добавил товар в корзину, начал оформление и оплатил заказ. Начало оформления фиксируйте при открытии первого шага с данными покупателя или доставки. Подтверждение оплаты берите из системы заказов или платёжного сервиса. Страница благодарности может открыться повторно, поэтому итоговую оплату сверяйте по ID заказа.</p>
<p>Для воронки сайта удобно считать сессии, в которых этапы шли в нужном порядке. Если человек открыл пять карточек или несколько раз нажал кнопку корзины, его сессия попадёт в каждый этап один раз. Для покупок, которые часто занимают несколько визитов, можно считать покупателей с устойчивым идентификатором и задать окно от первого просмотра до оплаты. Укажите единицу подсчёта и длину окна в отчёте, чтобы их было видно при сравнении недель.</p>

<h2>Как посчитать конверсию корзины и оплаты</h2>
<p>В демо единица подсчёта — покупатель. Карточки посмотрели 3 600 человек, товар добавили в корзину 720, к оформлению перешли 360, оплатили 180. Каждая следующая группа входит в предыдущую. Конверсия из корзины в оформление равна 360 ÷ 720 × 100% = 50%. От оформления до оплаты дошла половина начавших, 180 ÷ 360 = 50%. Итоговая конверсия от просмотра товара до оплаты составляет 180 ÷ 3 600 × 100% = 5%.</p>
<p>При одинаковой конверсии двух последних переходов потери в количестве отличаются. Между корзиной и оформлением выбыло 360 покупателей, после начала оформления ещё 180. Покажите в отчёте, сколько покупателей дошло до каждого шага и какая доля перешла дальше.</p>

<h2>Где искать причину потерь</h2>
<p>Если конверсия корзины в оформление просела на мобильных устройствах, проверьте, видно ли стоимость доставки и кнопку продолжения, когда корзина длинная. Если снизилась доля оплат после начала оформления, сопоставьте последние события в этих сессиях с выбранным способом оплаты и кодами ошибок платёжного сервиса. При падении после просмотра товара начните с наличия товара, вариантов размера и кнопки добавления в корзину.</p>
<p>Выведите в отчёт период, устройство, источник трафика, категорию первого просмотренного товара и число сессий на каждом шаге. Для проверки оформления добавьте выбранный способ доставки или оплаты к переходам, где покупатель уже сделал этот выбор. Сравнивайте сегменты по конверсии одного перехода и показывайте размер группы рядом с процентом. Так видно, затронула ли проблема большинство покупателей или несколько сессий с редким способом оплаты.</p>
<p>Откройте <a href="/dashboards/funnels/ecommerce/">демо воронки интернет-магазина</a>, чтобы проследить путь от карточки до оплаты на условных данных.</p>
''',
        'en': {
            'title': 'E-commerce conversion funnel from product view to payment',
            'desc': 'Build a four-step e-commerce funnel, calculate cart and checkout conversion, and pinpoint where shoppers leave before paying.',
            'lead': 'Shoppers add products to their carts, but fewer orders get paid than you expected. To see where to investigate, follow the journey from a product page to confirmed payment and measure conversion at each step.',
            'tag': 'E-commerce',
            'read': '3 min',
            'service': ('/sales-analytics/?lang=en', 'Sales analytics', 'We connect website events, orders, and payments in a dashboard that shows conversion by device and channel and identifies where shoppers leave checkout.'),
            'body': '''
<h2>Which events belong in an e-commerce funnel?</h2>
<p>Start with four stages. A shopper views a product page, adds a product to the cart, starts checkout, and pays for the order. Record a checkout start when the first step for contact or delivery details opens. Use your order management system or payment processor to confirm payment. Shoppers can reopen the thank-you page, so reconcile successful payments using order IDs.</p>
<p>For a website funnel, count sessions in which the events occurred in the expected order. A shopper who opens five product pages or clicks the add-to-cart button more than once counts once per stage in that session. If purchases often span multiple visits, use a stable shopper ID and set an observation window from first product view to payment. Show the counting unit and the window in the report so week-to-week comparisons stay consistent.</p>

<h2>Calculate cart and checkout conversion</h2>
<p>The demo counts individual shoppers. In this synthetic example, 3,600 shoppers viewed a product, 720 added one to their cart, 360 started checkout, and 180 paid. Every stage is a subset of the preceding stage. Cart-to-checkout conversion is 360 ÷ 720 × 100% = 50%. Half of the shoppers who started checkout paid, since 180 ÷ 360 = 50%. Overall conversion from product view to payment is 180 ÷ 3,600 × 100% = 5%.</p>
<p>The last two transitions have the same conversion rate. Between cart and checkout, 360 shoppers dropped out. Another 180 dropped out after checkout started. Show both the number of shoppers who reached each stage and the share who moved on.</p>

<h2>Use segments to find what went wrong</h2>
<p>If cart-to-checkout conversion falls on mobile, check whether shoppers can see the shipping cost and the button for continuing when their cart is long. If fewer checkout sessions lead to a payment, compare their last recorded events with payment methods and processor error codes. If shoppers are dropping out after viewing a product, look at item availability, size options, and the add-to-cart button.</p>
<p>Include the reporting period, device, traffic source, first product category viewed, and session count at each stage. Break down checkout transitions by delivery or payment method once the shopper has made that choice. Compare the same transition across segments and display the group size alongside each percentage. That makes it easier to tell whether a problem affects many shoppers or only a handful of sessions with a rarely used payment method.</p>
<p>Open the <a href="/dashboards/funnels/ecommerce/?lang=en">e-commerce funnel demo</a> to follow the path from product view to payment in the synthetic data.</p>
''',
        },
    },
    {
        'slug': 'voronka-podbora-personala',
        'date': '2026-12-04',
        'date_ru': '4 декабря 2026',
        'read': '3 минуты',
        'tag': 'Подбор персонала',
        'title': 'Воронка подбора персонала от отклика до выхода на работу',
        'desc': 'Какие этапы считать в воронке найма, как измерять конверсию откликов в выходы и где искать задержки по вакансиям и источникам.',
        'lead': 'На вакансию пришло много откликов, а дата выхода сотрудника всё ещё неизвестна. Воронка подбора помогает выяснить, на каком этапе кандидаты отказываются, а где решение задерживается внутри компании.',
        'service': ('/management-reporting/', 'Управленческая отчётность', 'Соберём отклики, историю этапов и выходы на работу в отчёт для рекрутера и руководителя. В нём будут видны сроки и конверсии по вакансиям и источникам.'),
        'body': '''
<h2>Какие этапы и даты фиксировать при найме</h2>
<p>Начните с пяти событий. Кандидат откликнулся, прошёл первичный отбор, побывал на интервью, получил оффер и вышел на работу. Назначенная встреча и состоявшееся интервью имеют разные статусы. Для выхода используйте подтверждённую дату первого рабочего дня. Если между интервью и выходом часто теряются кандидаты, добавьте дату принятия оффера. По ней можно увидеть, как часто кандидат соглашается и затем меняет решение.</p>
<p>Единицей подсчёта сделайте заявку кандидата на конкретную вакансию. Повторные отклики одного человека на ту же вакансию объединяйте по оговорённому правилу. По каждой заявке сохраняйте источник, дату отклика, даты переходов, текущий статус и причину закрытия. Для оценки времени ожидания пригодятся также ответственный рекрутер и нанимающий руководитель.</p>

<h2>Как посчитать конверсию откликов в выходы</h2>
<p>В условном примере на 240 откликов пришлось 72 кандидата, прошедших первичный отбор, 36 состоявшихся интервью, 12 офферов и 8 выходов. Количества относятся к одним и тем же заявкам на всех этапах. Конверсия из интервью в оффер равна 12 ÷ 36 × 100% ≈ 33,3%. Доля выходов среди получивших оффер составляет 8 ÷ 12 × 100% ≈ 66,7%, а среди всех откликов 8 ÷ 240 × 100% ≈ 3,3%.</p>
<p>Формируйте группы по дате поступления отклика. Если кандидат откликнулся в ноябре и вышел в декабре, его выход относится к ноябрьской группе. Сравнивайте группы, которым дали одинаковое время пройти этапы. Для откликов текущей недели покажите отдельно заявки в работе и срок ожидания ответа, чтобы отличить незакрытые решения от отказов.</p>

<h2>Как выбрать, что исправить в подборе</h2>
<p>При низкой доле первичного отбора у одного источника откройте причины отказов по одинаковым вакансиям. Так можно проверить, понятны ли требования в объявлении и приводит ли площадка кандидатов с нужным опытом. Если между первичным отбором и интервью накопились заявки, посмотрите медианное время ожидания и число кандидатов без назначенной встречи. Руководитель сможет выделить дополнительные слоты исходя из очереди по своей вакансии.</p>
<p>В отчёт добавьте фильтры по вакансии, источнику, рекрутеру и периоду отклика. Рядом с процентами показывайте число заявок и медианное время до следующего этапа среди заявок, которые его достигли. Для активных заявок выведите возраст на текущем этапе. На встрече по подбору можно сверить задержки с запланированными интервью и принять решение по конкретным кандидатам.</p>
<p>Посмотрите <a href="/dashboards/funnels/hiring/">демо воронки подбора персонала</a> с условными откликами, интервью, офферами и выходами.</p>
''',
        'en': {
            'title': 'Recruitment funnel from application to first day',
            'desc': 'Set up a hiring funnel, calculate application-to-start conversion, and find delays by role and candidate source.',
            'lead': 'A job opening draws plenty of applications, but you still have no start date. A recruitment funnel shows where candidates drop out and where they are waiting on your team to make a decision.',
            'tag': 'Recruitment',
            'read': '3 min',
            'service': ('/management-reporting/?lang=en', 'Management reporting', 'We bring applications, stage history, and confirmed starts into a shared report for recruiters and hiring managers, with conversion and time to progress by role and source.'),
            'body': '''
<h2>Define the stages and capture the dates</h2>
<p>Start with five milestones. A candidate applies, passes initial screening, attends an interview, receives an offer, and starts work. Track an interview booking and a completed interview as distinct statuses. Use the confirmed first day of work for a start. If you often lose candidates between interviews and starts, record offer acceptance as well. You can then see how often candidates accept an offer and later withdraw.</p>
<p>Count applications by candidate and role. Decide when repeat applications from the same person for the same role should be merged. For each application, keep the source, application date, stage dates, current status, and closure reason. Record the recruiter and hiring manager so the team can follow up when an application has been waiting for a decision.</p>

<h2>Calculate application-to-start conversion</h2>
<p>In a synthetic example, 240 applications led to 72 candidates passing initial screening, 36 completed interviews, 12 offers, and eight starts. Each stage tracks the same set of applications as it narrows. Interview-to-offer conversion is 12 ÷ 36 × 100% ≈ 33.3%. The share of candidates with an offer who started work is 8 ÷ 12 × 100% ≈ 66.7%, and application-to-start conversion is 8 ÷ 240 × 100% ≈ 3.3%.</p>
<p>Group applications by when they arrived. If someone applies in November and starts in December, count that start with the November applications. Give each group the same amount of time to reach later stages before comparing conversion. For applications received this week, show open applications and how long they have been waiting. This distinguishes pending decisions from closed cases.</p>

<h2>Use the funnel to decide what to fix</h2>
<p>If few applicants from one source pass screening, compare rejection reasons for the same roles. Check whether the job ad states the requirements clearly and whether the source reaches candidates with the right experience. If applications are piling up between screening and interviews, look at the median wait and how many candidates have yet to book a meeting. The hiring manager can use the queue for their role to decide how many interview slots to add.</p>
<p>Add filters for role, source, recruiter, and application period. Show volume alongside conversion and the median time to reach the next stage among candidates who made it there. For open applications, show time spent in the current stage. During a hiring review, use the wait times and upcoming interviews to decide which candidates need a follow-up.</p>
<p>Explore the <a href="/dashboards/funnels/hiring/?lang=en">recruitment funnel demo</a> with synthetic applications, interviews, offers, and starts.</p>
''',
        },
    },
    {
        'slug': 'voronka-prodazh-marketpleysov',
        'date': '2026-12-04',
        'date_ru': '4 декабря 2026',
        'read': '3 минуты',
        'tag': 'Маркетплейсы',
        'title': 'Воронка продаж на маркетплейсе от просмотра карточки до выкупа',
        'desc': 'Как читать воронку продаж на маркетплейсе, считать переходы от просмотров карточки до выкупов и находить товары с низкой конверсией.',
        'lead': 'У товара могут расти просмотры и заказы, а выкупы оставаться на прежнем уровне. По воронке видно, как часто покупатели заказывают товар после просмотра карточки и какая доля заказов заканчивается выкупом.',
        'service': ('/sales-analytics/', 'Аналитика продаж', 'Соберём в одном отчёте данные о карточках, заказах и выкупах. Сможете сравнивать товары и площадки по согласованным показателям и отслеживать причины отказов.'),
        'body': '''
<h2>Что считать на каждом этапе</h2>
<p>Соберите четыре показателя по артикулу. Возьмите просмотры карточки, добавления в корзину, заказы и выкупы. Просмотры карточки начинаются после перехода из выдачи, рекламы или каталога. Выкуп фиксируется, когда покупатель получил и оплатил товар по правилам площадки. Если товар вернули после получения, такой возврат полезно показывать отдельным показателем с датой и причиной.</p>
<p>Проверьте, как отчёт считает покупателей, действия и единицы товара. Один заказ может включать несколько единиц, а покупатель может открыть карточку несколько раз. Для доли выкупа берите выкупленные и заказанные единицы из одной группы заказов по артикулу. Сопоставляйте группы с одинаковым сроком наблюдения за доставкой, чтобы заказы в пути успели получить конечный статус.</p>

<h2>Как посчитать конверсии и долю выкупа</h2>
<p>В условном примере на 10 000 просмотров карточки приходится 800 добавлений в корзину, 320 заказов и 240 выкупов. Для простоты в каждом заказе одна единица товара, а выкупы относятся к этим заказам. Добавления в корзину на 100 просмотров составляют 800 ÷ 10 000 × 100% = 8%. Доля выкупа среди заказов равна 240 ÷ 320 × 100% = 75%. При одинаковых условиях учёта сравнивайте эти показатели между периодами или товарами.</p>
<p>Если кабинет отдаёт только агрегаты за период, первые переходы будут отношениями числа действий. По ним нельзя проследить отдельных покупателей, и покупки могут начаться в одном периоде, а завершиться в другом. Для выкупов сопоставляйте статусы с заказами исходной группы, если выгрузка даёт такую детализацию. Когда доступны только суммы за календарный период, подпишите правило расчёта рядом с показателем.</p>

<h2>Какие разрезы помогут найти причину</h2>
<p>Выведите площадку, артикул, категорию, вариант товара, регион доставки и период заказа. Добавьте числитель и знаменатель доли выкупа. Если в выгрузке есть детализация, сравните причины отмен и отказов по вариантам товара. Например, падение доли выкупа у одного размера при стабильной доле добавлений в корзину подсказывает, где проверить таблицу размеров и отзывы о посадке.</p>
<p>Если падают добавления в корзину на 100 просмотров, начните с карточки и условий покупки. Проверьте основное фото, цену, наличие вариантов и обещанную дату доставки. Сравнивайте товары внутри одной категории и учитывайте акции в выбранном периоде. Так легче выбрать, какую карточку обновить первой, а по какому товару посмотреть историю доставки и отказов.</p>
<p>В <a href="/dashboards/funnels/marketplaces/">демо воронки продаж на маркетплейсе</a> можно проследить переходы от карточки до выкупа на условных данных.</p>
''',
        'en': {
            'title': 'Marketplace sales funnel from product view to completed sale',
            'desc': 'Read a marketplace sales funnel, calculate add-to-cart and order completion rates, and investigate low conversion by SKU.',
            'lead': 'A product can get more listing views and orders while completed sales stay flat. The funnel helps you see whether shoppers rarely order the item or tend to cancel or decline it after placing an order.',
            'tag': 'Marketplaces',
            'read': '3 min',
            'service': ('/sales-analytics/?lang=en', 'Sales analytics', 'We combine listing activity, orders, and completed sales in a report with consistent metrics across products and marketplaces and a view of why orders fall through.'),
            'body': '''
<h2>Define the four stages for each SKU</h2>
<p>Track product page views, adds to cart, orders, and completed sales. A product page view happens when someone opens the listing from search, an ad, or the catalog. Count a sale as complete when the buyer has received and paid for the item under the marketplace’s reporting rules. If a buyer returns the item after accepting delivery, track the return separately with its date and reason.</p>
<p>Check whether the available report counts people, events, orders, or units. A single order can contain several units, and a shopper can visit the same listing several times. For the order completion rate, divide completed units by ordered units from the same group of orders for the SKU. Use an equal follow-up window for each group so that units in transit have time to reach a final status.</p>

<h2>Calculate activity rates and order completion</h2>
<p>In this synthetic example, 10,000 product page views generated 800 adds to cart, 320 orders, and 240 completed sales. Assume each order contains one unit, and the completions belong to those orders. Adds to cart per 100 views are 800 ÷ 10,000 × 100% = 8%. The order completion rate is 240 ÷ 320 × 100% = 75%. Apply the same definitions when you compare products or reporting periods.</p>
<p>If the marketplace dashboard provides only period totals, the early-stage rates are ratios of activity counts. These totals do not follow individual shoppers, and a purchase may start in one period and finish in another. For order completion, match final statuses back to the original group of orders when the export has that level of detail. If all you have are calendar-period totals, label the calculation beside the reported rate.</p>

<h2>Break down the numbers to find the cause</h2>
<p>Show marketplace, SKU, category, variant, delivery region, and order period. Include the number of completed and ordered units alongside the completion rate. If the export includes reasons for cancellations or refused deliveries, compare them across variants. For instance, if completion falls for one size while adds to cart remain steady, check that size’s measurements and reviews about fit.</p>
<p>If adds to cart per 100 views fall, start with the listing and purchase terms. Check the main image, price, available variants, and estimated delivery date. Compare products within the same category and account for promotions during the reporting period. This can help you choose which listing to update first and which product warrants a closer look at delivery history and refusals.</p>
<p>Open the <a href="/dashboards/funnels/marketplaces/?lang=en">marketplace sales funnel demo</a> to follow the synthetic example from product view to completed sale.</p>
''',
        },
    },
]
