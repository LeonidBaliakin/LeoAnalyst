"""Russian and English posts about the AnalyticsBuild sales and attribution funnels."""

FUNNEL_SALES_POSTS = [
    {
        'slug': 'analiz-voronki-prodazh',
        'date': '2026-12-04',
        'date_ru': '4 декабря 2026',
        'modified': '2026-12-16',
        'read': '4 минуты',
        'tag': 'Аналитика продаж',
        'title': 'Анализ воронки продаж: как найти этап, на котором теряются клиенты',
        'desc': 'Как посчитать конверсию этапов B2B-продаж по данным CRM, отделить потери от открытых сделок и проверить, где продажи проседают.',
        'lead': 'Руководителю отдела продаж нужна воронка, которая отвечает на два вопроса. На каком переходе сделки чаще всего останавливаются и какие карточки CRM помогут понять причину?',
        'service': (
            '/sales-analytics/',
            'Аналитика продаж',
            'Соберём воронку из CRM и оплат, добавим сравнение по каналам, продуктам и менеджерам и покажем сделки за каждой цифрой.',
        ),
        'body': '''
<h2>Возьмите сделки, которые начали путь в одном периоде</h2>
<p>Для B2B-воронки выберите одну единицу учёта. В этом примере это уникальная сделка, заведённая в CRM при регистрации лида. Повторную заявку по той же покупке привяжите к существующей карточке. Если компания обсуждает отдельный заказ, у него будет свой идентификатор сделки.</p>
<p>Возьмите сделки, созданные за один месяц, и дайте каждой одинаковое время на прохождение воронки. Например, посчитайте события за первые 60 дней с даты создания сделки, если это подходит вашему циклу продаж. Сравнивайте месяцы после того, как у каждой сделки в обеих группах прошло 60 дней. Так ноябрьские сделки получат столько же времени, сколько октябрьские.</p>

<h2>Посчитайте переходы по истории CRM</h2>
<p>Правила должны опираться на наблюдаемые события. Встреча состоялась, коммерческое предложение отправлено, сделка выиграна по правилам отдела, по заказу поступил первый платёж. Если карточки переходят через этапы без записи события, покажите такие случаи отдельно и проверьте историю. По текущему статусу карточки уже нельзя восстановить дату каждого перехода.</p>
<p>Возьмём учебные данные из <a href="/dashboards/funnels/sales/">демо воронки продаж</a>. Из 240 лидов до встречи дошли 144 сделки, предложение получили 78, выиграны 36, первый платёж поступил по 30 сделкам.</p>
<ul>
 <li>Из лида во встречу — 144 из 240, или 60%.</li>
 <li>Из встречи в предложение — 78 из 144, или 54,2%.</li>
 <li>Из предложения в выигранную сделку — 36 из 78, или 46,2%.</li>
 <li>Из выигранной сделки в оплату — 30 из 36, или 83,3%. От первого этапа до оплаты — 30 из 240, или 12,5%.</li>
</ul>
<p>Самая низкая конверсия в примере у предложений, а самый большой разрыв в штуках возникает перед встречей, где до следующего этапа не дошли 96 сделок. Чтобы выбрать участок для работы, посмотрите также на сумму сделок и на то, какая часть ещё открыта. Разница между этапами показывает, сколько сделок не продвинулось за выбранный срок. Из них только сделки с зафиксированным отказом можно считать проигранными.</p>
<p>Чтобы повторить расчёт по источнику, выберите в демо «Входящие заявки». Из 38 сделок с КП выиграны 18. Конверсия из предложения в выигрыш равна 18 ÷ 38 × 100% = <strong>47,4%</strong>. До оплаты дошли 15 из 18 выигранных сделок, или <strong>83,3%</strong>. Кнопка «Скачать шаблон CSV» выгрузит числа по выбранному источнику.</p>

<h2>Откройте список сделок за проблемным переходом</h2>
<p>По 42 предложениям без выигрыша проверьте статус, дату отправки, последнюю активность, следующий шаг и причину закрытия. Если менеджер указал, что клиент выбрал другого поставщика, уточните, какие условия обсуждались. Если предложение ещё согласуют, сравните его возраст с типичным сроком согласования похожих сделок.</p>
<p>Сравните конверсию по каналу привлечения, продукту и менеджеру. Отображайте число сделок рядом с процентом. Два выигрыша из трёх дают ту же долю, что 40 из 60, но исход одной сделки сильнее меняет показатель в маленькой группе. Для сравнения менеджеров отдельно посмотрите, какие продукты и входящие заявки были у каждого.</p>
<p>В выгрузке пригодятся ID сделки, дата создания, даты переходов, источник, продукт, менеджер, сумма, текущий статус, причина отказа, дата и сумма первой оплаты. Если оплата приходит из учётной системы, свяжите её с CRM по идентификатору заказа или счёта и проверьте несколько карточек вручную.</p>

<h2>Проверьте изменение на следующей группе сделок</h2>
<p>Допустим, в карточках открытых предложений часто отсутствует согласованная дата следующего контакта. Начните фиксировать её при отправке предложения. Для следующей группы с таким же окном наблюдения сравните долю выигранных среди отправленных предложений, время до решения и число сделок в каждой группе. Так руководитель увидит, изменился ли нужный переход и стоит ли закреплять новый порядок.</p>
''',
        'en': {
            'title': 'How to find where customers drop off in a B2B sales funnel',
            'desc': 'Calculate B2B sales stage conversions from CRM data, distinguish lost deals from open opportunities, and investigate where deals stall.',
            'lead': 'A sales funnel should help a B2B sales leader answer two questions. Where do deals tend to stall, and which CRM records can explain why?',
            'tag': 'Sales analytics',
            'read': '4 min',
            'service': (
                '/sales-analytics/?lang=en',
                'Sales analytics',
                'We build a funnel from your CRM and payment data, with breakdowns by channel, product, and sales rep and access to the deals behind each figure.',
            ),
            'body': '''
<h2>Start with deals that entered the funnel together</h2>
<p>Choose one unit to count across the funnel. This B2B example counts a unique opportunity created when a lead was registered. Attach repeat inquiries about the same purchase to the existing record. Give a separate order its own opportunity ID.</p>
<p>Take opportunities created in one month and give each the same time to progress. For example, count events in the first 60 days after opportunity creation if that window suits your sales cycle. Compare months once every opportunity in both groups has had the full 60 days. That gives November's opportunities as much time to progress as October's.</p>

<h2>Calculate conversion from CRM stage history</h2>
<p>Define each stage as an observable event. A meeting took place, a quote went out, a deal was marked won under your team's rules, and the first payment arrived. If opportunities skip stages without an event being recorded, flag those cases for review. The current CRM status alone cannot tell you when each milestone happened.</p>
<p>The <a href="/dashboards/funnels/sales/?lang=en">sales funnel demo</a> uses sample data. Of 240 leads, 144 reached a meeting, 78 received a quote, 36 were won, and 30 made a first payment.</p>
<ul>
 <li>144 of 240 leads reached a meeting, a conversion rate of 60%.</li>
 <li>78 of 144 meetings led to a quote, or 54.2%.</li>
 <li>36 of 78 quoted deals were won, or 46.2%.</li>
 <li>30 of 36 won deals made a first payment, or 83.3%. Overall lead-to-payment conversion is 30 out of 240, or 12.5%.</li>
</ul>
<p>Quotes have the lowest conversion rate in this example. The biggest gap in raw numbers comes before the meeting, where 96 opportunities failed to advance within the window. To choose where to focus, look at the value of the opportunities and how many are still open. The gap between stages measures how many opportunities failed to progress in time. Count a deal as lost when the CRM records a loss.</p>
<p>To repeat the calculation for one source, select Inbound in the demo. The team won 18 of the 38 deals that received a quote, a quote-to-win conversion of <strong>47.4%</strong>. Of those 18 wins, 15 made a first payment, or <strong>83.3%</strong>. Download the CSV template to save the stage totals for that source.</p>

<h2>Open the deals behind the drop-off</h2>
<p>For the 42 quotes that did not turn into wins, review status, quote date, last activity, next step, and loss reason. If the CRM says the customer chose another supplier, find out which terms were discussed. If a quote is still under review, compare its age with the usual decision time for similar deals.</p>
<p>Compare conversion across acquisition channels, products, and sales reps. Show counts next to rates. Two wins out of three and 40 out of 60 produce the same percentage, with more uncertainty in the smaller group. When comparing reps, check which products and types of inquiries each person handled.</p>
<p>Include opportunity ID, creation date, stage timestamps, source, product, rep, deal value, current status, loss reason, and first payment date and amount in the export. If payments come from your accounting system, link them by order or invoice ID and verify a few records manually.</p>

<h2>Check the change on the next group of deals</h2>
<p>Suppose open quotes often have no agreed follow-up date. Start recording the date when each quote goes out. Once the next group has had the same observation window, compare quote-to-win conversion, time to decision, and the number of deals in each group. The sales lead can then see whether the transition improved and decide whether to keep the new practice.</p>
''',
        },
    },
    {
        'slug': 'skvoznaya-analitika-ot-reklamy-do-oplaty',
        'date': '2026-12-04',
        'date_ru': '4 декабря 2026',
        'read': '4 минуты',
        'tag': 'Сквозная аналитика',
        'title': 'Сквозная аналитика от рекламы до оплаты: как связать расходы и деньги от клиентов',
        'desc': 'Как связать рекламные расходы, визиты, заявки, сделки и оплаты, посчитать стоимость оплаченной сделки и сверить данные с учётом.',
        'lead': 'Чтобы оценить канал привлечения по деньгам, соберите в одном отчёте рекламные расходы, заявки из CRM и реальные оплаты. Начните с одного правила атрибуции и проследите путь каждой сделки до платёжного документа.',
        'service': (
            '/management-reporting/',
            'Управленческая отчётность',
            'Свяжем рекламные расходы и данные CRM с оплатами из банка или учётной системы и сверим итоговые суммы с учётом.',
        ),
        'body': '''
<h2>Свяжите визит, заявку, сделку и платёж</h2>
<p>Начните с платной рекламы, заявок с сайта и поступлений по связанным с ними сделкам. Рекламные кабинеты дают расходы по датам и кампаниям. Веб-аналитика фиксирует визиты, UTM-метки и идентификатор клика, если он доступен. При отправке формы передайте в CRM идентификатор заявки и сохранённые параметры источника. Затем запишите в карточке сделки номер заказа или счёта, по которому можно найти платежи.</p>
<p>Заранее определите правило атрибуции. Например, отдавайте сделку последнему известному рекламному визиту до заявки в выбранном окне. Храните дату визита и кампанию, на которую отнесли результат. Если связку восстановить не удалось, оставьте источник неизвестным и покажите долю таких записей. Это позволит отслеживать, насколько полно вы видите путь от рекламы до денег.</p>

<h2>Сравнивайте кампании за один период и с одинаковым сроком наблюдения</h2>
<p>Выберите месяц рекламных визитов и возьмите расходы тех же кампаний за тот же месяц. Зафиксируйте срок от рекламного визита до оплаты, подходящий под ваш цикл продаж. Если это 60 дней, дождитесь, пока у каждого визита в сравниваемых месяцах пройдёт 60 дней. Заявку, сделку и оплату внутри окна относите к периоду исходного визита. Поступления за календарный месяц остаются отдельным показателем для финансовой сверки.</p>
<p>В <a href="/dashboards/funnels/attribution/">демо сквозной воронки</a> использованы учебные данные. На 1 200 визитов приходится 96 заявок, из них 48 квалифицированы, 21 сделка выиграна и по 18 поступила оплата. От визита до заявки конверсия составляет 96 ÷ 1 200 = 8%. От заявки до оплаты — 18 ÷ 96 = 18,75%. Последний показатель помогает понять, какая доля заявок в итоге принесла деньги.</p>
<p>Чтобы посчитать стоимость оплаченной сделки, разделите расходы выбранной кампании на число её сделок с поступившей оплатой. Для оценки суммы поступлений сложите платежи по этим сделкам за установленное окно и вычтите возвраты по согласованному правилу. Если по одной сделке было три платежа, в числе оплаченных сделок она учитывается один раз, а в сумме поступлений учитываются все три платежа.</p>

<h2>Проверьте отчёт до перераспределения бюджета</h2>
<p>В таблице по каналу и кампании покажите расходы, визиты, заявки, квалифицированные заявки, выигранные и оплаченные сделки, сумму поступлений за вычетом возвратов и стоимость оплаченной сделки. Рядом с конверсией укажите числитель и знаменатель. Выведите строку для заявок с неизвестным источником.</p>
<ul>
 <li>Сверьте расходы по кампании и периоду с рекламным кабинетом.</li>
 <li>Проверьте дубли форм и повторные обращения по одной сделке. Зафиксируйте, как заявка связывается со сделкой при нескольких обращениях.</li>
 <li>Сверьте платежи и возвраты по ID транзакции и дате с учётной системой. Для нескольких сделок пройдите от рекламного визита до платёжного документа.</li>
</ul>
<p>Если кампания даёт недорогие заявки, но мало недавних оплат, сначала проверьте, сколько времени было у этих сделок. Для зрелой группы посмотрите, где падает конверсия. Если заявки редко проходят квалификацию, проверьте запросы, объявление и критерии квалификации. Если выигранные сделки долго не оплачиваются, изучите выставление счетов и условия оплаты. У каждого из этих переходов свой владелец и своё действие.</p>
''',
        'en': {
            'title': 'How to connect ad spend to customer payments',
            'desc': 'Link ad spend, website visits, leads, CRM deals, and customer payments. Calculate cost per paid deal and reconcile payment data with accounting.',
            'lead': 'To assess an acquisition channel by the money it brings in, put ad spend, CRM leads, and actual payments in one report. Start with one attribution rule and trace each deal to its payment records.',
            'tag': 'Attribution analytics',
            'read': '4 min',
            'service': (
                '/management-reporting/?lang=en',
                'Management reporting',
                'We connect ad spend and CRM data to payments from your bank or accounting system and reconcile the resulting figures with your records.',
            ),
            'body': '''
<h2>Connect the visit, lead, opportunity, and payment</h2>
<p>Start with paid ads, website inquiries, and payments on the resulting opportunities. Ad platforms supply spend by date and campaign. Web analytics records visits, UTM parameters, and a click ID when available. When someone submits a form, send the lead ID and captured source fields to the CRM. Store the order or invoice ID on the opportunity so you can match it to payment records.</p>
<p>Define an attribution rule upfront. For example, give credit to the last known paid visit before the inquiry, within a set lookback window. Keep the date of that visit and the credited campaign. When a match is missing, label the source unknown and show the share of records affected. That tells you how much of the journey you can trace.</p>

<h2>Give campaigns the same time to generate payments</h2>
<p>Select one month of paid visits and use spend for the same campaigns and dates. Set a visit-to-payment window that fits your sales cycle. If you use 60 days, wait until each visit in the months you compare has had 60 days to convert. Attribute leads, opportunities, and payments inside the window to the original visit period. Use calendar-month receipts separately when reconciling cash with accounting.</p>
<p>The <a href="/dashboards/funnels/attribution/?lang=en">attribution funnel demo</a> uses sample data. It starts with 1,200 visits, followed by 96 leads, 48 qualified leads, 21 won deals, and 18 paid deals. Visit-to-lead conversion is 96 ÷ 1,200 = 8%. Lead-to-payment conversion is 18 ÷ 96 = 18.75%. The later stages show how much of that initial lead volume reached payment.</p>
<p>To calculate cost per paid deal, divide the campaign's spend by its number of paid deals. To measure money collected, add up payments on those deals within the window and subtract refunds using your agreed reporting rule. A deal paid in three installments counts once as a paid deal. All three installments count toward receipts if they fall within the window.</p>

<h2>Validate the figures before moving budget</h2>
<p>For each channel and campaign, show spend, visits, leads, qualified leads, won deals, paid deals, receipts after refunds, and cost per paid deal. Put the underlying counts next to conversion rates. Include a row for leads with an unknown source.</p>
<ul>
 <li>Reconcile spend by campaign and period with the ad platform.</li>
 <li>Check duplicate forms and repeat inquiries about the same purchase. Document how you link leads to opportunities when several inquiries come in.</li>
 <li>Match payments and refunds against accounting by transaction ID and date. Trace a few deals from the paid visit through to the payment record.</li>
</ul>
<p>When a campaign has inexpensive leads and few recent payments, check how much time those deals have had to progress. For a mature group, look for the stage where conversion drops. If few leads qualify, review the search terms, ad copy, and qualification criteria. If won deals take a long time to pay, look at invoicing and payment terms. Each result points to a different team and a specific follow-up.</p>
''',
        },
    },
]
