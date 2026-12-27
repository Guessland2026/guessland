import {T,ren,scene,light,figur,box,cyl,sph,mesh,mat,glow,punkte,cl,ez,lerp,back,rng,text,run,flash,W,H} from './lib3.js';
const BAR=60/144*4,B=BAR/4,S=3*BAR,DUR=4*S,cam=new T.PerspectiveCamera(42,W/H,.1,120);
const s=scene(0x8fb4f2,[16,60]);light(s,{sky:0xffffff,ground:0xffc9a8,hemi:1.5,sun:0xffe3b0,si:2.8,sp:[-5,10,7]});
const f=figur({top:0xb3204a,pants:0xf0e6d2,skin:0xb07a52,shoe:0x3a1f18,haar:0x1a100c,brille:'balken'});s.add(f.g);
const hm=mat(0xf3e2bd);f.head.add(cyl(.5,.5,.035,hm,[0,.44,-.02],[-.08,0,0],22),cyl(.27,.31,.26,hm,[0,.57,-.03],[-.08,0,0],18),cyl(.315,.318,.07,0x3a1f18,[0,.485,-.025],[-.08,0,0],18));
{const r=rng(6);for(let i=0;i<18;i++){const a=r()*6.28;f.head.add(sph(.075,mat(0x1a100c),[Math.cos(a)*.27,.36+r()*.05,Math.sin(a)*.24-.04]))}}
// Wolken
const r0=rng(12),wk=[];const wolke=(x,y,z,k)=>{const g=new T.Group();for(let i=0;i<6;i++)g.add(sph((.55+r0()*.55)*k,mat(0xffffff,{roughness:1}),[(i-2.5)*.62*k,r0()*.35*k,(r0()-.5)*.7*k],2));g.position.set(x,y,z);s.add(g);wk.push(g);return g};
for(let z=0;z<7;z++)for(let x=-4;x<5;x++)wolke(x*2.1+(z%2),-1.02-r0()*.12,4.5-z*2.2,1.25);for(let i=0;i<9;i++)wolke((r0()-.5)*26,3+r0()*9,-13-r0()*10,1.2+r0());
// Tor
const gold=mat(0xffc93c,{metalness:.65,roughness:.3}),tor=new T.Group();tor.position.z=-2.6;s.add(tor);
for(const q of[-1,1]){tor.add(cyl(.42,.48,5.2,0xfff6e6,[q*2.1,2.6,0],[0,0,0],14),cyl(.62,.62,.3,gold,[q*2.1,5.3,0],[0,0,0],14),sph(.4,gold,[q*2.1,5.85,0],2),cyl(.62,.62,.3,gold,[q*2.1,.15,0],[0,0,0],14))}
tor.add(mesh(new T.TorusGeometry(2.1,.16,8,28,Math.PI),gold,[0,5.2,0]));
const fl=[-1,1].map(q=>{const g=new T.Group();g.position.set(q*1.66,0,0);for(let i=0;i<6;i++){const x=-q*(.12+i*.29);g.add(cyl(.055,.055,4.5+i*.14,gold,[x,2.3+i*.07,0]),sph(.1,gold,[x,4.62+i*.14,0]))}for(const y of[.5,2.3,4.2])g.add(box(1.6,.12,.12,gold,[-q*.83,y,0]));tor.add(g);return g});
const schloss=new T.Group();schloss.add(box(.7,.62,.25,0xc23a4e,[0,0,0]),mesh(new T.TorusGeometry(.22,.06,8,18,Math.PI),mat(0xdfe5ef,{metalness:.8,roughness:.3}),[0,.3,0]),cyl(.07,.07,.27,0x1a1020,[0,.02,0],[Math.PI/2,0,0]));schloss.position.set(0,2.3,.25);tor.add(schloss);
const licht=new T.PointLight(0xfff0b8,0,26);licht.position.set(0,3,-5);s.add(licht);const schein=mesh(new T.CircleGeometry(4.6,40),new T.MeshBasicMaterial({color:0xfff6cf,transparent:true,opacity:.0,fog:false}),[0,3.4,-5.2]);schein.castShadow=schein.receiveShadow=false;s.add(schein);
// Schild
const cv=document.createElement('canvas');cv.width=256;cv.height=128;{const x=cv.getContext('2d');x.fillStyle='#fff6df';x.fillRect(0,0,256,128);x.strokeStyle='#c23a4e';x.lineWidth=12;x.strokeRect(6,6,244,116);x.fillStyle='#c23a4e';x.font='800 76px "Inter"';x.textAlign='center';x.fillText('PULL',128,92)}const tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;const schild=mesh(new T.BoxGeometry(1.1,.55,.06),new T.MeshStandardMaterial({map:tx,roughness:.8}),[0,3.35,.3],[0,0,-.05]);tor.add(schild);
// Schluessel, Rammbock
const key=new T.Group();key.add(cyl(.08,.08,1.7,gold,[0,0,0],[Math.PI/2,0,0]),mesh(new T.TorusGeometry(.36,.09,8,20),gold,[0,0,1.15],[0,Math.PI/2,0]),box(.08,.4,.14,gold,[0,-.2,-.7]),box(.08,.3,.14,gold,[0,-.15,-.42]));s.add(key);
const ramm=new T.Group();ramm.add(cyl(.42,.42,3,0x8a5630,[0,0,0],[Math.PI/2,0,0],14),cyl(.5,.44,.5,mat(0x8d99ad,{metalness:.7,roughness:.35}),[0,0,-1.6],[Math.PI/2,0,0],14));s.add(ramm);
const st=punkte(160,0xffffff,.1);s.add(st);
const puls=t=>Math.exp(-((t%B)/B)*4);
function draw(t){const i=Math.min(3,Math.floor(t/S)),u=t-i*S,p=u/S,pu=puls(t);let sh=0,ruck=0,auf=0;key.visible=i==1;ramm.visible=i==2;st.visible=i==2;f.geh(0,0);f.b.rotation.set(0,0,0);f.head.rotation.set(0,0,0);f.g.rotation.y=Math.PI;f.g.position.set(0,0,0);
 wk.forEach((w,j)=>{w.position.y+=0;w.scale.setScalar(1+.03*Math.sin(t*1.5+j))});
 const kopf=()=>{f.g.rotation.y=lerp(Math.PI,.25,ez((u-S*.68)*3));f.arme(-.5,.75,-1.1);f.head.rotation.z=Math.sin(u*3)*.12};
 if(i==0){f.g.position.z=-1.35;if(u<S*.68){const k=Math.abs(Math.sin(t/B*Math.PI));f.R.a.rotation.x=-1.75;f.R.f.rotation.x=-.2-k*.8;ruck=(1-k)**4*.03}else kopf()}
 if(i==1){const k=ez(u/(BAR*1.0));f.g.position.z=lerp(1.4,-.05,k);f.geh(u*9*(1-k),1-k);f.arme(-1.0,-.12,-.35);const dr=u>BAR?Math.sin((u-BAR)*22)*.35*(u<S*.68?1:0):0;key.position.set(0,2.02-.55*0,f.g.position.z-1.95);key.position.y=1.42;key.rotation.z=dr;ruck=Math.abs(dr)*.05;if(u>=S*.68){kopf();key.position.y=1.42-ez((u-S*.68)*3)*1.9;key.rotation.x=(u-S*.68)*2}}
 if(i==2){const q=u%BAR/BAR,z=q<.62?lerp(.9,3.0,ez(q/.62)):lerp(3.0,.9,((q-.62)/.38)**2);const n=Math.floor(u/BAR),nach=u-n*BAR;f.g.position.z=z+.3;f.geh(u*14,.7);f.arme(-1.05,.12,-.7);ramm.position.set(0,1.3,z-1.1);const h=n>0?Math.exp(-nach*7):0;ruck=h*.12;sh=h*.12;const a=st.geometry.attributes.position,r=rng(9+n);for(let j=0;j<160;j++){const an=r()*6.28,v=1+r()*4;a.setXYZ(j,Math.cos(an)*v*nach,1.4+Math.sin(an)*v*nach-3*nach*nach,-2.1+r()*2*nach)}a.needsUpdate=true;st.visible=n>0&&nach<.8}
 if(i==3){const les=BAR*1;f.g.position.z=-1.15;f.arme(0,.1,-.1);if(u<les){f.head.rotation.x=-.25;f.head.rotation.z=Math.sin(u*2)*.1;f.g.position.x=0;f.L.a.rotation.set(-2.6,0,-.1);f.L.f.rotation.x=-1.6}else{auf=ez((u-les)/(BAR*.9));f.arme(-1.4+auf*.6,.5*auf,-.3-auf*.6);f.g.position.z=-1.15+auf*2.1;const j=u-BAR*2;if(j>0){f.g.rotation.y=Math.PI+j*0;f.arme(-2.8,.4,-.2);f.b.position.y=1+Math.abs(Math.sin(t/B*Math.PI))*.2}}}
 fl[0].rotation.y=auf*-1.25;fl[1].rotation.y=auf*1.25;fl.forEach((g,j)=>g.position.z=-ruck);schloss.position.z=.25-ruck;schloss.rotation.z=ruck*3;schloss.visible=auf<.02;schild.visible=i==3&&auf<.3;schild.scale.setScalar(i==3?back(u/.3)*1.25:1);licht.intensity=auf*420;schein.material.opacity=auf*.95;
 const c=[[1.7*(1-p)-.5,1.9,5.6-p*.7],[lerp(-2.9,-1.3,ez((u-S*.6)*2)),2.0,5.4],[2.6-p*.8,1.8,7.2],[.2,2.1,lerp(4.4,8.2,ez((u-BAR)/(BAR*1.6)))]][i];cam.position.set(c[0]+Math.sin(t*71)*sh,c[1]+Math.cos(t*83)*sh,c[2]);cam.lookAt(0,[1.9,1.8,1.8,2.4][i],-1.2);cam.fov=42-pu*.9;cam.updateProjectionMatrix();s.background.setHex(0x8fb4f2);
 ren.render(s,cam);if(i>0)flash(cl(.5-u*5)*.7);
 text(['TRY 1','TRY 2','TRY 3','TRY 4'][i],300,150,{sc:.75+.25*back(u/.22),c:auf>.1?'#ffd23f':'#fff'});
 text(i==3?(u<BAR?'Wait. What does it say?':'...he was pushing.'):u>S*.68?'Locked.':['He knocks.','He brings a key.','He brings a tree.'][i],1400,76);
}
run(DUR,draw);
