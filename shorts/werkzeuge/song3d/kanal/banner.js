import * as W from './mehr.js';import {wort,dj} from './gem.js';const {T,P,G,hier,mat,glow,box,cyl,sph,mesh}=W;
const s=new T.Scene(),c=new T.PerspectiveCamera(30,16/9,.05,140);W.himmel(s,0x1a0f5a,0xff6aa0,{mitte:0x7a2ac8,fog:[30,80]});W.licht(s,'club');W.sterne(s,260,-34);W.boden(s,'koernig',0x2a1c5a,{rauh:.25});
W.skyline(s,{nacht:1,z:-26,n:44,b:84,hmin:3,hmax:8,farben:[0x1c1458,0x2a1460,0x141c5c]});
for(let i=0;i<13;i++){const k=W.kegel([0xff4fa8,0x4ad8ff,0xffd23f,0x9a6bff][i%4],12,1.6,.13);k.position.set(-13+i*2.17,11,-5);k.rotation.z=(i-6)*.07+(i%2?.18:-.18);s.add(k)}
s.add(box(15,.5,4.5,0x35206e,[0,.25,-1.2]));for(let i=0;i<49;i++){const b=sph(.075,glow([0xffd23f,0xff5fa8,0x5adfff][i%3],2),[-7.3+i*.304,.34,1.1]);b.castShadow=false;s.add(b)}
const F=[0xff3f8f,0xffc21f,0x24c8f0,0x8a5cff,0x3fd88a].map(k=>W.phys(k,{roughness:.22,clearcoat:1,emissive:k,emissiveIntensity:.16}));
const t=wort(s,'BLOCK HITS',.775,.36,F);t.position.set(0,2.66,-.3);
const u=wort(s,'YOUR FAVORITE SONGS AS 3D CARTOONS',.205,.05,[glow(0xffffff,.9)],.02,0);u.position.set(0,2.10,.10);s.add(box(7.15,.50,.10,mat(0x1c1048,{roughness:.4}),[0,2.20,-.05]));
const f=dj();s.add(f.g);
const A=[[-7.7,-.9,.45,1],[4.55,.0,-.35,3],[-6.2,-.7,.4,2],[6.2,-.7,-.4,7],[-8.6,-.4,.5,5],[8.6,-.4,-.5,4]].map(([x,z,r,i],k)=>{const q=W.leute(i,{laune:1,grob:0});s.add(q.g);hier(q,x,z,r,.5*(Math.abs(x)<7.4));P.tanz(q,k*.37+.2,1.6,k%2);q.g.position.x=x;q.g.rotation.y=r;q.sing(.8);return q});
hier(f,-4.6,.1,.38,.5);P.tanz(f,.35,1.6,1);f.g.position.x=-4.6;f.g.rotation.y=.38;f.sing(.85);
for(let i=0;i<26;i++){const r=W.rng(300+i*97);r();const n=i%3?W.note([0xffd23f,0x5adfff,0xff7ab8][i%3]):W.herz(.32,0xff3f7f);n.position.set((r()-.5)*19,4.2+r()*3.2,-1.8+r()*1.2);n.rotation.z=(r()-.5)*.8;n.scale.multiplyScalar(i%3?1.7:1);s.add(n)}
const pu=W.publikum(s,60,{x:19,z:[2.6,4.4],y:-1.35});pu(1.3,3);const ko=W.regnen(s,420,W.KONF,{x:20,y:9,z:[-3,2]});ko(2);
W.lampe(s,0xffd8a0,60,[0,5,4],14);W.lampe(s,0xff60b0,40,[-7,4,3],11);W.lampe(s,0x60d0ff,40,[7,4,3],11);
c.position.set(0,2.7,13.2);c.lookAt(0,2.62,0);c.userData.fokus=13.6;c.updateProjectionMatrix();
window.frame=()=>W.zeig(s,c);window.ready=true;
