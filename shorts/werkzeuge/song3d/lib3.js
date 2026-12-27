import * as T from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {GTAOPass} from 'three/addons/postprocessing/GTAOPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {kopf} from './kopf.js';
export {T};export const W=1080,H=1920;
export const ren=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
ren.setSize(W,H);ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFSoftShadowMap;ren.toneMapping=T.ACESFilmicToneMapping;ren.toneMappingExposure=1.05;document.body.appendChild(ren.domElement);
const env=new T.PMREMGenerator(ren).fromScene(new RoomEnvironment(),.04).texture;
let comp,rp,ao,bl;
export function zeig(s,cam){if(!s.userData.env){s.userData.env=1;s.environment=env;s.environmentIntensity=s.userData.ei??.42}
 if(!comp){const rt=new T.WebGLRenderTarget(W,H,{samples:4,type:T.HalfFloatType});comp=new EffectComposer(ren,rt);rp=new RenderPass(s,cam);comp.addPass(rp);ao=new GTAOPass(s,cam,W/2,H/2);ao.blendIntensity=.9;ao.updateGtaoMaterial({radius:.38,distanceExponent:1.4,thickness:1,scale:1.15,samples:8,screenSpaceRadius:false});comp.addPass(ao);bl=new UnrealBloomPass(new T.Vector2(W/4,H/4),.13,.4,1.0);comp.addPass(bl);comp.addPass(new OutputPass())}
 rp.scene=ao.scene=s;rp.camera=ao.camera=cam;comp.render()}
