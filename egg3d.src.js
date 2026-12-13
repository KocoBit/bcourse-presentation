import {WebGLRenderer,Scene,PerspectiveCamera,Group,Mesh,Vector2,Vector3,LatheGeometry,SphereGeometry,TubeGeometry,CatmullRomCurve3,
  MeshStandardMaterial,MeshBasicMaterial,HemisphereLight,DirectionalLight,BackSide,DoubleSide,SRGBColorSpace,CircleGeometry} from 'three';

const INK=0x1D2343,H=1.25,W=.95;
const rad=y=>{const a=Math.acos(Math.max(-1,Math.min(1,-y/H)));return Math.sin(a)*W*(1-.12*y/H)};
const surf=(x,y,o=0)=>{const r=rad(y)+o;return new Vector3(x,y,Math.sqrt(Math.max(0,r*r-x*x)))};

function make(canvas){
  let ren;try{ren=new WebGLRenderer({canvas,antialias:true,alpha:true})}catch(e){return null}
  ren.outputColorSpace=SRGBColorSpace;ren.setPixelRatio(Math.min(2,window.devicePixelRatio||1));
  const sc=new Scene(),cam=new PerspectiveCamera(30,1,.1,50);cam.position.set(0,.25,7.2);cam.lookAt(0,0,0);
  sc.add(new HemisphereLight(0xffffff,0xF3C9A8,1.5));
  const key=new DirectionalLight(0xffffff,2.2);key.position.set(-3,4,5);sc.add(key);
  const rim=new DirectionalLight(0xFFB3C8,1.4);rim.position.set(4,1,-3);sc.add(rim);

  /* 알 몸통 */
  const pts=[];for(let k=0;k<=48;k++){const a=Math.PI*k/48,y=-Math.cos(a)*H;pts.push(new Vector2(Math.max(.0001,rad(y)),y))}
  const geo=new LatheGeometry(pts,72);
  const egg=new Group(),body=new Group();egg.add(body);sc.add(egg);
  const shellM=new MeshStandardMaterial({color:0xFFF6E6,roughness:.42,metalness:0});
  body.add(new Mesh(geo,shellM));
  const out=new Mesh(geo,new MeshBasicMaterial({color:INK,side:BackSide}));out.scale.setScalar(1.045);body.add(out);

  /* 점박이 */
  [[-.42,.62,.14,0xFFA3BF],[.42,-.78,.12,0xFFC93C],[.18,.78,.1,0x21B98F],[-.62,.35,.09,0xFFC93C],[.68,.1,.11,0xFFA3BF],[-.2,-.95,.08,0x21B98F]].forEach(([x,y,s,c])=>{
    const p=surf(x,y,-.02),m=new Mesh(new SphereGeometry(s,24,12),new MeshStandardMaterial({color:c,roughness:.5}));
    m.position.copy(p);m.scale.set(1,1,.3);m.lookAt(p.clone().multiplyScalar(2));body.add(m)});
  /* 뒷면 점도 */
  [[.3,-.3,.14,0xFFA3BF],[-.35,.5,.1,0x21B98F]].forEach(([x,y,s,c])=>{const p=surf(x,y,-.02);p.z*=-1;const m=new Mesh(new SphereGeometry(s,24,12),new MeshStandardMaterial({color:c,roughness:.5}));m.position.copy(p);m.scale.set(1,1,.3);m.lookAt(p.clone().multiplyScalar(2));body.add(m)});

  /* 얼굴: 감은 눈·볼·입 */
  const inkM=new MeshBasicMaterial({color:INK});
  const arc=(x0,y0,w,d)=>{const c=[];for(let k=0;k<=10;k++){const t=k/10,x=x0-w/2+w*t,y=y0-d*Math.sin(Math.PI*t);c.push(surf(x,y,.012))}return new Mesh(new TubeGeometry(new CatmullRomCurve3(c),24,.028,8,false),inkM)};
  const face=new Group();body.add(face);
  face.add(arc(-.3,-.12,.26,.07),arc(.3,-.12,.26,.07));
  const mo=new Mesh(new SphereGeometry(.05,16,10),inkM);mo.position.copy(surf(0,-.3,0));mo.scale.set(1.2,.8,.4);face.add(mo);
  [-.5,.5].forEach(x=>{const p=surf(x,-.3,.005),m=new Mesh(new CircleGeometry(.1,24),new MeshBasicMaterial({color:0xFF8DB0,transparent:true,opacity:.55}));m.position.copy(p);m.lookAt(p.clone().multiplyScalar(2));m.scale.set(1.3,.8,1);face.add(m)});

  /* 금 (지그재그) */
  const cp=[];const N=36;for(let k=0;k<=N;k++){const a=k/N*Math.PI*2,y=.28+(k%2?.11:-.07),r=rad(y)+.02;cp.push(new Vector3(Math.sin(a)*r,y,Math.cos(a)*r))}
  const crackG=new TubeGeometry(new CatmullRomCurve3(cp,false,'catmullrom',0),N*4,.035,6,false);
  const crack=new Mesh(crackG,inkM);body.add(crack);const crackMax=crackG.index.count;crackG.setDrawRange(0,0);

  /* 조각 */
  const shards=[];const shardM=new MeshStandardMaterial({color:0xFFF6E6,roughness:.45,side:DoubleSide,transparent:true});
  const shardO=new MeshBasicMaterial({color:INK,side:BackSide,transparent:true});
  for(let a=0;a<6;a++)for(let b=0;b<4;b++){const g=new SphereGeometry(1,8,6,a*Math.PI/3,Math.PI/3,b*Math.PI/4,Math.PI/4);
    const m=new Mesh(g,shardM),o=new Mesh(g,shardO);o.scale.setScalar(1.06);m.add(o);const s=new Group();s.add(m);m.scale.set(W,H,W);s.visible=false;sc.add(s);
    const ph=a*Math.PI/3+Math.PI/6,th=b*Math.PI/4+Math.PI/8;shards.push({g:s,dir:new Vector3(Math.sin(th)*Math.sin(ph),Math.cos(th),Math.sin(th)*Math.cos(ph))})}

  let idleW=false,run=false,t0=0,last=0,wob=0,wobT=-9,crackP=0,crackT=0,burstT=-1,spin=.35,raf=0;
  function size(){const w=canvas.clientWidth,h=canvas.clientHeight;if(!w||!h)return;ren.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix()}
  function frame(now){if(!run)return;raf=requestAnimationFrame(frame);const t=(now-t0)/1000,dt=Math.min(.05,(now-last)/1000||0);last=now;
    if(canvas.width!==Math.round(canvas.clientWidth*ren.getPixelRatio()))size();
    /* 기본: 천천히 돌며 둥실 */
    egg.rotation.y=Math.sin(t*.7)*.55*spin/.35;egg.position.y=Math.sin(t*1.8)*.06;
    if(idleW&&t-wobT>2.8){wob=.5;wobT=t}
    /* 흔들림 */
    const wt=t-wobT;const amp=wt<1.1?wob*Math.exp(-wt*3.2)*Math.sin(wt*22):0;body.rotation.z=amp*.32;body.position.x=amp*.08;
    const sq=wt<.25?1-Math.sin(wt/.25*Math.PI)*.06*wob:1;body.scale.set(2-sq,sq,2-sq);
    /* 금 진행 */
    crackP+=(crackT-crackP)*Math.min(1,dt*10);crackG.setDrawRange(0,Math.floor(crackMax*crackP/6)*6);
    /* 깨짐 */
    if(burstT>=0){const bt=t-burstT;egg.visible=false;shards.forEach((s,k)=>{s.g.visible=true;const v=2.4+(k%5)*.4;
      s.g.position.set(s.dir.x*v*bt,s.dir.y*v*bt*.8+2.4*bt-4.5*bt*bt,s.dir.z*v*bt*.35);s.g.rotation.set(bt*(3+k%4),bt*(2+k%3),bt*(k%2?4:-4));});
      const op=Math.max(0,1-bt/1.1);shardM.opacity=op;shardO.opacity=op;if(bt>1.2){burstT=-1;shards.forEach(s=>s.g.visible=false)}}
    ren.render(sc,cam)}
  const api={
    start(){if(run)return;run=true;size();t0=last=performance.now();raf=requestAnimationFrame(frame)},
    stop(){run=false;cancelAnimationFrame(raf)},
    reset(){egg.visible=true;burstT=-1;crackP=crackT=0;wob=0;shards.forEach(s=>s.g.visible=false);shardM.opacity=shardO.opacity=1;face.visible=true;idleW=false},
    wobble(s){wob=s;wobT=(performance.now()-t0)/1000},
    crack(p){crackT=p},
    burst(){burstT=(performance.now()-t0)/1000},
    spin(v){spin=v},
    idle(v){idleW=v},
    ok:true};
  return api}
window.Egg3D={make};
