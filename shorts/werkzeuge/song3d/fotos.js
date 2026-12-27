import {T,ren,scene,light,figur,box,cyl,sph,mesh,mat,glow,welle,punkte,cl,ez,lerp,back,rng,text,run,flash,W,H} from './lib3.js';
const BAR=60/136*4,B=BAR/4,S=2*BAR,DUR=12*BAR,cam=new T.PerspectiveCamera(42,W/H,.1,120);
const BB={top:0xf3ead6,pants:0x8a6b46,skin:0xc48f68,haar:0x1d120d,bart:.96,brille:'balken',ac:0xe8b93a};
function mann(){const f=figur(BB);const st=mat(0xe3bd6a,{roughness:1});f.head.add(cyl(.62,.66,.04,st,[0,.45,-.02],[-.06,0,0],24),mesh(new T.ConeGeometry(.33,.36,18),st,[0,.62,-.03],[-.06,0,0]),cyl(.335,.34,.06,0x7a3b22,[0,.49,-.025],[-.06,0,0],18));return f}
const P=(x,z,h,g)=>{for(let i=0;i<7;i++)g.add(cyl(.12,.15,h/7+.05,0x9a6b3f,[x+Math.sin(i*.28)*.5,(i+.5)*h/7,z],[0,0,-.12]));for(let i=0;i<8;i++){const a=i/8*6.28,b=mesh(new T.ConeGeometry(.3,2.1,4),0x2fa35a,[x+.52+Math.cos(a)*.95,h-.12,z+Math.sin(a)*.95],[0,0,0]);b.scale.z=.3;b.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),new T.Vector3(Math.cos(a),-.35,Math.sin(a)).normalize());g.add(b)}};
// Strand
const a1=scene(0x63c7f2,[22,60]);light(a1,{sky:0xd8f3ff,ground:0xf0cf94,hemi:1.3,sun:0xfff0c4,si:3.2});a1.add(box(60,.2,16,0xf2d79a,[0,-.1,2]),box(90,.1,60,mat(0x1fa6c9,{roughness:.2}),[0,-.12,-34]),sph(1.5,glow(0xffe27a,1.3),[4.5,10,-26],3));P(-2.7,-1.8,4.6,a1);P(3,-3,5.4,a1);for(let i=0;i<4;i++)a1.add(box(60,.03,.25,0xffffff,[0,0,-6.2-i*2.6]));a1.add(cyl(.05,.05,2.4,0xffffff,[2,1.2,-1.2]),mesh(new T.ConeGeometry(1.3,.6,10),0xff5d4d,[2,2.5,-1.2]));
// Schneeberge
const a2=scene(0xbfe0ff,[24,70]);light(a2,{sky:0xffffff,ground:0xaac4e8,hemi:1.4,sun:0xfff4dc,si:3});a2.add(box(80,.2,60,0xf4f9ff,[0,-.1,-10]));{const r=rng(4);for(let i=0;i<9;i++){const h=8+r()*8,x=-16+i*4,z=-17-r()*8;a2.add(mesh(new T.ConeGeometry(h*.55,h,6),0x64789c,[x,h/2-.3,z],[0,r()*3,0]),mesh(new T.ConeGeometry(h*.22,h*.4,6),0xffffff,[x,h*.8-.25,z],[0,0,0]))}for(let i=0;i<14;i++){const x=(r()<.5?-1:1)*(2+r()*6),z=-2-r()*7;a2.add(cyl(.12,.14,.6,0x6b4a30,[x,.3,z]),mesh(new T.ConeGeometry(.85,1.3,7),0x2c7a55,[x,1.1,z]),mesh(new T.ConeGeometry(.6,1.1,7),0x3b9468,[x,1.9,z]))}}
const sn=punkte(500,0xffffff,.09);a2.add(sn);
// bunte Altstadt
const a3=scene(0xffb27a,[24,60]);light(a3,{sky:0xffe2c2,ground:0x8a5a6a,hemi:1.2,sun:0xffc27a,si:3.2,sp:[-6,7,7]});a3.add(box(60,.2,40,0xb08a78,[0,-.1,-6]));{const C=[0xff6f61,0x3fb8af,0xffd166,0x7c83fd,0xff9ff3,0x54a0ff];for(let i=0;i<9;i++){const h=4+((i*7)%4),x=-8.4+i*2.1;a3.add(box(2.05,h,2,C[i%6],[x,h/2,-4.5]),box(2.2,.18,2.2,0xffffff,[x,h,-4.5]),box(.6,1.3,.08,0x5b3526,[x-.4,.65,-3.47]));for(let k=1;k<h/1.6;k++)for(const q of[-.5,.5])a3.add(box(.55,.8,.08,0xfff3cf,[x+q,k*1.6+.55,-3.47]),box(.7,.08,.3,0x5b3526,[x+q,k*1.6+.1,-3.4]))}for(let i=0;i<15;i++)a3.add(mesh(new T.ConeGeometry(.2,.42,3),C[i%6],[-5+i*.72,4.3-.7*Math.sin(i/14*Math.PI),-1.8],[Math.PI,0,0]))}
// Skyline
const a4=scene(0x141038,[16,55]);light(a4,{sky:0x9a86ff,ground:0xff7aa8,hemi:1.2,sun:0xffd9b0,si:2});a4.add(box(60,.2,20,0x2b2756,[0,-.1,-2]),box(60,.08,.08,0xcfd6f5,[0,1.1,-3]),welle(40,46,16,[0x2a2566,0x1f3170,0x43246b],19,-4));for(let i=0;i<30;i++)a4.add(cyl(.03,.03,1.1,0xcfd6f5,[-9+i*.62,.55,-3]));a4.add(sph(1.6,glow(0xfff3cf,1.2),[-3.4,11,-26],3));
// Finale: Fotoregen
const a5=scene(0xffd166,[20,60]);light(a5,{sky:0xffffff,ground:0xffa26b,hemi:1.4,sun:0xffffff,si:2.6});a5.add(box(60,.2,60,0xf7b538,[0,-.1,0]));
const SZ=[a1,a2,a3,a4,a5],F=SZ.map(s=>{const f=mann();s.add(f.g);return f});
const kam=new T.Group();kam.add(box(.52,.36,.24,0x23252f),cyl(.13,.13,.16,0x4a4e5c,[0,0,-.18],[Math.PI/2,0,0],16),cyl(.09,.09,.02,glow(0x8fd8ff,.8),[0,0,-.27],[Math.PI/2,0,0],16),box(.14,.08,.12,0xe2572b,[.14,.21,0]));kam.rotation.y=Math.PI;F[4].b.add(kam);kam.position.set(0,1.2,.52);
let bilder;const fot=[];
const cx=document.createElement('canvas');cx.width=360;cx.height=640;
function foto(i,t){pose(i,t);cam.fov=42;cam.updateProjectionMatrix();ren.render(SZ[i],cam);const c=document.createElement('canvas');c.width=300;c.height=360;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,300,360);x.drawImage(ren.domElement,0,W*.32,W,W,18,18,264,264);const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;return new T.MeshStandardMaterial({map:tx,roughness:.7})}
const puls=t=>Math.exp(-((t%B)/B)*4);
function pose(i,u){const f=F[i],p=u/S,h=Math.abs(Math.sin(u/B*Math.PI));f.geh(0,0);f.b.rotation.set(0,0,0);f.head.rotation.set(0,0,0);
 if(i==0){f.arme(-2.6,.45+Math.sin(u*6)*.15,-.2);f.b.position.y=1+h*.1;cam.position.set(1.2-p*1.6,1.8,6.1-p*.9);cam.lookAt(0,1.75,0)}
 if(i==1){f.L.a.rotation.set(-2.7,0,.4);f.R.a.rotation.set(-.4,0,-.3);f.R.f.rotation.x=-1.5;f.b.rotation.z=Math.sin(u*4)*.07;f.b.position.y=1+h*.06;cam.position.set(-1.3+p*1.8,1.6,5.4+p*.8);cam.lookAt(0,1.85,0);const a=sn.geometry.attributes.position,r=rng(3);for(let j=0;j<500;j++)a.setXYZ(j,(r()-.5)*12+Math.sin(u*2+j)*.2,((r()*9-u*1.6)%9+9)%9,3-r()*10);a.needsUpdate=true}
 if(i==2){f.b.rotation.y=Math.sin(u/B*Math.PI)*.45;f.arme(-1.1,.75,-1.2);f.b.position.y=1+h*.1;cam.position.set(1.4-p*2.6,1.45,5.6);cam.lookAt(0,1.75,0)}
 if(i==3){f.g.rotation.y=.35;f.R.a.rotation.set(-2.5,0,-.25);f.R.f.rotation.x=-.3;f.L.a.rotation.set(-.3,0,.35);f.L.f.rotation.x=-1.2;f.b.position.y=1+h*.05;cam.position.set(-1+p*1.5,1.7,6-p*.6);cam.lookAt(0,1.85,0)}}
