/* Dashboard reports and interaction shared by the 3D and ordinary views. */
(() => {
  const sections = {
    schedule: {
      name:'График работ', zone:'Восточный фасад', value:'+9 дней', caption:'Панели: 80 из 120', color:'#c16938',
      intro:'Каркас готов. Идёт монтаж витражных панелей. Следующая веха — закрытие теплового контура.',
      reports:[{
        name:'Готовность работ по этапам',
        columns:['Этап','Вес этапа','План','Факт'],
        rows:[
          ['Подготовка и фундамент','10%','100%','100%'],
          ['Каркас','35%','100%','100%'],
          ['Фасад и кровля','25%','56%','36%'],
          ['Инженерные сети','20%','10%','0%'],
          ['Отделка','10%','0%','0%'],
          ['Общая готовность','100%','61%','54%'],
        ],
        note:'Ближайшая веха: 12 июня по плану, 21 июня по прогнозу. Для завершения восточного фасада не хватает 40 панелей.',
      },{
        name:'Затраты по этапам',
        columns:['Этап','Смета, млн ₽','Факт, млн ₽','Прогноз, млн ₽'],
        rows:[['Подготовка и фундамент','60','59','59'],['Каркас','155','152','152'],['Фасад и кровля','110','51','124'],['Инженерные сети','95','0','103'],['Отделка','60','0','60'],['Итого','480','262','498']],
        note:'Прогноз до завершения — 498 млн ₽. Превышение утверждённой сметы — 18 млн ₽.',
      }],
    },
    office: {
      name:'Финансы проекта', zone:'Офис', value:'БДР и ДДС', caption:'Прогноз 498 млн ₽', color:'#8271b0',
      intro:'Расходы отражены по выполненным работам. Поступления и оплаты — по движению денег.',
      reports:[{
        name:'БДР · доходы и расходы',
        columns:['Показатель','Факт с начала проекта','Прогноз на весь проект'],
        rows:[['Выручка','285 млн ₽','540 млн ₽'],['Себестоимость работ','262 млн ₽','498 млн ₽'],['Финансовый результат','23 млн ₽','42 млн ₽']],
        note:'Прогноз затрат = 262 млн ₽ фактических затрат + 236 млн ₽ на оставшиеся работы.',
      },{
        name:'ДДС · движение денежных средств',
        columns:['Показатель','С начала проекта','Следующие 14 дней'],
        rows:[['Входящий остаток','0 ₽','24 млн ₽'],['Поступления','268 млн ₽','20 млн ₽'],['Оплаты','244 млн ₽','33 млн ₽'],['Остаток на конец периода','24 млн ₽','11 млн ₽']],
      }],
    },
    crew: {
      name:'Персонал и подрядчики', zone:'Персонал', value:'4 бригады', caption:'42 из 48 человек', color:'#8271b0',
      intro:'Люди и трудозатраты по дневной смене.',
      reports:[{
        name:'Выход бригад',
        columns:['Бригада','План, чел.','На смене, чел.','Часы, план / факт'],
        rows:[['Фасадчики','14','14','112 / 112'],['Монтажники','15','12','120 / 96'],['Подсобные рабочие','12','9','96 / 72'],['Техника и склад','7','7','56 / 56'],['Всего','48','42','384 / 336']],
        note:'В смене на шесть человек меньше плана. План и факт часов показаны за полную смену в демо.',
      }],
    },
    gate: {
      name:'Проходная и выезды', zone:'КПП', value:'42 на смене', caption:'52 прохода за день', color:'#547d96',
      intro:'Смена 08:00–17:00. Последние события проходной и учёт людей на площадке.',
      reports:[{
        name:'Учет смены',
        columns:['Показатель','Человек'],
        rows:[['План на смену','48'],['Вошли с начала смены','47'],['Вышли','5'],['Сейчас на площадке','42']],
      },{
        name:'Последние отметки',
        columns:['Время','Кто или что','Событие'],
        rows:[['10:18','Машинист крана','Вход'],['10:14','Самосвал С-12','Въезд со щебнем'],['10:05','Монтажник, бригада № 2','Выход']],
      }],
    },
    stock: {
      name:'Материалы и поставки', zone:'Склад', value:'80 из 120', caption:'Поставка 40 панелей задержана', color:'#5d8f72',
      intro:'Остатки на площадке и потребность по графику на ближайшие семь дней.',
      reports:[{
        name:'Наличие и потребность',
        columns:['Материал','На складе','Нужно','Ожидается'],
        rows:[['Панели восточного фасада','80 шт.','120 шт.','40 шт. · задержка'],['Крепёж для фасада','430 шт.','360 шт.','—'],['Щебень','42 т','36 т','12 т · сегодня'],['Кабель','260 м','180 м','—']],
        note:'80 панелей в наличии зарезервированы под восточный фасад. Задержанные 40 панелей в остаток не входят.',
      }],
    },
    equipment: {
      name:'Техника на площадке', zone:'Кран', value:'Подача панелей', caption:'Самосвал · щебень', color:'#a67b30',
      intro:'Текущие задачи, работа и просто́й техники за дневную смену.',
      reports:[{
        name:'Работа техники',
        columns:['Техника','Задача','Выполнено','Работа / простой'],
        rows:[['Башенный кран','Подача панелей на фасад','12 подъёмов','3 ч 10 мин / 20 мин'],['Самосвал С-12','Щебень от КПП до разгрузки','4 рейса','2 ч 40 мин / 25 мин']],
      }],
    },
  };
  const byId = id => document.getElementById(id);
  const world = byId('world');
  const labelRoot = byId('site-labels');
  const motion = byId('motion');
  const cameraReset = byId('reset-camera');
  const details = byId('detail');
  const report = byId('report-view');
  const hint = byId('scene-hint');
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  let paused = reducedMotion.matches;
  let isSite = true;
  let sceneView;
  let lastTrigger;
  let needsPaint = true;
  let needsLabelLayout = true;

  function tables(section) {
    return section.reports.map(table => `
      <section class="report-card">
        <h3>${table.name}</h3>
        <div class="report-table"><table aria-label="${table.name}">
          <thead><tr>${table.columns.map(name=>`<th scope="col">${name}</th>`).join('')}</tr></thead>
          <tbody>${table.rows.map(row=>`<tr><th scope="row">${row[0]}</th>${row.slice(1).map(value=>`<td>${value}</td>`).join('')}</tr>`).join('')}</tbody>
        </table></div>
        ${table.note ? `<p class="report-note">${table.note}</p>` : ''}
      </section>`).join('');
  }
  byId('report-content').innerHTML = Object.entries(sections).map(([id,section])=>
    `<section class="flat-section" id="report-${id}"><h3>${section.name}</h3><p>${section.intro}</p>${tables(section)}</section>`).join('');

  function openSection(id, trigger=document.activeElement) {
    const section = sections[id];
    if (!isSite) {
      byId(`report-${id}`).scrollIntoView({block:'start'});
      return;
    }
    lastTrigger = trigger;
    byId('detail-area').textContent = section.zone;
    byId('detail-title').textContent = section.name;
    byId('detail-content').innerHTML = `<p class="detail-intro">${section.intro}</p>${tables(section)}`;
    details.scrollTop=0;
    if (!details.open) details.showModal();
    byId('detail-title').focus();
  }
  byId('close-detail').addEventListener('click',()=>details.close());
  details.addEventListener('close',()=>{
    if (lastTrigger instanceof HTMLElement && lastTrigger !== document.body) lastTrigger.focus();
  });
  details.addEventListener('click',event=>{
    if (event.target!==details) return;
    const bounds=details.getBoundingClientRect();
    if (event.clientX<bounds.left || event.clientX>bounds.right || event.clientY<bounds.top || event.clientY>bounds.bottom) details.close();
  });

  function switchView(view) {
    isSite = view==='site';
    world.hidden = labelRoot.hidden = hint.hidden = motion.parentElement.hidden = !isSite;
    report.hidden = isSite;
    if (!isSite) report.scrollTop=0;
    for (const button of document.querySelectorAll('.view-switch [data-view]')) {
      button.setAttribute('aria-pressed',String(button.dataset.view===view));
    }
    const siteTab = document.querySelector('.dock [data-view="site"]');
    siteTab.classList.toggle('on',isSite);
    if (isSite) siteTab.setAttribute('aria-current','true');
    else siteTab.removeAttribute('aria-current');
    needsPaint = true;
    needsLabelLayout = true;
  }
  function updateMotion() {
    const action = paused ? 'Запустить движение' : 'Пауза движения';
    motion.classList.toggle('paused',paused);
    motion.setAttribute('aria-label',action);
    motion.title = action;
  }
  motion.addEventListener('click',()=>{paused=!paused;updateMotion();});
  cameraReset.addEventListener('click',()=>{sceneView?.reset();needsPaint=needsLabelLayout=true;});
  reducedMotion.addEventListener('change',event=>{paused=event.matches;updateMotion();});
  updateMotion();

  document.addEventListener('click',event=>{
    const button = event.target.closest('button[data-section], button[data-view]');
    if (!button) return;
    if (button.dataset.section) {
      openSection(button.dataset.section,button);
    } else if (sceneView || button.dataset.view==='report') {
      switchView(button.dataset.view);
    }
  });

  try {
    sceneView = createConstructionScene(world,openSection);
  } catch (error) {
    console.info('WebGL unavailable. Showing the construction report.',error.message);
    switchView('report');
    for (const button of document.querySelectorAll('[data-view="site"]')) button.disabled=true;
    document.querySelector('.report-heading p').textContent = 'На этом устройстве открыта версия с таблицами · вымышленные данные';
    return;
  }
  const projected = new THREE.Vector3();
  const denseLayout = matchMedia('(max-width:760px)');
  const header = document.querySelector('.top');
  const dock = document.querySelector('.dock');
  const labels = Object.entries(sections).map(([id,section])=>{
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'label';
    button.dataset.section = id;
    button.setAttribute('aria-label',`${section.zone}: ${section.value}. Открыть отчёт`);
    button.innerHTML = `<span class="lb"><small><i style="background:${section.color}"></i>${section.zone}</small>
      <b${id==='schedule'?' class="delayed"':''}>${section.value}</b><em>${section.caption}</em>
      <span class="go" aria-hidden="true">Открыть →</span></span><span class="stem" aria-hidden="true"></span>`;
    labelRoot.append(button);
    return {id,button,anchor:sceneView.anchors[id]};
  });
  function placeLabels(width,height) {
    const viewport = {top:header.getBoundingClientRect().bottom+8,bottom:dock.getBoundingClientRect().top-4};
    const placed = [];
    for (const {id,button,anchor} of labels) {
      projected.copy(anchor).project(sceneView.camera);
      const rawX = (projected.x+1)*width/2;
      const topY = (1-projected.y)*height/2;
      const desktopOnly = (id==='equipment' || id==='crew' || id==='gate') && denseLayout.matches;
      if (desktopOnly || projected.z>1 || rawX<8 || rawX>width-8 || topY>viewport.bottom) {
        button.hidden = true;
        continue;
      }
      button.hidden = false;
      const halfWidth = button.offsetWidth/2;
      const boxHeight = button.offsetHeight;
      const x = Math.min(width-halfWidth-7,Math.max(halfWidth+7,rawX));
      const y = Math.max(viewport.top+boxHeight,topY);
      const box = {left:x-halfWidth,right:x+halfWidth,top:y-boxHeight,bottom:y};
      if (placed.some(last=>box.left<last.right+3 && box.right>last.left-3 && box.top<last.bottom+2 && box.bottom>last.top-2)) {
        button.hidden = true;
        continue;
      }
      placed.push(box);
      button.style.left = `${Math.round(x)}px`;
      button.style.top = `${Math.round(y)}px`;
    }
  }
  function updateCameraLayout() {
    needsPaint = true;
    needsLabelLayout = true;
  }
  new ResizeObserver(updateCameraLayout).observe(world);
  sceneView.controls.addEventListener('change',updateCameraLayout);
  let lastFrame = performance.now();
  function frame(now) {
    requestAnimationFrame(frame);
    const seconds = Math.min((now-lastFrame)/1000,.075);
    lastFrame = now;
    if (!isSite || document.hidden || details.open) return;
    sceneView.controls.update();
    if (!paused) {
      sceneView.advance(seconds);
      needsPaint = true;
    }
    if (needsPaint) {
      sceneView.renderer.render(sceneView.scene,sceneView.camera);
      needsPaint = false;
    }
    if (needsLabelLayout) {
      placeLabels(world.clientWidth,world.clientHeight);
      needsLabelLayout = false;
    }
  }
  requestAnimationFrame(frame);
})();
