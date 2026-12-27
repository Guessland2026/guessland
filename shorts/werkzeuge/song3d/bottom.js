import {T,ren,zeig,scene,light,figur,box,cyl,sph,mesh,mat,glow,welle,punkte,cl,ez,lerp,back,rng,text,run,schild,flash,W,H} from './lib3.js';
import {rolle} from './cast.js';
const BAR=60/86*4,B=BAR/4,DUR=8*BAR,HF=4.4,cam=new T.PerspectiveCamera(44,W/H,.1,160);
const s=scene(0x0b0d22,[22,75]);const sonne=light(s,{sky:0xa9b8ff,ground:0x5a3a55,hemi:.75,sun:0xffd9a8,si:.9,sp:[5,40,9]});
const f=rolle('drake');s.add(f.g);
const N=['FLOOR -1','FLOOR 1','FLOOR 10','FLOOR 25','FLOOR 50','FLOOR 100'],WC=[0x3b4038,0x8a4b32,0xc99a3a,0x2f6f7d,0x5a2f7d,0],FC=[0x2c302b,0x5b3526,0x7d5c2a,0x274c57,0x3d2257,0x2a2c44];
const mov=[];
for(let i=0;i<6;i++){const y=i*HF,g=new T.Group();g.position.y=y;s.add(g);
 // Boden mit Schacht in der Mitte
 g.add(box(3.4,.25,6,FC[i],[-2.75,-.125,-1.6]),box(3.4,.25,6,FC[i],[2.75,-.125,-1.6]),box(2.1,.25,3,FC[i],[0,-.125,-3.1]));
 g.add(box(9,.06,.1,glow(0xffcf4a,.9),[0,-.1,1.42]));
 if(i<5){g.add(box(9,HF,.2,WC[i],[0,HF/2,-4.5]),box(.2,HF,6,WC[i],[-4.4,HF/2,-1.6]),box(.2,HF,6,WC[i],[4.4,HF/2,-1.6]));const p=new T.PointLight(0xfff0dc,30,9);p.position.set(0,HF-.9,.2);g.add(p)}
 for(const x of[-1.06,1.06])g.add(box(.08,HF,.08,mat(0xaab2c8,{metalness:.8,roughness:.3}),[x,HF/2,-1.3]));}
