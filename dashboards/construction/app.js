/* Dashboard reports and interaction shared by the 3D and ordinary views. */
(() => {
  const {en,sections,ui} = window.CONSTRUCTION;
  for (const node of document.querySelectorAll('[data-copy]')) {
    node.textContent = ui[node.dataset.copy];
  }
  for (const node of document.querySelectorAll('[data-copy-aria]')) {
    const label = ui[node.dataset.copyAria];
    node.setAttribute('aria-label',label);
    if (node.hasAttribute('title')) node.title = label;
  }
  if (en) {
    for (const link of document.querySelectorAll('.dashboard-about-content a')) {
      const target = new URL(link.href);
      if (!target.pathname.endsWith('/en.html')) {
        target.searchParams.set('lang', 'en');
        link.href = target.href;
      }
    }
  }
  if (window.PAGE_LANG === 'en') {
    const element = document.getElementById('dashboard-schema');
    const schema = JSON.parse(element.textContent);
    const metadata = JSON.parse(document.getElementById('seo-i18n').textContent).en;
    schema.name = metadata.title;
    schema.description = metadata.description;
    schema.inLanguage = 'en';
    schema.url = document.querySelector('link[rel="canonical"]').href;
    const crumbs = schema.breadcrumb.itemListElement;
    crumbs[1].name = 'Dashboard examples';
    crumbs[2].name = '3D construction dashboard';
    crumbs[2].item = schema.url;
    element.textContent = JSON.stringify(schema);
  }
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
    const action = paused ? ui.play : ui.pause;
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
    document.querySelector('.report-heading p').textContent = ui.fallback;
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
    button.setAttribute('aria-label',`${section.zone}: ${section.value}. ${ui.openReport}`);
    button.innerHTML = `<span class="lb"><small><i style="background:${section.color}"></i>${section.zone}</small>
      <b${id==='schedule'?' class="delayed"':''}>${section.value}</b><em>${section.caption}</em>
      <span class="go" aria-hidden="true">${ui.open} →</span></span><span class="stem" aria-hidden="true"></span>`;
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
