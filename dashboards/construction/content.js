/* Dashboard copy and the shared sample figures rendered in both locales. */
(() => {
  const en = document.documentElement.lang === 'en';
  const t = (ru, english) => en ? english : ru;
  const usdRate = 92;
  const usdMillions = new Intl.NumberFormat('en-US', {minimumFractionDigits:2,maximumFractionDigits:2});
  const millions = value => en ? usdMillions.format(value/usdRate) : String(value);
  const money = value => value === 0 ? t('0 ₽','$0') : t(value+' млн ₽','$'+millions(value)+'M');
  const moneyUnit = t('млн ₽','USD m');
  const approved = 480, actual = 262, forecast = 498;
  const stage = [
    [t('Подготовка и фундамент','Site prep and foundations'),10,100,100,60,59,59],
    [t('Каркас','Structure'),35,100,100,155,152,152],
    [t('Фасад и кровля','Facade and roof'),25,56,36,110,51,124],
    [t('Инженерные сети','Building services'),20,10,0,95,0,103],
    [t('Отделка','Fit-out'),10,0,0,60,0,60],
  ];
  const budgetEstimate = t('смета ','est. ') + money(approved);
  const delay = t('+9 дней','+9 days');
  const title = t('3D-дашборд стройки ТЦ «Горизонт»','Horizont shopping centre: 3D construction dashboard');

  const ui = {
    brand:t('Г','H'),
    brandName:t('Горизонт','Horizont'),
    brandNote:t('стройка ТЦ · демо','shopping centre · demo'),
    labels:t('Зоны площадки','Site areas'),
    kpis:t('Показатели проекта','Project KPIs'),
    progress:t('Готовность','Progress'),
    progressPlan:t('план 61%','61% plan'),
    schedule:t('Срок','Schedule'),
    delay,
    cost:t('Прогноз затрат','Cost outlook'),
    forecast:money(forecast),
    budgetEstimate,
    shift:t('На смене','On shift'),
    shiftCount:t('42 из 48','42 of 48'),
    controls:t('Управление сценой','Scene controls'),
    pause:t('Пауза движения','Pause motion'),
    play:t('Запустить движение','Play motion'),
    reset:t('Вернуть ракурс','Reset camera'),
    about:t('О дашборде','About the dashboard'),
    title,
    aboutIntro:t('Интерактивный пример для руководителя строительного проекта. На вымышленных данных показано, как связаны отставание работ, обеспеченность материалами и прогноз затрат до завершения.',
      'An interactive example for a construction project manager. The sample data connects schedule delays, material availability and the forecast cost at completion.'),
    aboutUse:t('Поверните площадку и нажмите на объект. Фасад открывает график и затраты по этапам, склад показывает остатки и поставки, офис — БДР и ДДС. Нажмите «Обычный», чтобы перейти к таблицам.',
      'Rotate the site and choose an area. The facade opens the schedule and stage costs, the yard shows stock and deliveries, and the office opens income, expenses and cash flow. Choose Report for the tabular view.'),
    aboutFacade:t('Начните с восточного фасада. Готовность объекта составляет 54% при плане 61%. В отчёте по графику видно, что закрытие теплового контура сдвинулось на девять дней. Склад объясняет причину: 80 панелей уже зарезервированы, ещё 40 задержались в поставке.',
      'Start with the east facade. Actual progress is 54% against a plan of 61%. The schedule shows a nine-day delay in closing the building envelope. The yard shows why: 80 panels are reserved and 40 are delayed.'),
    aboutOffice:t('В офисе сравните утверждённую смету в 480 млн ₽ с прогнозом затрат в 498 млн ₽. Отчёт ДДС показывает, сколько денег поступило, сколько оплачено и какой остаток ожидается через 14 дней.',
      'At the office, compare the approved '+money(approved)+' estimate with the '+money(forecast)+' cost outlook. The cash flow report shows receipts, payments and the projected balance in 14 days. Demo USD figures use a fixed rate of ₽92 per $1.'),
    aboutCrew:t('«Персонал» показывает план и факт по бригадам, а КПП — число людей на площадке после входов и выходов. Нажмите на кран или самосвал, чтобы посмотреть задачи техники, время работы и простоя. Движение техники можно поставить на паузу.',
      'Crews shows staffing versus plan. The gate shows who is on site after arrivals and departures. Choose the crane or truck for tasks, working time and idle time. You can pause the equipment motion.'),
    service:t('Дашборд для строительной компании','Construction company dashboard'),
    gallery:t('Другие 3D-дашборды','More 3D dashboards'),
    sections:t('Разделы дашборда','Dashboard sections'),
    site:t('Площадка','Site'),
    programme:t('График','Schedule'),
    finance:t('Финансы','Finance'),
    crew:t('Персонал','Crews'),
    gate:t('КПП','Gate'),
    stock:t('Склад','Stock'),
    equipment:t('Техника','Equipment'),
    modes:t('Режим просмотра','View mode'),
    report:t('Обычный','Report'),
    reportTitle:t('Отчёт по стройке','Construction report'),
    reportSubtitle:t('Статус работ по ТЦ «Горизонт» · вымышленные данные','Horizont shopping centre · sample data'),
    fallback:t('На этом устройстве открыта версия с таблицами · вымышленные данные','This device is showing the tabular report · sample data'),
    open:t('Открыть','Open'),
    openReport:t('Открыть отчёт','Open report'),
    closeReport:t('Закрыть отчёт','Close report'),
  };

  const sections = {
    schedule: {
      name:t('График работ','Construction schedule'), zone:t('Восточный фасад','East facade'), value:delay,
      caption:t('Панели: 80 из 120','Panels: 80 of 120'), color:'#c16938',
      intro:t('Каркас готов. Идёт монтаж витражных панелей. Следующая веха — закрытие теплового контура.',
        'The structure is complete and glazing is in progress. The next milestone is closing the building envelope.'),
      reports:[{
        name:t('Готовность работ по этапам','Progress by work stage'),
        columns:[t('Этап','Stage'),t('Вес этапа','Weight'),t('План','Plan'),t('Факт','Actual')],
        rows:[...stage.map(([name,weight,plan,progress])=>[name,weight+'%',plan+'%',progress+'%']),
          [t('Общая готовность','Overall progress'),'100%','61%','54%']],
        note:t('Ближайшая веха: 12 июня по плану, 21 июня по прогнозу. Для завершения восточного фасада не хватает 40 панелей.',
          'Next milestone: planned 12 June, forecast 21 June. The east facade is 40 panels short.'),
      },{
        name:t('Затраты по этапам','Costs by work stage'),
        columns:[t('Этап','Stage'),t('Смета','Estimate')+', '+moneyUnit,t('Факт','Actual')+', '+moneyUnit,t('Прогноз','Forecast')+', '+moneyUnit],
        rows:[...stage.map(([name,,,,budget,spent,outlook])=>[name,millions(budget),millions(spent),millions(outlook)]),
          [t('Итого','Total'),...([approved,actual,forecast].map(millions))]],
        note:t('Прогноз до завершения — ', 'Forecast cost at completion: ')+money(forecast)+
          t('. Превышение утверждённой сметы — ','. Above the approved estimate by ')+money(forecast-approved)+'.',
      }],
    },
    office: {
      name:t('Финансы проекта','Project finance'), zone:t('Офис','Office'), value:t('БДР и ДДС','P&L and cash flow'),
      caption:t('Прогноз ','Outlook ')+money(forecast), color:'#8271b0',
      intro:t('Расходы отражены по выполненным работам. Поступления и оплаты — по движению денег.',
        'Costs follow completed work. Cash flow tracks actual receipts and payments.'),
      reports:[{
        name:t('БДР · доходы и расходы','P&L · income and expenses'),
        columns:[t('Показатель','Metric'),t('Факт с начала проекта','Project to date'),t('Прогноз на весь проект','Full project outlook')],
        rows:[[t('Выручка','Revenue'),money(285),money(540)],[t('Себестоимость работ','Cost of works'),money(actual),money(forecast)],
          [t('Финансовый результат','Profit'),money(285-actual),money(540-forecast)]],
        note:t('Прогноз затрат = ','Cost outlook = ')+money(actual)+t(' фактических затрат + ',' actual costs + ')+money(forecast-actual)+t(' на оставшиеся работы.',' to complete.'),
      },{
        name:t('ДДС · движение денежных средств','Cash flow statement'),
        columns:[t('Показатель','Metric'),t('С начала проекта','Project to date'),t('Следующие 14 дней','Next 14 days')],
        rows:[[t('Входящий остаток','Opening balance'),money(0),money(24)],[t('Поступления','Receipts'),money(268),money(20)],
          [t('Оплаты','Payments'),money(244),money(33)],[t('Остаток на конец периода','Closing balance'),money(24),money(11)]],
      }],
    },
    crew: {
      name:t('Персонал и подрядчики','Crews and subcontractors'), zone:ui.crew, value:t('4 бригады','4 crews'),
      caption:t('42 из 48 человек','42 of 48 workers'), color:'#8271b0',
      intro:t('Люди и трудозатраты по дневной смене.','Staffing and hours for the day shift.'),
      reports:[{
        name:t('Выход бригад','Crew attendance'),
        columns:[t('Бригада','Crew'),t('План, чел.','Planned headcount'),t('На смене, чел.','On shift'),t('Часы, план / факт','Hours, plan / actual')],
        rows:[[t('Фасадчики','Facade crew'),'14','14','112 / 112'],[t('Монтажники','Installers'),'15','12','120 / 96'],
          [t('Подсобные рабочие','General labour'),'12','9','96 / 72'],[t('Техника и склад','Equipment and stock'),'7','7','56 / 56'],
          [t('Всего','Total'),'48','42','384 / 336']],
        note:t('В смене на шесть человек меньше плана. План и факт часов показаны за полную смену в демо.',
          'The shift is six people short of plan. Planned and actual hours cover the full sample shift.'),
      }],
    },
    gate: {
      name:t('Проходная и выезды','Site access and vehicle movements'), zone:ui.gate, value:t('42 на смене','42 on shift'),
      caption:t('52 прохода за день','52 access events today'), color:'#547d96',
      intro:t('Смена 08:00–17:00. Последние события проходной и учёт людей на площадке.',
        'Shift 08:00–17:00. Recent gate events and headcount on site.'),
      reports:[{
        name:t('Учёт смены','Shift headcount'),
        columns:[t('Показатель','Metric'),t('Человек','People')],
        rows:[[t('План на смену','Planned for shift'),'48'],[t('Вошли с начала смены','Arrivals this shift'),'47'],
          [t('Вышли','Departures'),'5'],[t('Сейчас на площадке','Currently on site'),'42']],
      },{
        name:t('Последние отметки','Recent gate events'),
        columns:[t('Время','Time'),t('Кто или что','Person or vehicle'),t('Событие','Event')],
        rows:[['10:18',t('Машинист крана','Crane operator'),t('Вход','Arrival')],
          ['10:14',t('Самосвал С-12','Dump truck S-12'),t('Въезд со щебнем','Arrived with gravel')],
          ['10:05',t('Монтажник, бригада № 2','Installer, crew 2'),t('Выход','Departure')]],
      }],
    },
    stock: {
      name:t('Материалы и поставки','Materials and deliveries'), zone:ui.stock, value:t('80 из 120','80 of 120'),
      caption:t('Поставка 40 панелей задержана','40 panels delayed'), color:'#5d8f72',
      intro:t('Остатки на площадке и потребность по графику на ближайшие семь дней.',
        'Stock on site and scheduled demand for the next seven days.'),
      reports:[{
        name:t('Наличие и потребность','Stock and demand'),
        columns:[t('Материал','Material'),t('На складе','In stock'),t('Нужно','Required'),t('Ожидается','Expected')],
        rows:[[t('Панели восточного фасада','East facade panels'),t('80 шт.','80 units'),t('120 шт.','120 units'),t('40 шт. · задержка','40 units · delayed')],
          [t('Крепёж для фасада','Facade fixings'),t('430 шт.','430 units'),t('360 шт.','360 units'),'—'],
          [t('Щебень','Gravel'),t('42 т','42 t'),t('36 т','36 t'),t('12 т · сегодня','12 t · today')],
          [t('Кабель','Cable'),t('260 м','260 m'),t('180 м','180 m'),'—']],
        note:t('80 панелей в наличии зарезервированы под восточный фасад. Задержанные 40 панелей в остаток не входят.',
          'The 80 panels in stock are reserved for the east facade. The 40 delayed panels are excluded from stock.'),
      }],
    },
    equipment: {
      name:t('Техника на площадке','Site equipment'), zone:t('Кран','Crane'), value:t('Подача панелей','Lifting panels'),
      caption:t('Самосвал · щебень','Dump truck · gravel'), color:'#a67b30',
      intro:t('Текущие задачи, работа и простой техники за дневную смену.',
        'Current tasks, working time and idle time for the day shift.'),
      reports:[{
        name:t('Работа техники','Equipment activity'),
        columns:[t('Техника','Equipment'),t('Задача','Task'),t('Выполнено','Completed'),t('Работа / простой','Work / idle')],
        rows:[[t('Башенный кран','Tower crane'),t('Подача панелей на фасад','Lift facade panels'),t('12 подъёмов','12 lifts'),t('3 ч 10 мин / 20 мин','3 h 10 min / 20 min')],
          [t('Самосвал С-12','Dump truck S-12'),t('Щебень от КПП до разгрузки','Haul gravel from gate to unloading area'),t('4 рейса','4 trips'),t('2 ч 40 мин / 25 мин','2 h 40 min / 25 min')]],
      }],
    },
  };
  window.CONSTRUCTION = {en,sections,ui};
})();