const mc={};
export const mat=(c,o={})=>{const k=c+JSON.stringify(o);return mc[k]??=new T.MeshStandardMaterial({color:c,roughness:.72,flatShading:false,...o})};
export const glow=(c,i=1.6)=>mat(c,{emissive:c,emissiveIntensity:i});
export const mesh=(g,c,p=[0,0,0],r=[0,0,0])=>{const m=new T.Mesh(g,typeof c==='object'?c:mat(c));m.position.set(...p);m.rotation.set(...r);m.castShadow=m.receiveShadow=true;return m};
export const box=(w,h,d,c,p,r)=>{const q=Math.min(w,h,d);return mesh(q>.05&&Math.max(w,h,d)<12?new RoundedBoxGeometry(w,h,d,3,Math.min(.05,q*.3)):new T.BoxGeometry(w,h,d),c,p,r)};
export const cyl=(a,b,h,c,p,r,n=28)=>mesh(new T.CylinderGeometry(a,b,h,Math.max(n,24)),c,p,r);
export const sph=(r,c,p,n=1)=>mesh(new T.SphereGeometry(r,28,20),c,p);
export const cap=(r,l,c,p,ro)=>mesh(new T.CapsuleGeometry(r,l,8,22),c,p,ro);
export const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));export const ez=x=>{x=cl(x);return x*x*(3-2*x)};export const lerp=(a,b,t)=>a+(b-a)*t;
export const back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
export function rng(s){return()=>{s=(s*16807)%2147483647;return s/2147483647}}
export function scene(bg,fog=[14,45]){const s=new T.Scene();s.background=new T.Color(bg);s.fog=new T.Fog(bg,...fog);return s}
export function light(s,{sky=0xbfd4ff,ground=0x30243a,hemi=1.1,sun=0xffe2b8,si=3,sp=[4,9,6]}={}){s.add(new T.HemisphereLight(sky,ground,hemi*.55));const l=new T.DirectionalLight(sun,si);l.position.set(...sp);l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-7,right:7,top:9,bottom:-5,near:.5,far:40});l.shadow.radius=5;l.shadow.bias=-.0004;l.shadow.normalBias=.025;s.add(l);const v=new T.DirectionalLight(0xfff0e0,.75);v.position.set(-1.5,2.5,9);s.add(v);const r=new T.DirectionalLight(0xcfe0ff,1.7);r.position.set(-5,5,-7);s.add(r);return l}
const falten=(ge,k,f,sd=1)=>{const p=ge.attributes.position;ge.computeVertexNormals();const n=ge.attributes.normal.clone();for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),a=Math.atan2(x,z);const d=k*(Math.sin(y*f+Math.sin(a*2+sd)*1.6+sd)*.7+Math.sin(y*f*2.1-a*3+sd*2)*.3);p.setXYZ(i,x+n.getX(i)*d,y,z+n.getZ(i)*d)}ge.computeVertexNormals();return ge};
export function figur(o={}){o={top:0x2747d9,pants:0x1b1d2a,skin:0x8a5a3c,shoe:0xf4f4f6,sohle:0xffffff,ac:0xe9b93a,haar:0x1a120e,innen:0,kette:1,hautAnz:0,ansatz:[[0,.63],[.46,.63],[.58,.59],[.72,.42],[.92,.27],[1.10,.06],[1.45,-.02]],fade:.35,dick:.022,breit:.262,bart:0,bartdick:.012,bartdichte:.93,luecke:0,braue:1,lid:-.42,...o};
 const S=(c,x={})=>new T.MeshPhysicalMaterial({color:c,roughness:.78,sheen:.6,sheenRoughness:.6,sheenColor:new T.Color(c).lerp(new T.Color(0xffffff),.35),...x}),jm=S(o.top,o.leder?{roughness:.38,clearcoat:.35,clearcoatRoughness:.35,sheen:0}:{}),pm=S(o.pants),hm=new T.MeshPhysicalMaterial({color:o.skin,roughness:.6}),gm=new T.MeshPhysicalMaterial({color:o.ac,metalness:1,roughness:.2}),rib=S(new T.Color(o.top).multiplyScalar(.72).getHex());
 const g=new T.Group(),b=new T.Group();g.add(b);b.position.y=1;
 const lat=P=>new T.LatheGeometry(new T.SplineCurve(P.map(q=>new T.Vector2(...q))).getPoints(46),56);
 const to=mesh(falten(lat([[.27,-.02],[.315,.06],[.32,.22],[.335,.42],[.345,.58],[.325,.68],[.235,.775],[.13,.815]]),.006,20,2),jm);to.scale.z=.70;b.add(to);
 const saum=mesh(new T.TorusGeometry(.278,.045,14,48),rib,[0,.015,0],[Math.PI/2,0,0]);saum.scale.set(1,.72,1.5);b.add(saum);
 if(o.innen){const f=mesh(lat([[.20,0],[.318,.10],[.325,.25],[.342,.45],[.362,.58],[.338,.70],[.24,.785],[.14,.83]]),S(o.innen));const pg=new T.LatheGeometry(new T.SplineCurve([[.27,.02],[.322,.1],[.328,.25],[.345,.45],[.353,.58],[.332,.685],[.24,.783],[.15,.83]].map(q=>new T.Vector2(...q))).getPoints(40),24,-.42,.84);f.geometry=pg;f.material.side=T.DoubleSide;f.scale.z=.712;b.add(f);
  for(const q of[-1,1]){const P=[[.1,.03],[.13,.25],[.14,.45],[.135,.60],[.12,.70],[.10,.77]].map(([x,y])=>{const R=kurv([[.03,.28],[.25,.331],[.45,.35],[.6,.352],[.7,.33],[.77,.27]],y);return new T.Vector3(q*x,y,Math.sqrt(Math.max(0,R*R-x*x))*.72+.006)});b.add(mesh(new T.TubeGeometry(new T.CatmullRomCurve3(P),30,.011,8),o.zip?gm:rib))}}
 const kr=mesh(new T.TorusGeometry(.155,.042,14,40),rib,[0,.80,0],[Math.PI/2-.12,0,0]);kr.scale.set(1,.86,1.25);b.add(kr);
 const hang=(w,h,r)=>{const P=[];for(let i=0;i<=30;i++){const a=-Math.PI*.5+Math.PI*i/30,x=Math.sin(a)*w,y=.80-h*Math.cos(a)**.8,R=kurv([[.3,.334],[.45,.35],[.6,.352],[.7,.33],[.8,.24]],y);P.push(new T.Vector3(x,y,Math.sqrt(Math.max(.002,R*R-x*x))*.72+.018))}return new T.CatmullRomCurve3(P)};
 if(o.kette){const n=Math.round(o.kette);for(let j=0;j<Math.max(1,n);j++){const cu=hang(.15+j*.02,.20+j*.13),m=46+j*14;for(let i=0;i<m;i++){const e=mesh(new T.TorusGeometry(.0135,.0055,6,12),gm);cu.getPoint(i/(m-1),e.position);e.lookAt(e.position.clone().add(cu.getTangent(i/(m-1))));e.rotateY(Math.PI/2);if(i%2)e.rotateX(Math.PI/2);b.add(e)}if(j==n-1&&o.anh){const q=cu.getPoint(.5);b.add(mesh(new T.CylinderGeometry(.05,.05,.018,32),gm,[q.x,q.y-.055,q.z+.008],[Math.PI/2,0,0]),mesh(new T.CylinderGeometry(.032,.032,.022,32),new T.MeshPhysicalMaterial({color:0xffffff,roughness:.05,clearcoat:1,metalness:.4}),[q.x,q.y-.055,q.z+.010],[Math.PI/2,0,0]))}}}
 const head=new T.Group();head.position.y=.86;head.scale.setScalar(1.16);b.add(head);head.add(mesh(new T.CylinderGeometry(.093,.115,.2,30),hm,[0,.0,-.01]));
 const K=kopf(o);head.add(K);const mund=new T.Group();head.add(mund);
 const hand=s=>{const h=new T.Group();const p=mesh(new T.SphereGeometry(.075,22,16),hm);p.scale.set(.62,1,.95);h.add(p);for(let i=0;i<4;i++)h.add(cap(.0205,.06,hm,[-.012*s,-.085+Math.abs(i-1.4)*.008,.047-i*.031],[.05*(1.5-i),0,.16*s]));h.add(cap(.023,.05,hm,[-.022*s,-.02,.075],[-.75,0,.2*s]));return h};
 const arm=s=>{const a=new T.Group();a.position.set(.292*s,.655,0);b.add(a);a.add(mesh(falten(new T.CapsuleGeometry(.116,.23,12,30),.006,34,s),jm,[.045*s,-.13,0],[0,0,.10*s]));const f=new T.Group();f.position.set(.062*s,-.355,0);a.add(f);const u=falten(new T.CylinderGeometry(.103,.078,.30,30,18),.008,44,s+3);f.add(mesh(new T.SphereGeometry(.105,24,18),jm),mesh(u,jm,[0,-.15,0]),mesh(new T.TorusGeometry(.064,.024,12,30),rib,[0,-.305,0],[Math.PI/2,0,0]));if(o.uhr&&s>0)f.add(mesh(new T.TorusGeometry(.062,.012,10,30),gm,[0,-.335,0],[Math.PI/2,0,0]));const hd=hand(s);hd.position.y=-.395;hd.scale.setScalar(1.12);f.add(hd);const fake=f.children[1];f.children[1]=f.children[f.children.length-1];f.children[f.children.length-1]=fake;return{a,f}};
 const leg=s=>{const a=new T.Group();a.position.set(.145*s,.02,0);b.add(a);a.add(mesh(falten(new T.CapsuleGeometry(.135,.27,12,30),.006,26,s),pm,[0,-.22,0]));const f=new T.Group();f.position.y=-.47;a.add(f);f.add(mesh(new T.SphereGeometry(.122,24,18),pm),mesh(falten(new T.CylinderGeometry(.122,.092,.36,30,18),.010,36,s+5),pm,[0,-.18,0]));const sh=new T.Group();sh.position.set(0,-.46,.05);f.add(sh);const sm=S(o.shoe,{roughness:.45}),so=mat(o.sohle,{roughness:.5});const ob=mesh(new T.SphereGeometry(.12,28,20),sm,[0,.03,.075]);ob.scale.set(.92,.62,1.25);const he=mesh(new T.SphereGeometry(.105,24,18),sm,[0,.055,-.055]);he.scale.set(.92,.95,1);const bo=mesh(new T.CapsuleGeometry(.112,.13,8,26),so,[0,-.022,.03],[Math.PI/2,0,0]);bo.scale.set(1.02,1.0,.36);sh.add(ob,he,bo);for(let i=0;i<3;i++)sh.add(cap(.007,.075,so,[0,.098-i*.014,.055+i*.038],[0,0,Math.PI/2]));return{a,f}};
 const R={g,b,head,mund,K,blick:K.userData.blick,L:arm(1),R:arm(-1),lL:leg(1),lR:leg(-1)};
 R.geh=(p,k=1)=>{const s=Math.sin(p);R.lL.a.rotation.x=-s*.7*k;R.lR.a.rotation.x=s*.7*k;R.lL.f.rotation.x=Math.max(0,Math.sin(p-1.2+Math.PI))*1.1*k;R.lR.f.rotation.x=Math.max(0,Math.sin(p-1.2))*1.1*k;R.L.a.rotation.set(s*.7*k,0,.1);R.R.a.rotation.set(-s*.7*k,0,-.1);R.L.f.rotation.x=R.R.f.rotation.x=-.7*k;b.position.y=1+Math.abs(Math.cos(p))*.05*k};
 R.arme=(x,z,f=0)=>{R.L.a.rotation.set(x,0,z);R.R.a.rotation.set(x,0,-z);R.L.f.rotation.x=R.R.f.rotation.x=f};
 R.hocke=k=>{b.position.y=1-.42*k;for(const l of[R.lL,R.lR]){l.a.rotation.x=-1.05*k;l.f.rotation.x=1.75*k}};
 return R}
