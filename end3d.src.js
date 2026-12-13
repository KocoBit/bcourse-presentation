import {WebGLRenderer,Scene,PerspectiveCamera,Group,Mesh,Vector2,Vector3,LatheGeometry,SphereGeometry,CylinderGeometry,ConeGeometry,ExtrudeGeometry,Shape,CanvasTexture,
  MeshStandardMaterial,MeshBasicMaterial,HemisphereLight,DirectionalLight,BackSide,SRGBColorSpace,CircleGeometry,TorusGeometry} from 'three';

const INK=0x1D2343;
const ease=x=>1-Math.pow(1-Math.max(0,Math.min(1,x)),3);
const back=x=>{x=Math.max(0,Math.min(1,x));const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};

function outline(m,k=1.05){const o=new Mesh(m.geometry,new MeshBasicMaterial({color:INK,side:BackSide}));o.scale.setScalar(k);m.add(o);return m}

function malang(){
  const g=new Group();
  /* 몸: 아래가 넓은 젤리 */
  const H=1.05,pts=[];const RR=y=>{const a=Math.acos(Math.max(-1,Math.min(1,-y/H)));return Math.sin(a)*1.08*(1-.16*y/H)};const Z=(x,y,o=0)=>Math.sqrt(Math.max(0,(RR(y)+o)**2-x*x));for(let k=0;k<=40;k++){const a=Math.PI*k/40,y=-Math.cos(a)*H;const r=Math.sin(a)*1.08*(1-.16*y/H)*(y<-.85?.92+.08*(1-(-y-.85)/.2):1);pts.push(new Vector2(Math.max(.0001,r),y))}
  const bodyG=new LatheGeometry(pts,64),pink=new MeshStandardMaterial({color:0xFF6F9B,roughness:.35,emissive:0xFF5C8A,emissiveIntensity:.12});
  const body=outline(new Mesh(bodyG,pink),1.04);g.add(body);
  const hl=new Mesh(new SphereGeometry(.2,16,10),new MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.6}));hl.position.set(-.45,.55,.72);hl.scale.set(1.3,.6,.3);hl.rotation.z=.5;g.add(hl);
  /* 발·팔 */
  const dk=new MeshStandardMaterial({color:0xE8467A,roughness:.4});
  [-.45,.45].forEach(x=>{const f=outline(new Mesh(new SphereGeometry(.26,20,12),dk));f.position.set(x,-1.0,.25);f.scale.set(1.2,.55,1);g.add(f)});
  [-1,1].forEach(s=>{const a=outline(new Mesh(new SphereGeometry(.2,20,12),dk));a.position.set(s*1.12,-.05,.1);a.scale.set(.7,1.05,.7);a.rotation.z=-s*.6;g.add(a)});
  /* 새싹 */
  const gr=new MeshStandardMaterial({color:0x21B98F,roughness:.5});
  const st=new Mesh(new CylinderGeometry(.04,.05,.32,8),new MeshStandardMaterial({color:0x16946F}));st.position.set(0,1.18,0);g.add(st);
  [-1,1].forEach(s=>{const l=outline(new Mesh(new SphereGeometry(.2,16,10),gr),1.08);l.position.set(s*.22,1.36,0);l.scale.set(1.3,.55,.6);l.rotation.z=s*.35;g.add(l)});
  /* 왕관 */
  const gold=new MeshStandardMaterial({color:0xFFC93C,roughness:.3,metalness:.25});
  const crown=new Group();const band=outline(new Mesh(new CylinderGeometry(.42,.46,.2,24,1,true),gold),1.06);crown.add(band);
  for(let k=0;k<5;k++){const a=k/5*Math.PI*2,c=outline(new Mesh(new ConeGeometry(.11,.3,10),gold),1.1);c.position.set(Math.sin(a)*.42,.24,Math.cos(a)*.42);crown.add(c)}
  const gem=new Mesh(new SphereGeometry(.07,12,8),new MeshStandardMaterial({color:0xFF5C8A}));gem.position.set(0,.02,.47);crown.add(gem);
  crown.position.set(0,.98,0);crown.rotation.x=-.12;g.add(crown);
  /* 별 눈 */
  const sh=new Shape();for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,r=k%2?.07:.16;const x=Math.cos(a)*r,y=-Math.sin(a)*r;k?sh.lineTo(x,y):sh.moveTo(x,y)}sh.closePath();
  const sg=new ExtrudeGeometry(sh,{depth:.04,bevelEnabled:false});
  [-.36,.36].forEach(x=>{const e=new Mesh(sg,gold),o=new Mesh(sg,new MeshBasicMaterial({color:INK}));o.scale.setScalar(1.35);o.position.z=-.015;e.add(o);e.position.set(x,.12,Z(x,.12,.01));e.rotation.y=x*.4;g.add(e)});
  /* 입·볼 */
  const mo=new Mesh(new SphereGeometry(.16,20,12,0,Math.PI*2,Math.PI/2,Math.PI/2),new MeshBasicMaterial({color:INK}));mo.position.set(0,-.14,Z(0,-.14,-.03));mo.scale.set(1.2,1,.3);g.add(mo);
  [-.62,.62].forEach(x=>{const c=new Mesh(new CircleGeometry(.12,20),new MeshBasicMaterial({color:0xFFB3C8,transparent:true,opacity:.8}));c.position.set(x,-.1,Z(x,-.1,.01));c.rotation.y=x*.7;c.scale.set(1.3,.8,1);g.add(c)});
  return g}