function draw(t){const i=t<4*S?Math.floor(t/S):4,u=t-i*S,pu=puls(t);
 if(!fot.length){for(let k=0;k<4;k++)fot.push(foto(k,S*.45));bilder=[...Array(64)].map((_,j)=>{const r=rng(j*31+7);r();const m=new T.Mesh(new T.PlaneGeometry(1.0,1.2),fot[j%4].clone());m.material.side=T.DoubleSide;m.castShadow=true;a5.add(m);return{m,x:(r()-.5)*8.5,z:-.9-r()*5.5,v:2+r()*1.6,o:r()*9,d:r()*6.28,h:.02+j*.003,r1:r()}})}
 if(i<4)pose(i,u);else{const f=F[4],L=4*BAR,q=ez(u/L);f.geh(0,0);f.arme(-1.5,-.2,-1.0);f.g.rotation.y=Math.sin(u*.9)*.25;f.b.position.y=1+pu*.03;kam.position.y=1.2;const wach=cl(u*8)*30;bilder.forEach((b,j)=>{const y=9+b.o-u*b.v*1.5-1.2;b.m.position.set(b.x+Math.sin(u*1.6+b.d)*.4,Math.max(b.h,y),b.z);if(y<=b.h)b.m.rotation.set(-Math.PI/2,0,b.d);else b.m.rotation.set(Math.sin(u*2+b.d)*.5,Math.sin(u*1.3+b.d)*.6,Math.sin(u+b.d)*.35)});cam.position.set(Math.sin(u*.5)*.7,lerp(1.9,2.3,q),lerp(4.6,7.4,q));cam.lookAt(0,lerp(1.85,2.1,q),0)}
 cam.fov=42-pu*.9;cam.updateProjectionMatrix();ren.render(SZ[i],cam);
 if(i<4){if(i>0)flash(cl(.4-u*5))}else{const n=u%(2*B);flash(cl(.75-n*5)*(u<3*BAR?1:.0))}
 text(['BEST BEACH','BEST VIEW','BEST PARTY','BEST NIGHT','LAST DAY'][i],300,i==4?150:136,{sc:.75+.25*back(u/.22),c:i==4?'#ff4d5e':'#fff'});
 text(i<4?['0 photos.','Still 0 photos.','Phone in his pocket.','0 photos. Again.'][i]:u<2*BAR?'Now he shoots EVERYTHING.':'Who do you need a photo with?',1420,72);
}
run(DUR,draw);