const kurv=(P,x)=>{if(x<=P[0][0])return P[0][1];for(let i=1;i<P.length;i++)if(x<=P[i][0]){const[a,c]=P[i-1],[d,e]=P[i];return c+(e-c)*(x-a)/(d-a)}return P[P.length-1][1]};
export function welle(n,w,h,col,seed,y=0){const r=rng(seed),g=new T.Group();for(let i=0;i<n;i++){const x=(r()-.5)*w,z=-r()*h-5,hh=2+r()*9;const m=box(1+r()*1.6,hh,1+r(),col[(r()*col.length)|0],[x,y+hh/2,z]);g.add(m);for(let k=0;k<hh*1.4;k++)if(r()<.62)g.add(box(.2,.26,.05,glow([0xffc35c,0xff5fa2,0x59d8ff][(r()*3)|0],1.3),[x+(r()-.5)*.8,y+.6+k*.65,z+m.geometry.parameters.depth/2+.02]))}return g}
export function punkte(n,c,size=.05,op=1){const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(n*3),3));const p=new T.Points(g,new T.PointsMaterial({color:c,size,transparent:true,opacity:op}));p.frustumCulled=false;return p}
const hud=document.createElement('canvas');hud.width=W;hud.height=H;hud.style.cssText='position:fixed;left:0;top:0';document.body.appendChild(hud);const X=hud.getContext('2d');
export function text(s,y,size,{c='#fff',sc=1,a=1,bg}={}){if(!s||a<=0||window.OHNE)return;X.save();X.globalAlpha=a;X.translate(W/2,y);X.scale(sc,sc);X.font=`800 ${size}px "Inter Display","Inter"`;X.textAlign='center';X.textBaseline='middle';const w=X.measureText(s).width;if(bg){X.fillStyle=bg;X.beginPath();X.roundRect(-w/2-34,-size*.68,w+68,size*1.36,size*.34);X.fill()}else{X.lineJoin='round';X.strokeStyle='rgba(8,8,20,.95)';X.lineWidth=size*.17;X.strokeText(s,0,0)}X.fillStyle=c;X.fillText(s,0,0);X.restore()}
export function schild(n,s,t,ab=3.2){text(n+' · '+s,1530,46,{c:'#ffd23f',a:cl(t*6)*cl((ab-t)*4)})}
export function run(DUR,draw){window.DUR=DUR;window.frame=t=>{X.clearRect(0,0,W,H);draw(t);const f=X.createRadialGradient(W/2,H/2,H*.33,W/2,H/2,H*.62);f.addColorStop(0,'rgba(0,0,0,0)');f.addColorStop(1,'rgba(0,0,0,.42)');X.globalCompositeOperation='destination-over';X.fillStyle=f;X.fillRect(0,0,W,H);X.globalCompositeOperation='source-over'};window.X=X;window.ready=true}
export function flash(a){if(a>0){X.fillStyle=`rgba(255,255,255,${a})`;X.fillRect(0,0,W,H)}}