const at=(i,...m)=>m.forEach(o=>{o.position.y+=i*HF;s.add(o)});
// -1 Keller: Rohre, Pfütze, Eimer, tropfen
for(let k=0;k<4;k++)at(0,cyl(.11,.11,8.6,[0x9a5b3a,0x6d7a80][k%2],[0,2.7+k*.33,-4.2+k*.1],[0,0,Math.PI/2]));
at(0,cyl(.7,.7,2,0x7a3f2a,[-3.2,1,-3.4],[0,0,0],14),cyl(.12,.12,2,0x7a3f2a,[-3.2,2.9,-3.4]),sph(.12,glow(0xff7a2e,2),[-3,.9,-2.68]),cyl(.3,.24,.45,0x3f8fd0,[1.9,.25,-.1]),cyl(.9,.9,.02,mat(0x6fb0d8,{roughness:.1,metalness:.3}),[-1.9,.02,-.3],[0,0,0],18));for(let k=0;k<5;k++)at(0,box(.8,.7,.7,0x9c7448,[2.6+(k%2)*.85,.35+Math.floor(k/2)*.7,-3.4]));
const mop=new T.Group();mop.add(cyl(.035,.035,1.9,0xd8b98a,[0,.95,0]),cyl(.24,.32,.2,0xe9edf5,[0,.1,0],[0,0,0],9));s.add(mop);
// 1 Laden
for(let r=0;r<3;r++){at(1,box(3,.08,.5,0x5b3526,[-2.8,.9+r*.9,-4.1]),box(3,.08,.5,0x5b3526,[2.8,.9+r*.9,-4.1]));for(let k=0;k<7;k++)for(const q of[-1,1])at(1,box(.3,.5,.3,[0xff5d4d,0xffd23f,0x4dc3ff,0x6ddf7a][(k+r+(q>0))%4],[q*2.8-1.2+k*.4,1.2+r*.9,-4.1]))}
// 10 Küche
at(2,box(3,1,.9,0xe8edf2,[-2.8,.5,-3.8]),box(3,1,.9,0xe8edf2,[2.8,.5,-3.8]),cyl(.35,.35,.45,0xb5bcc9,[-3,1.25,-3.7]),cyl(.28,.28,.35,0xe2572b,[-2,1.2,-3.7]),box(1,.9,.8,0x40444f,[3,1.45,-3.8]),box(.7,.5,.05,glow(0xff9a3c,1.4),[3,1.45,-3.38]));for(let k=0;k<5;k++)at(2,cyl(.3,.05,.3,0xffffff,[-1+k*.5,3,-4.2]));
// 25 Büro
for(const q of[-1,1]){at(3,box(2,.1,1,0xe9dcc4,[q*2.9,1,-2.8]),box(.1,1,.9,0xe9dcc4,[q*2.1,.5,-2.8]),box(1,.65,.06,0x15161f,[q*2.9,1.55,-3]),box(.9,.55,.04,glow(0x59d8ff,1.3),[q*2.9,1.55,-2.96]))}for(let k=0;k<4;k++)at(3,box(1.3,1.7,.05,glow(0xffb56b,.7),[-3+k*2,2.5,-4.37]));
// 50 Studio
at(4,box(3.6,.9,1,0x1b1228,[0,.45,-3.7]));for(let k=0;k<14;k++)at(4,box(.08,.08+.3*(k%3),.05,glow([0x5dff9b,0xffe14d,0xff5a7a][k%3],1.6),[-1.5+k*.23,1.05,-3.3]));for(const q of[-1,1])at(4,box(1.1,2.2,.8,0x141019,[q*3.2,1.1,-3.8]));const wo=[];for(const q of[-1,1])for(const yy of[.7,1.6]){const w=cyl(.36,.36,.1,0x55406e,[q*3.2,yy,-3.35],[Math.PI/2,0,0],18);at(4,w);wo.push(w)}
// Dach + Skyline + Feuerwerk
const sk=welle(46,60,16,[0x1c2148,0x272a5a,0x352a5e],7,5*HF-9);sk.position.z=-6;s.add(sk);
for(const q of[-1,1]){at(5,box(3.2,.9,.12,mat(0x8fc9ff,{transparent:true,opacity:.35}),[q*2.8,.45,-4.5]),cyl(.05,.05,3,0xaab2c8,[q*3.9,1.5,-4]))}for(let k=0;k<13;k++)at(5,sph(.09,glow([0xffcf4a,0xff6fa8,0x6fe3ff][k%3],2.4),[-3.9+k*.65,3-.55*Math.sin(k/12*Math.PI),-4]));
const gast=[-3.3,-2.1,2.1,3.3].map((x,i)=>{const q=figur({top:[0xd8344a,0x2fae8a,0x3a6df0,0xf0a02f][i],skin:[0x6b432d,0xe0ac86,0x8a5a3c,0xc98f68][i],haar:[0x1a120e,0x5a3a20,0x1a120e,0x2a1a12][i],brille:'augen'});q.g.position.set(x,5*HF,-2.9+(i%3?.5:0));s.add(q.g);return q});
const lift=new T.Group();lift.add(box(1.95,.14,2.2,mat(0xffcf4a,{metalness:.5,roughness:.4}),[0,-.07,0]),box(1.95,.05,.05,glow(0xffffff,1.5),[0,.0,1.1]));lift.position.z=.05;s.add(lift);
const pl=new T.PointLight(0xffe0b8,14,7);s.add(pl);
const fw=[...Array(7)].map((_,i)=>{const p=punkte(170,[0xffcf4a,0xff5fa2,0x59d8ff,0x8dff7a,0xffffff,0xff8a3c,0xb48bff][i],.24);s.add(p);return{p,t:6*BAR+.05+i*B*1.05,x:(i%2?1:-1)*(1.6+(i*1.7)%4.4),y:5*HF+6.5+(i*2.3)%5}});
const puls=t=>Math.exp(-((t%B)/B)*4);
// Fahrplan: 2 Takte Keller, 4 Takte je ein Stockwerk mit Ruck auf jede Eins, ab Takt 6 Dach
const hoehe=t=>{if(t<2*BAR)return 0;const x=(t-2*BAR)/(BAR*.8);return Math.min(5,Math.floor(x)+ez((x%1)*1.7))*HF};
s.add(sonne.target);function draw(t){const y=hoehe(t),i=Math.min(5,Math.round(y/HF)),pu=puls(t),top=t>6*BAR,u=t-6*BAR;lift.position.y=y+.01;sonne.position.set(2.5,y+3.6,8);sonne.target.position.set(0,y+1.2,0);f.g.position.set(0,y,.05);pl.position.set(.8,y+2.6,2.4);
 if(t<2*BAR-.35){const m=Math.sin(t/B*Math.PI);f.arme(-.75,.05,-.85);f.L.a.rotation.z=-.15+m*.2;f.R.a.rotation.z=.15+m*.2;f.b.rotation.set(.16,m*.22,0);f.head.rotation.set(.3,m*.1,0);f.geh(0,0);f.arme(-.7,-.12,-.8);mop.visible=true;mop.position.set(m*.45+.32,0,.95);mop.rotation.set(-.3,0,m*.16-.1)}
 else if(!top){mop.visible=t<2*BAR+.1;mop.rotation.z=lerp(0,-1.5,ez((t-2*BAR+.35)*3));f.b.rotation.set(0,Math.sin(t*2)*.18,0);f.geh(0,0);f.b.position.y=1-pu*.05;f.arme(-.25-pu*.25,.18,-1.0);f.head.rotation.set(pu*.16-.08,Math.sin(t*1.7)*.25,0)}
 else{f.b.rotation.set(0,Math.sin(u*2.2)*.15,0);const k=back(u/.45);f.geh(0,0);f.b.position.y=1+Math.abs(Math.sin(t/B*Math.PI))*.14;f.arme(-2.75*k,.38,-.2);f.head.rotation.set(-.2,0,0)}
 gast.forEach((q,j)=>{q.geh(0,0);q.b.position.y=1+Math.abs(Math.sin(t/B*Math.PI+j*.4))*.13;q.arme(-2.5+Math.sin(t/B*Math.PI*2+j)*.3,.35,-.4)});wo.forEach(w=>w.scale.set(1+pu*.16,1,1+pu*.16));
 fw.forEach((o,j)=>{const q=t-o.t;o.p.visible=q>0&&q<1.7;if(!o.p.visible)return;const r=rng(j*97+5),a=o.p.geometry.attributes.position,R=3.4*(1-Math.exp(-q*3));for(let k=0;k<170;k++){const th=r()*6.28,z=r()*2-1,h=Math.sqrt(1-z*z);a.setXYZ(k,o.x+Math.cos(th)*h*R,o.y+z*R-q*q*.7,-12+Math.sin(th)*h*R)}a.needsUpdate=true;o.p.material.opacity=cl(1.8-q*1.1)});
 const q=ez(u/(1.6*BAR)),z0=ez(t/(2*BAR));let sh=top?Math.exp(-u*5)*.1:0;cam.position.set(Math.sin(t*.5)*.7*(top?1-q:1)+Math.sin(t*71)*sh,y+lerp(1.9,2.9,top?q:0)+Math.cos(t*83)*sh,top?lerp(6.2,9.6,q):lerp(5.3,6.2,z0));cam.lookAt(0,y+lerp(1.62,3.5,top?q:0),-.3);cam.fov=44-pu;cam.updateProjectionMatrix();
 zeig(s,cam);if(top)flash(cl(.5-u*4));
 schild('DRAKE','STARTED FROM THE BOTTOM',t);text(N[i],300,150,{c:i==5?'#ffd23f':'#fff',sc:top?.75+.25*back(u/.25):1});
 text(top?'Remember where he started?':t<BAR?'Everyone starts somewhere.':t<2*BAR?'He starts here.':['','The shop.','The kitchen.','The office.','The studio.',''][i],1380,72);
}
run(DUR,draw);
