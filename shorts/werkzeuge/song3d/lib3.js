import * as T from './three.module.js';
export {T};
export const W=1080,H=1920;
export const ren=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
ren.setSize(W,H);ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFSoftShadowMap;ren.toneMapping=T.ACESFilmicToneMapping;ren.toneMappingExposure=1.15;
document.body.appendChild(ren.domElement);
const mc={};
export const mat=(c,o={})=>{const k=c+JSON.stringify(o);return mc[k]??=new T.MeshStandardMaterial({color:c,roughness:.75,flatShading:true,...o})};
export const glow=(c,i=1.6)=>mat(c,{emissive:c,emissiveIntensity:i});
export const mesh=(g,c,p=[0,0,0],r=[0,0,0])=>{const m=new T.Mesh(g,typeof c==='object'?c:mat(c));m.position.set(...p);m.rotation.set(...r);m.castShadow=m.receiveShadow=true;return m};
export const box=(w,h,d,c,p,r)=>mesh(new T.BoxGeometry(w,h,d),c,p,r);
export const cyl=(a,b,h,c,p,r,n=12)=>mesh(new T.CylinderGeometry(a,b,h,n),c,p,r);
export const sph=(r,c,p,n=1)=>mesh(new T.IcosahedronGeometry(r,n),c,p);
export const cap=(r,l,c,p,ro)=>mesh(new T.CapsuleGeometry(r,l,3,10),c,p,ro);
export const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
export const ez=x=>{x=cl(x);return x*x*(3-2*x)};
export const lerp=(a,b,t)=>a+(b-a)*t;
export const back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
export function rng(s){return()=>{s=(s*16807)%2147483647;return s/2147483647}}
export function scene(bg,fog=[14,45]){const s=new T.Scene();s.background=new T.Color(bg);s.fog=new T.Fog(bg,...fog);return s}
export function light(s,{sky=0xbfd4ff,ground=0x30243a,hemi=1.1,sun=0xffe2b8,si=3,sp=[4,9,6]}={}){s.add(new T.HemisphereLight(sky,ground,hemi));const l=new T.DirectionalLight(sun,si);l.position.set(...sp);l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-9,right:9,top:12,bottom:-6,near:.5,far:40});l.shadow.bias=-.0006;l.shadow.normalBias=.03;s.add(l);const v=new T.DirectionalLight(0xfff0e0,.9);v.position.set(0,2.5,9);s.add(v);return l}
// Eigene Figur: Hoodie mit Kapuze, Sonnenbrille; bewusst keine echte Person
export function figur({top=0x2747d9,pants=0x1b1d2a,skin=0x8a5a3c,shoe=0xffffff,ac=0xffd23f,haar=0,bart=0,brille='balken'}={}){
 const g=new T.Group(),b=new T.Group();g.add(b);b.position.y=1.0;
 const torso=mesh(new T.CylinderGeometry(.36,.3,.82,8),top,[0,.42,0]);torso.scale.z=.68;b.add(torso);
 b.add(box(.3,.2,.06,new T.Color(top).multiplyScalar(.75).getHex(),[0,.2,.2]));
 b.add(mesh(new T.TorusGeometry(.2,.028,6,18),mat(ac,{metalness:.7,roughness:.3}),[0,.72,.07],[1.15,0,0]));
 b.add(sph(.06,mat(ac,{metalness:.7,roughness:.3}),[0,.55,.235]));
 const head=new T.Group();head.position.y=.92;b.add(head);
 head.add(cyl(.11,.13,.16,skin,[0,-.02,0]));
 const hd=mesh(new T.SphereGeometry(.3,14,12),mat(skin,{flatShading:false}),[0,.28,0]);hd.scale.set(.95,1.08,.95);head.add(hd);
 if(!haar){head.add(mesh(new T.SphereGeometry(.38,12,10,0,Math.PI*2,0,Math.PI*.62),mat(top,{side:T.DoubleSide}),[0,.3,-.07],[-.55,0,0]))}
 else{const hm=mat(haar,{flatShading:false,roughness:.95});const h=mesh(new T.SphereGeometry(.315,18,12,0,Math.PI*2,0,Math.PI*.46),hm,[0,.305,-.025],[-.24,0,0]);h.scale.set(.97,1.08,1);head.add(h);
  for(const q of[-1,1]){head.add(sph(.06,mat(skin,{flatShading:false}),[.29*q,.27,0],2));head.add(box(.13,.03,.03,hm,[.105*q,.42,.262],[0,0,-.12*q]))}
  if(bart){const pts=mesh(new T.SphereGeometry(.302,20,10,Math.PI*1.02,Math.PI*.96,Math.PI*.60,Math.PI*.36),mat(haar,{flatShading:false,roughness:.95,side:T.DoubleSide}),[0,.285,.0],[0,Math.PI,0]);pts.scale.set(.965,1.13*bart,.985);head.add(pts);head.add(box(.2,.032,.03,hm,[0,.215,.275]))}}
 if(brille=='gitter'){const m=mat(0xf4f7ff,{roughness:.35});for(const q of[-1,1]){head.add(box(.24,.022,.04,m,[.13*q,.40,.29]),box(.24,.022,.04,m,[.13*q,.26,.29]),box(.022,.16,.04,m,[.24*q,.33,.29]),box(.022,.16,.04,m,[.02*q,.33,.29]));for(let i=1;i<5;i++)head.add(box(.22,.013,.04,m,[.13*q,.26+i*.028,.29]));head.add(box(.02,.02,.3,m,[.27*q,.35,.15]));head.add(box(.2,.13,.01,mat(0x0b0b12),[.13*q,.33,.272]))}}
 else if(brille=='balken')head.add(box(.5,.13,.07,mat(0x0b0b12,{roughness:.2,metalness:.4}),[0,.32,.27]));
 else for(const q of[-1,1]){const w=sph(.052,mat(0xffffff,{flatShading:false}),[.105*q,.335,.262],2);w.scale.z=.45;head.add(w,sph(.028,mat(0x1a0f0a,{flatShading:false}),[.105*q,.333,.285],2))}
 const mund=box(.13,.03,.03,0x8a3f36,[0,.155,.285]);head.add(mund);
 const arm=s=>{const a=new T.Group();a.position.set(.42*s,.72,0);b.add(a);a.add(cap(.105,.28,top,[0,-.2,0]));const f=new T.Group();f.position.y=-.42;a.add(f);f.add(cap(.09,.24,top,[0,-.15,0]));f.add(sph(.11,mat(skin,{flatShading:false}),[0,-.38,0],2));return{a,f}};
 const leg=s=>{const a=new T.Group();a.position.set(.17*s,.02,0);b.add(a);a.add(cap(.135,.28,pants,[0,-.24,0]));const f=new T.Group();f.position.y=-.47;a.add(f);f.add(cap(.115,.26,pants,[0,-.2,0]));f.add(box(.22,.14,.4,shoe,[0,-.45,.07]));return{a,f}};
 const R={g,b,head,mund,L:arm(1),R:arm(-1),lL:leg(1),lR:leg(-1)};
 R.geh=(p,k=1)=>{const s=Math.sin(p);R.lL.a.rotation.x=-s*.7*k;R.lR.a.rotation.x=s*.7*k;R.lL.f.rotation.x=Math.max(0,Math.sin(p-1.2+Math.PI))*1.1*k;R.lR.f.rotation.x=Math.max(0,Math.sin(p-1.2))*1.1*k;R.L.a.rotation.x=s*.7*k;R.R.a.rotation.x=-s*.7*k;R.L.f.rotation.x=R.R.f.rotation.x=-.7*k;b.position.y=1+Math.abs(Math.cos(p))*.05*k};
 R.arme=(x,z,f=0)=>{R.L.a.rotation.set(x,0,z);R.R.a.rotation.set(x,0,-z);R.L.f.rotation.x=R.R.f.rotation.x=f};
 R.hocke=k=>{b.position.y=1-.42*k;for(const l of[R.lL,R.lR]){l.a.rotation.x=-1.05*k;l.f.rotation.x=1.75*k}};
 return R}
