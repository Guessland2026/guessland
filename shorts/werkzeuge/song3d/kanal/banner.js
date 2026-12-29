import * as W from './mehr.js';import {wort,dj} from './gem.js';const {T,P,G,hier,mat,glow,box,cyl,sph,mesh}=W;
const s=new T.Scene(),c=new T.PerspectiveCamera(30,16/9,.05,140);W.himmel(s,0x1a0c60,0xff4f9a,{mitte:0x7a22d0,fog:[30,90]});W.licht(s,'club');W.sterne(s,260,-34);W.boden(s,'koernig',0x2a1c5a,{rauh:.25});
// Equalizer-Wand aus Bloecken
const E=[0x4ae8ff,0x7a6bff,0xff4f9a,0xff8a3a,0xffd23f];for(let i=0;i<41;i++){const X=(i-20)*.62,m=Math.abs(X)<3.1?.55:1,n=Math.round((3+5.5*Math.abs(Math.sin(i*1.37)+.45*Math.sin(i*.61+1)))*m)+1;for(let k=0;k<n;k++){const b=box(.52,.34,.3,glow(new T.Color(E[Math.min(4,k*5/9|0)]).multiplyScalar(.75).getHex(),.55),[X,1.0+k*.42,-4.4]);b.castShadow=false;s.add(b)}}
for(let i=0;i<11;i++){const k=W.kegel([0xff4fa8,0x4ad8ff,0xffd23f,0x9a6bff][i%4],12,1.5,.12);k.position.set(-12+i*2.4,11,-3.4);k.rotation.z=(i-5)*.08+(i%2?.2:-.2);s.add(k)}
s.add(box(16,.5,4.8,0x35206e,[0,.25,-1.2]));for(let i=0;i<53;i++){const b=sph(.075,glow([0xffd23f,0xff5fa8,0x5adfff][i%3],2),[-7.9+i*.304,.34,1.24]);b.castShadow=false;s.add(b)}
// Leuchtschild mit Namen, passt ganz in den am Handy sichtbaren Bereich
s.add(box(5.15,1.86,.16,mat(0x160a40,{roughness:.35}),[0,2.63,-.42]));const ra=(w,h,r,co,z)=>{const p=[];const e=(cx,cy,a0)=>{for(let i=0;i<=8;i++){const a=a0+i/8*Math.PI/2;p.push([cx+Math.cos(a)*r,cy+Math.sin(a)*r,0])}};e(w-r,h-r,0);e(-w+r,h-r,Math.PI/2);e(-w+r,-h+r,Math.PI);e(w-r,-h+r,Math.PI*1.5);p.push(p[0]);const m=mesh(new T.TubeGeometry(new T.CatmullRomCurve3(p.map(v=>new T.Vector3(...v)),false,'catmullrom',.1),300,.035,10),glow(co,2.2));m.castShadow=false;m.position.set(0,2.63,z);s.add(m)};ra(2.64,.98,.16,0x4ae8ff,-.32);
const F=[0xff3f8f,0xffc21f,0x24c8f0,0xff7a2a,0x3fd88a].map(k=>W.phys(k,{roughness:.2,clearcoat:1,emissive:k,emissiveIntensity:.22}));
const t=wort(s,'BLOCK HITS',.485,.26,F);t.position.set(0,2.74,-.22);
const u=wort(s,'FAMOUS SONGS AS 3D CARTOONS',.152,.03,[glow(0xffffff,.95)],.02,0);u.position.set(0,2.33,-.20);const v=wort(s,'3 NEW SONGS EVERY DAY',.152,.03,[glow(0xffd23f,1.15)],.02,0);v.position.set(0,2.03,-.20);
const pod=(x,z,co,h=.88)=>{s.add(cyl(.62,.68,h,0x2a1a66,[x,h/2+.0,z],[0,0,0],60));const r=mesh(new T.TorusGeometry(.63,.028,10,70),glow(co,2.2),[x,h,z],[Math.PI/2,0,0]);r.castShadow=false;s.add(r)};
const f=dj();s.add(f.g);pod(-3.18,.0,0xff4fa8);hier(f,-3.18,.0,.26,.88);P.steh(f,.4);f.L.a.rotation.set(-2.45,0,.55);f.L.f.rotation.x=-.35;f.greif('R',[-.34,1.18,.10],[-.8,-.5,.1]);f.b.rotation.z=.07;f.head.rotation.set(-.04,.08,-.08);f.sing(1);
const g=W.frau({skin:0x9a6444,haar:0x1a0e0a,kleid:0xff3d8a,frisur:'locken',laune:1,lid:-.5});s.add(g.g);pod(3.18,.0,0x4ae8ff);hier(g,3.18,.0,-.26,.88);P.steh(g,1.1);const mi=W.hmikro();W.halte(g,'R',mi,[-.10,.98,.38],[-.9,-.3,0],[.4,0,.2]);g.L.a.rotation.set(-2.4,0,.6);g.L.f.rotation.x=-.4;g.b.rotation.z=-.06;g.head.rotation.set(-.05,-.05,.08);g.sing(1);
[[-4.75,-.9,.35,1],[4.75,-.9,-.35,0],[-5.85,.0,.40,4],[5.85,.0,-.40,3],[-6.9,-.9,.45,5],[6.9,-.9,-.45,2]].forEach(([x,z,r,i],k)=>{const q=W.leute(i,{laune:1,grob:0});s.add(q.g);hier(q,x,z,r,.5);k%2?P.jubel(q,k*.37+.2,1):P.tanz(q,k*.41+.3,1.6,1);q.g.position.x=x;q.g.rotation.y=r;q.sing(.9)});
for(let i=0;i<30;i++){const r=W.rng(300+i*97);r();const n=i%3?W.note([0xffd23f,0x5adfff,0xff7ab8][i%3]):W.herz(.32,0xff3f7f);n.position.set((r()-.5)*19,4.4+r()*3.0,-1.8+r()*1.2);n.rotation.z=(r()-.5)*.8;n.scale.multiplyScalar(i%3?1.7:1);s.add(n)}
const pu=W.publikum(s,60,{x:19,z:[2.6,4.4],y:-1.45});pu(1.3,3);const ko=W.regnen(s,420,W.KONF,{x:20,y:9,z:[-3,2]});ko(2);
W.lampe(s,0xffe0c0,46,[0,4.6,4],12);W.lampe(s,0xff60b0,26,[-6,4,3],9);W.lampe(s,0x60d0ff,26,[6,4,3],9);
c.position.set(0,2.62,13.2);c.lookAt(0,2.62,0);c.userData.fokus=13.4;c.updateProjectionMatrix();
window.frame=()=>W.zeig(s,c);window.ready=true;
