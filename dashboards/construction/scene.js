/* WebGL scene, model geometry and motion for the construction dashboard. */
function createConstructionScene(world, openSection) {
  const mobile = matchMedia('(max-width:760px)');
  const scene = new THREE.Scene();
  scene.background = new THREE.Color('#eee9e1');
  const camera = new THREE.PerspectiveCamera(37, 1, .1, 350);
  const renderer = new THREE.WebGLRenderer({antialias:true});
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  world.append(renderer.domElement);

  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.enablePan = false;
  controls.minPolarAngle = .32;
  controls.maxPolarAngle = 1.23;
  controls.minDistance = 37;
  controls.maxDistance = 225;
  const reset = () => {
    const aspect = world.clientWidth / Math.max(world.clientHeight,1);
    const portrait = aspect < .8;
    const distance = portrait ? THREE.MathUtils.clamp(.98/aspect,1.51,2.25) : 1.08;
    camera.position.set(43, 44, 59).multiplyScalar(distance);
    controls.target.set(0, 1.45, 1.65);
    controls.update();
  };
  scene.add(new THREE.HemisphereLight('#fffaf2','#bab4a8',1.8));
  const sun = new THREE.DirectionalLight('#fff2df',2.25);
  sun.position.set(-26,47,21);
  sun.castShadow = true;
  const shadowSize = mobile.matches ? 1024 : 2048;
  sun.shadow.mapSize.set(shadowSize,shadowSize);
  Object.assign(sun.shadow.camera,{left:-39,right:39,top:36,bottom:-36,far:125});
  sun.shadow.normalBias = .04;
  scene.add(sun);

  const palette = new Map();
  const materials = {
    glass: new THREE.MeshStandardMaterial({color:'#6e98ac',roughness:.2,metalness:.36}),
    windows: new THREE.MeshStandardMaterial({color:'#668fa6',roughness:.21,metalness:.22}),
    cable: new THREE.MeshStandardMaterial({color:'#505351',roughness:.7}),
  };
  const solar = new THREE.Scene();
  solar.background = new THREE.Color('#a8c0cb');
  const cardMaterial = new THREE.MeshBasicMaterial({color:'#dce8ed',side:THREE.DoubleSide});
  const skyBands = new THREE.Group();
  for (let i=0;i<5;i++) {
    const stripe = new THREE.Mesh(new THREE.PlaneGeometry(24,1.3),cardMaterial);
    stripe.position.set(0,5+i*1.8,12);
    stripe.rotation.x = -.36;
    skyBands.add(stripe);
  }
  solar.add(skyBands);
  const environmentGenerator = new THREE.PMREMGenerator(renderer);
  const reflections = environmentGenerator.fromScene(solar,.12,.1,100);
  materials.glass.envMap = reflections.texture;
  materials.windows.envMap = reflections.texture;
  environmentGenerator.dispose();

  const pickables = [];
  const anchors = {};
  const unitBox = new THREE.BoxGeometry(1,1,1);
  const unitCylinder = new THREE.CylinderGeometry(1,1,1,12);
  function material(color) {
    if (typeof color !== 'string') return color;
    if (!palette.has(color)) palette.set(color,new THREE.MeshStandardMaterial({color,roughness:.84}));
    return palette.get(color);
  }
  function mesh(geometry,color,x,y,z,sx,sy,sz,parent=scene) {
    const result = new THREE.Mesh(geometry,material(color));
    result.position.set(x,y,z);
    result.scale.set(sx,sy,sz);
    result.castShadow = result.receiveShadow = true;
    parent.add(result);
    return result;
  }
  function box(w,h,d,color,x,y,z,parent) {
    return mesh(unitBox,color,x,y,z,w,h,d,parent);
  }
  function group(x,y,z,parent=scene) {
    const result = new THREE.Group();
    result.position.set(x,y,z);
    parent.add(result);
    return result;
  }
  function section(id,x,z) {
    const result = group(x,0,z);
    result.userData.section = id;
    pickables.push(result);
    return result;
  }
  function beam(from,to,size,color,parent) {
    const start = new THREE.Vector3(...from);
    const end = new THREE.Vector3(...to);
    const center = start.clone().lerp(end,.5);
    const result = box(size,start.distanceTo(end),size,color,center.x,center.y,center.z,parent);
    result.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),end.sub(start).normalize());
    return result;
  }

  box(66,1.05,51,'#c9c0b2',0,-.82,0).castShadow = false;
  box(65.5,.46,50.5,'#dad0bd',0,-.23,0).castShadow = false;
  box(61,.035,45,'#d4c6af',0,.018,0).castShadow = false;
  const entrance = {x:-13,z:23,width:6};
  box(17,1.05,10.6,'#c9c0b2',entrance.x,-.82,30.7).castShadow = false;
  box(16.5,.46,10.35,'#dad0bd',entrance.x,-.23,30.42).castShadow = false;
  const road = new THREE.CatmullRomCurve3([
    [-14.4,19],[-14.4,23],[-14.4,25.4],[-15.6,28],[-15.9,30.8],[-13.4,32.5],
    [-10.3,31.3],[-9.9,28.7],[-11.6,25.4],[-11.6,23],[-11.6,19],
    [-6.8,16.1],[4,17.2],[13,18.9],[21.4,16.9],[23,12.1],[16,10.3],
    [5,10.9],[-6,11.6],[-13.7,13.2],[-15.1,16.5],
  ].map(([x,z])=>new THREE.Vector3(x,.054,z)),true,'centripetal');
  const truckSpeed = 4;
  const tripDuration = road.getLength()/truckSpeed;
  const roadCoordinates = [], roadTriangles = [];
  const roadSegments = 144;
  for (let i=0;i<=roadSegments;i++) {
    const t = i/roadSegments;
    const position = road.getPointAt(t);
    const direction = road.getTangentAt(t);
    const gateBlend = THREE.MathUtils.clamp((Math.abs(position.z-entrance.z)-2)/3,0,1);
    const halfWidth = THREE.MathUtils.lerp(1.38,2.1,gateBlend);
    for (const side of [-1,1]) {
      roadCoordinates.push(position.x+side*direction.z*halfWidth,.065,position.z-side*direction.x*halfWidth);
    }
    const a=i*2;
    if (i<roadSegments) roadTriangles.push(a,a+2,a+1,a+1,a+2,a+3);
  }
  const roadGeometry = new THREE.BufferGeometry();
  roadGeometry.setAttribute('position',new THREE.Float32BufferAttribute(roadCoordinates,3));
  roadGeometry.setIndex(roadTriangles);
  roadGeometry.computeVertexNormals();
  const surface = new THREE.Mesh(roadGeometry,new THREE.MeshStandardMaterial({color:'#beb7a7',side:THREE.DoubleSide}));
  surface.receiveShadow = true;
  scene.add(surface);
  box(5.6,.04,4.8,'#beb7a7',entrance.x,.025,entrance.z);
  box(5,.025,4,'#a69e89',21,.051,7);

  const fence = '#a5a6a1';
  const fenceY = .77;
  function fenceSpan(x1,z1,x2,z2) {
    const length = Math.hypot(x2-x1,z2-z1);
    const angle = Math.atan2(z1-z2,x2-x1);
    const panel = group((x1+x2)/2,0,(z1+z2)/2);
    panel.rotation.y = angle;
    box(length,1.4,.095,fence,0,fenceY,0,panel);
    for (const y of [.18,1.46]) box(length,.07,.11,'#d9dad6',0,y,0,panel);
    const bays = Math.ceil(length/3.1);
    for (let i=0;i<=bays;i++) box(.13,1.6,.15,'#7d898b',-length/2+i*length/bays,.83,0,panel);
  }
  fenceSpan(-30,-23,30,-23);
  fenceSpan(-30,-23,-30,23);
  fenceSpan(30,-23,30,23);
  fenceSpan(-30,entrance.z,entrance.x-entrance.width/2,entrance.z);
  fenceSpan(entrance.x+entrance.width/2,entrance.z,30,entrance.z);
  const crown = new THREE.IcosahedronGeometry(1,1);
  const vegetation = [[-32,-14],[-32,-7],[-31,4],[-31,13],[-28,-24],[-22,-24],[-17,-24],[-1,-24],[13,-24],[22,-24],[29,-24],[32,-13],[32,-7],[32,9],[32,17],[26,24],[21,24]];
  vegetation.forEach(([x,z],i)=>{
    const size = .7+(i%3)*.24;
    mesh(unitCylinder,'#8d7659',x,.76,z,.14,1.6,.14);
    mesh(crown,i%3 ? '#8e9f76' : '#a3ae7b',x,1.9*size+.5,z,.67*size,1.25*size,.67*size);
  });

  const building = section('schedule',0,-8);
  const concrete = '#c2beb4';
  const trim = '#d9dfea';
  box(31,.42,16.5,'#b7afa3',0,.21,0,building);
  for (const y of [3.25,6.45,9.65]) box(31,.3,16.45,concrete,0,y,0,building);
  for (const x of [-14,-9,-4,1,6,11,15]){
    for (const z of [-7.5,-.8,7.55]) box(.46,9.5,.46,'#a9a59d',x,4.93,z,building);
  }
  for (const y of [1.1,4.2,7.4]) {
    box(14,.08,.09,'#d1763c',8,y,8.12,building);
    box(.09,.08,15.55,'#d1763c',15.35,y,0,building);
    for (const x of [1.5,4.8,8,11.3,14.7]) box(.08,.95,.08,'#d1763c',x,y-.41,8.12,building);
  }
  const panes = ['#63869b','#789bac','#688fa5','#87a9b7','#6c8999'];
  for (const floor of [0,1,2]) {
    const y = floor*3.2+1.72;
    for (let i=0;i<10;i++) {
      const x = -14.7+i*1.55;
      const glass = materials.glass.clone();
      glass.color.set(panes[(i+floor)%panes.length]);
      box(1.51,2.97,.19,glass,x,y,8.12,building);
      box(.053,3.04,.22,trim,x-.75,y,8.15,building);
    }
    for (let i=0;i<9;i++) {
      const z = -7.1+i*1.78;
      box(.17,3.02,1.74,materials.glass,-15.57,y,z,building);
      box(.2,3.05,.055,trim,-15.59,y,z-.87,building);
    }
    box(15.65,.14,.21,trim,-7.55,y+1.5,8.18,building);
  }
  box(16.3,.44,16.75,'#c8ccce',-7.55,9.91,0,building);
  box(31.1,.15,.16,'#d7d4cb',0,9.88,8.23,building);
  box(3,.65,1.6,'#9da4a3',-9.7,10.41,-2.2,building);
  box(2.2,.8,1.2,'#afb6b6',-5.4,10.5,1.8,building);
  for (let i=0;i<5;i++) box(.39,.03,1.42,'#e7e9e9',-10.85+i*.58,10.75,-2.2,building);
  for (let i=0;i<11;i++) box(.35,.28*(i+1),1.4,'#a9a398',3+i*.34,.14*(i+1),3.7,building);
  box(5,.13,2.3,'#a9a398',-6.7,.17,9.25,building);
  box(3.35,2.56,.26,'#324858',-6.7,1.49,8.23,building);
  box(.12,2.55,.3,'#c9d3d8',-6.7,1.49,8.41,building);
  box(4.3,.18,1.5,trim,-6.7,2.86,8.65,building);
  anchors.schedule = new THREE.Vector3(7.95,7.8,1);

  function cabin(parent,x,z,width,accent) {
    box(width,2.7,3.05,'#dddcd2',x,1.52,z,parent);
    box(width+.3,.17,3.25,accent,x,2.95,z,parent);
    box(width+.13,.13,3.17,accent,x,.2,z,parent);
    for (const offset of [-width*.28,0]){
      box(.82,.7,.095,'#e9edf0',x+offset,1.79,z+1.54,parent);
      box(.68,.55,.105,materials.windows,x+offset,1.79,z+1.6,parent);
    }
    box(.64,1.68,.12,'#647786',x+width*.31,1.08,z+1.58,parent);
    for (const offset of [-width*.5,width*.5]) box(.10,2.7,.1,accent,x+offset,1.52,z+1.55,parent);
    box(.9,.22,.65,'#aaa296',x+width*.31,.14,z+1.81,parent);
  }
  const office = section('office',-23,-6);
  cabin(office,0,0,6.1,'#547d96');
  box(5.4,.10,1.15,'#bdb9af',0,.075,2.15,office);
  anchors.office = new THREE.Vector3(-25.4,3.1,-6);
  const crew = section('crew',-23,6);
  cabin(crew,-1.1,-1.5,5.1,'#7b819e');
  cabin(crew,1,2.05,5.1,'#7b819e');
  anchors.crew = new THREE.Vector3(-25.7,1.9,8.7);
  const gate = section('gate',-18,22);
  cabin(gate,0,-1,2.6,'#7e9198');
  box(.27,.86,.3,'#b66a39',2.3,.47,1,gate);
  const barrier = group(2.3,.92,1,gate);
  barrier.name = 'Шлагбаум КПП';
  box(5.55,.12,.16,'#edece3',2.775,0,0,barrier);
  for (let i=0;i<5;i++) box(.48,.132,.171,'#c96c49',.4+i*1.05,0,0,barrier);
  anchors.gate = new THREE.Vector3(-18.9,1.2,22);

  const stock = section('stock',16.8,5.2);
  box(9,.13,4.9,'#bcb5a7',1,.075,.4,stock);
  const rackColor = '#b89b72';
  for (let i=0;i<3;i++) {
    const rack = group(-1.7+i*2.05,0,.28,stock);
    rack.rotation.y = -.18;
    box(1.78,.21,1.7,rackColor,0,.13,0,rack);
    for (const side of [-1,1]){
      const lean = box(1.45,1.85,.15,materials.windows,0,1.05,side*.33,rack);
      lean.rotation.x = side*-.32;
      for (const x of [-.71,.71]){
        const rail = box(.048,1.9,.12,'#ddddd0',x,1.05,side*.34,rack);
        rail.rotation.x = lean.rotation.x;
      }
    }
  }
  for (let i=0;i<3;i++) {
    box(1.4,.36,1.1,'#baa280',3.4,.22+i*.37,1.35,stock);
    box(1.4,.28,1.05,'#e5dfc9',3.35,.19+i*.3,-1.25,stock);
  }
  anchors.stock = new THREE.Vector3(23.5,2.8,4.5);
  const gravel = new THREE.ConeGeometry(1,1,9);
  mesh(gravel,'#9d9b8d',24.7,.69,7.2,2.75,1.35,2);
  mesh(gravel,'#b0a48d',27,.52,8.45,1.85,.96,1.45);
  for (const [x,z] of [[-16.2,-1.1],[8,-1.4],[13,1.5],[19.4,6.6]]){
    box(.31,.7,.22,'#db7b44',x,.69,z);
    mesh(crown,'#efbc57',x,1.17,z,.176,.17,.175);
    for (const side of [-1,1]) box(.108,.36,.143,'#555d62',x+side*.087,.24,z);
  }

  const crane = section('equipment',18.7,-8.5);
  const yellow = '#d6a336';
  const craneDark = '#8b6e30';
  box(2.7,.44,2.7,'#a3a5a0',0,.22,0,crane);
  for (const x of [-.52,.52]) for (const z of [-.52,.52]) box(.105,14.25,.105,yellow,x,7.49,z,crane);
  for (let i=0;i<9;i++){
    const y = .49+i*1.55;
    for (const side of [-1,1]){
      const x=.52*side;
      beam([x,y,-.52],[x,y+1.52,.52],.063,yellow,crane);
      beam([-.52,y,x],[.52,y+1.52,x],.063,yellow,crane);
      box(1.14,.08,.09,yellow,0,y,x,crane);
      box(.09,.08,1.14,yellow,x,y,0,crane);
    }
  }
  mesh(unitCylinder,craneDark,0,14.7,0,.81,.32,.81,crane);
  const jib = group(0,14.95,0,crane);
  for (const z of [-.4,.4]) for (const y of [.1,.92]) box(15.9,.09,.085,yellow,4.12,y,z,jib);
  for (let i=0;i<12;i++){
    const x=-3.85+i*1.32;
    for (const side of [-1,1]){
      const z=.4*side;
      beam([x,.12,z],[x+1.29,.92,z],.057,yellow,jib);
      box(.052,.92,.052,yellow,x,.52,z,jib);
    }
    box(.06,.06,.87,yellow,x,.1,0,jib);
  }
  box(.86,1.08,.83,'#e6b94e',-1.01,.62,.75,jib);
  box(.65,.48,.048,materials.windows,-1.01,.84,1.19,jib);
  box(1.3,.81,.83,'#757875',-3.12,.42,0,jib);
  beam([0,.95,0],[0,2.25,0],.115,yellow,jib);
  beam([0,2.25,0],[7.6,.95,0],.045,craneDark,jib);
  beam([0,2.25,0],[-3.5,.95,0],.045,craneDark,jib);
  const trolley = group(0,.04,0,jib);
  box(.64,.25,.9,craneDark,0,.03,0,trolley);
  const cable = box(.022,1,.022,materials.cable,0,-.5,0,trolley);
  const payload = group(0,0,0,trolley);
  box(1.58,1.88,.12,materials.glass,0,-.97,0,payload);
  for (const x of [-.82,.82]) box(.07,1.96,.16,trim,x,-.97,0,payload);
  for (const y of [0,-1.93]) box(1.68,.072,.16,trim,0,y,0,payload);
  beam([-.75,0,0],[0,.67,0],.026,materials.cable,payload);
  beam([.75,0,0],[0,.67,0],.026,materials.cable,payload);
  anchors.equipment = new THREE.Vector3(20.3,13.15,-8.5);

  const truck = section('equipment',0,0);
  truck.name = 'Самосвал';
  box(1.66,.28,4.24,'#41454b',0,.52,0,truck);
  box(1.66,1.38,1.34,'#db743b',0,1.22,1.31,truck);
  box(1.73,.09,1.36,'#e68a51',0,1.94,1.31,truck);
  box(1.3,.52,.075,'#475f72',0,1.58,2.01,truck);
  for (const side of [-1,1]){
    box(.07,.51,.58,'#536b80',.85*side,1.57,1.51,truck);
    box(.39,.22,.05,'#e3dfc0',.55*side,.83,2.014,truck);
    box(.1,.18,.09,'#45484a',1.04*side,1.46,1.78,truck);
  }
  box(1.73,.22,.12,'#33383c',0,.57,2.08,truck);
  box(1.76,.14,2.51,'#bb5a2d',0,.79,-.68,truck);
  for (const side of [-1,1]){
    box(.11,.62,2.57,'#d87b43',.86*side,1.11,-.68,truck);
    for (const z of [-1.79,-1.11,-.45,.18]) box(.078,.5,.045,'#b1663e',.94*side,1.12,z,truck);
  }
  box(1.72,.67,.105,'#d87b43',0,1.13,-1.99,truck);
  box(1.68,.62,.09,'#bc612f',0,1.12,.56,truck);
  mesh(gravel,'#b8ad96',0,1.07,-.78,.72,.52,1.22,truck);
  const wheels = [];
  for (const z of [-1.56,-.63,1.58]) for (const side of [-1,1]){
    const wheel = group(.84*side,.45,z,truck);
    mesh(unitCylinder,'#333639',0,0,0,.44,.28,.44,wheel).rotation.z=Math.PI/2;
    mesh(unitCylinder,'#72767b',.151*side,0,0,.208,.035,.208,wheel).rotation.z=Math.PI/2;
    box(.019,.23,.065,'#a2a5a5',.174*side,0,0,wheel);
    wheels.push(wheel);
  }

  function size() {
    const width = world.clientWidth, height = world.clientHeight;
    renderer.setPixelRatio(Math.min(devicePixelRatio,mobile.matches?1.45:1.75));
    renderer.setSize(width,height);
    camera.aspect = width/Math.max(height,1);
    camera.fov = camera.aspect < .8 ? 54 : 37;
    camera.updateProjectionMatrix();
  }
  size();
  reset();
  const resizeObserver = new ResizeObserver(()=>{
    if (world.clientWidth && world.clientHeight) size();
  });
  resizeObserver.observe(world);

  const press = {};
  const mouse = new THREE.Vector2();
  const ray = new THREE.Raycaster();
  renderer.domElement.addEventListener('pointerdown',event=>{
    Object.assign(press,{id:event.pointerId,x:event.clientX,y:event.clientY});
  });
  renderer.domElement.addEventListener('pointercancel',()=>{press.id=null});
  renderer.domElement.addEventListener('pointerup',event=>{
    if (press.id!==event.pointerId || Math.hypot(event.clientX-press.x,event.clientY-press.y)>7) return;
    press.id=null;
    const rect = renderer.domElement.getBoundingClientRect();
    mouse.set((event.clientX-rect.left)/rect.width*2-1,1-(event.clientY-rect.top)/rect.height*2);
    ray.setFromCamera(mouse,camera);
    const first = ray.intersectObjects(pickables,true)[0];
    if (!first) return;
    let target = first.object;
    while (target && !target.userData.section) target = target.parent;
    if (target) openSection(target.userData.section);
  });

  let time = 0;
  const smooth = t=>t*t*(3-2*t);
  function advance(seconds) {
    time += seconds;
    const progress = (time/tripDuration+.35)%1;
    const point = road.getPointAt(progress);
    const heading = road.getTangentAt(progress);
    truck.position.copy(point);
    truck.rotation.y = Math.atan2(heading.x,heading.z);
    const turn = time*truckSpeed/.44;
    for (const wheel of wheels) wheel.rotation.x=turn;
    const nearGate = THREE.MathUtils.clamp((9-Math.abs(point.z-entrance.z))/5,0,1);
    const inDriveway = THREE.MathUtils.clamp((7-Math.abs(point.x-entrance.x))/3,0,1);
    barrier.rotation.z = Math.PI/2*smooth(nearGate*inDriveway);
    const cycle = (time+2.5)%20;
    const rawSwing = THREE.MathUtils.clamp((cycle-4)/5,0,1)-THREE.MathUtils.clamp((cycle-13)/5,0,1);
    const swing = smooth(rawSwing);
    const rise = smooth(THREE.MathUtils.clamp(cycle/4,0,1));
    const lower = smooth(THREE.MathUtils.clamp((cycle-9)/4,0,1));
    const returned = smooth(THREE.MathUtils.clamp((cycle-13)/5,0,1));
    jib.rotation.y = THREE.MathUtils.lerp(-1.63,-2.1,swing);
    trolley.position.x = THREE.MathUtils.lerp(11.1,5.9,swing);
    const hang = 11.8 - rise*7.8 + lower*2.75 + returned*5.05;
    cable.scale.y = hang;
    cable.position.y = -hang/2;
    payload.position.y = -hang-.67;
    payload.rotation.y = .52*swing;
  }
  advance(0);
  return {anchors,camera,controls,renderer,scene,advance,reset};
}