function coin(label,col){
  const cv=document.createElement('canvas');cv.width=cv.height=256;const x=cv.getContext('2d');
  x.fillStyle=col;x.beginPath();x.arc(128,128,124,0,7);x.fill();x.lineWidth=12;x.strokeStyle='#1D2343';x.stroke();
  x.fillStyle='#1D2343';const f=label.length>4?40:label.length>3?48:56;x.font=`900 ${f}px Pretendard,"Apple SD Gothic Neo","Malgun Gothic",sans-serif`;x.textAlign='center';x.translate(128,128);x.rotate(-Math.PI/2);x.translate(-128,-128);x.textBaseline='middle';
  const ws=label.split(' ');if(ws.length>1){x.fillText(ws[0],128,104);x.fillText(ws[1],128,160)}else x.fillText(label,128,132);
  const tx=new CanvasTexture(cv);tx.colorSpace=SRGBColorSpace;
  const face=new MeshBasicMaterial({map:tx}),side=new MeshStandardMaterial({color:0xE0A800,roughness:.35,metalness:.4});
  const m=new Mesh(new CylinderGeometry(.6,.6,.12,40),[side,face,face]);m.rotation.x=Math.PI/2;
  const ring=new Mesh(new TorusGeometry(.6,.045,8,40),new MeshBasicMaterial({color:INK}));m.add(ring);ring.rotation.x=Math.PI/2;
  const g=new Group();g.add(m);return g}

function make(canvas,labels){
  let ren;try{ren=new WebGLRenderer({canvas,antialias:true,alpha:true})}catch(e){return null}
  ren.outputColorSpace=SRGBColorSpace;ren.setPixelRatio(Math.min(2,window.devicePixelRatio||1));
  const sc=new Scene(),cam=new PerspectiveCamera(32,16/9,.1,60);cam.position.set(0,.6,9);cam.lookAt(0,.1,0);
  sc.add(new HemisphereLight(0xffffff,0xF3C9A8,1.6));const key=new DirectionalLight(0xffffff,2.2);key.position.set(-3,5,6);sc.add(key);
  const rim=new DirectionalLight(0xFFE08A,1.2);rim.position.set(4,2,-4);sc.add(rim);
  const me=malang();sc.add(me);
  const COL=['#8DE8C9','#8DE8C9','#8DE8C9','#FFE08A','#A9C0FF','#FFE08A','#FFC93C','#8DE8C9'];
  const coins=labels.map((l,k)=>{const c=coin(l,COL[k%COL.length]);sc.add(c);return c});
  let run=false,t0=0,raf=0,done=null;
  function size(){const w=canvas.clientWidth,h=canvas.clientHeight;if(!w||!h)return;ren.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix()}
  function frame(now){if(!run)return;raf=requestAnimationFrame(frame);const t=(now-t0)/1000;
    /* 말랑이: 위에서 떨어져 통 */
    const d=ease(t/.7);me.position.y=(1-d)*6-.1;const land=t>.7&&t<1.05?Math.sin((t-.7)/.35*Math.PI):0;
    const sq=1-land*.16;me.scale.set(2-sq,sq,2-sq);me.rotation.y=Math.sin(t*1.2)*.35;
    /* 흡수 때 통통 */
    if(t>3.5&&t<3.9){const k=Math.sin((t-3.5)/.4*Math.PI);me.scale.set(1+k*.12,1+k*.12,1+k*.12)}
    /* 동전 */
    coins.forEach((c,k)=>{const n=coins.length,base=k/n*Math.PI*2,ts=.5+k*.08,fly=ease((t-ts)/.8);
      const orbitA=base+t*1.1,R=3.1;let x=Math.sin(orbitA)*R,z=Math.cos(orbitA)*R*.5,y=-.15+Math.cos(orbitA)*.55;
      const far=new Vector3(Math.sin(base)*12,(k%2?5:-5),-6+Math.cos(base)*4);
      let p=far.clone().lerp(new Vector3(x,y,z),fly);
      const ab=ease((t-3.2-k*.03)/.4);if(ab>0)p.lerp(new Vector3(0,.1,0),ab);
      c.position.copy(p);const s=t<ts?0:(1-ab)*(.9+.1*Math.sin(t*3+k));c.scale.setScalar(Math.max(.001,s));c.rotation.y=Math.sin(t*2+k)*.5;c.rotation.x=0});
    ren.render(sc,cam);if(t>4.3&&done){const f=done;done=null;f()}}
  return {
    play(cb){size();done=cb;run=true;t0=performance.now();cancelAnimationFrame(raf);raf=requestAnimationFrame(frame)},
    stop(){run=false;cancelAnimationFrame(raf)}}}
window.End3D={make};