export function welle(n,w,h,col,seed,y=0){const r=rng(seed),g=new T.Group();for(let i=0;i<n;i++){const x=(r()-.5)*w,z=-r()*h-5,hh=2+r()*9;const m=box(1+r()*1.6,hh,1+r(),col[(r()*col.length)|0],[x,y+hh/2,z]);g.add(m);for(let k=0;k<hh*1.4;k++)if(r()<.62)g.add(box(.2,.26,.05,glow([0xffc35c,0xff5fa2,0x59d8ff][(r()*3)|0],1.3),[x+(r()-.5)*.8,y+.6+k*.65,z+m.geometry.parameters.depth/2+.02]))}return g}
export function punkte(n,c,size=.05,op=1){const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(n*3),3));const p=new T.Points(g,new T.PointsMaterial({color:c,size,transparent:true,opacity:op}));p.frustumCulled=false;return p}
const hud=document.createElement('canvas');hud.width=W;hud.height=H;hud.style.cssText='position:fixed;left:0;top:0';document.body.appendChild(hud);const X=hud.getContext('2d');
export function text(s,y,size,{c='#fff',sc=1,a=1,bg}={}){if(!s||a<=0)return;X.save();X.globalAlpha=a;X.translate(W/2,y);X.scale(sc,sc);X.font=`800 ${size}px "Inter Display","Inter"`;X.textAlign='center';X.textBaseline='middle';const w=X.measureText(s).width;if(bg){X.fillStyle=bg;X.beginPath();X.roundRect(-w/2-34,-size*.68,w+68,size*1.36,size*.34);X.fill()}else{X.lineJoin='round';X.strokeStyle='rgba(8,8,20,.95)';X.lineWidth=size*.17;X.strokeText(s,0,0)}X.fillStyle=c;X.fillText(s,0,0);X.restore()}
export function run(DUR,draw){window.DUR=DUR;window.frame=t=>{X.clearRect(0,0,W,H);draw(t);const f=X.createRadialGradient(W/2,H/2,H*.33,W/2,H/2,H*.62);f.addColorStop(0,'rgba(0,0,0,0)');f.addColorStop(1,'rgba(0,0,0,.42)');X.globalCompositeOperation='destination-over';X.fillStyle=f;X.fillRect(0,0,W,H);X.globalCompositeOperation='source-over'};window.X=X;window.ready=true}
export function flash(a){if(a>0){X.fillStyle=`rgba(255,255,255,${a})`;X.fillRect(0,0,W,H)}}
