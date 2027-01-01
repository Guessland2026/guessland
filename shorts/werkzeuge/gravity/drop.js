import {T,szene,mat,kugel,kasten,zyl,mesh,planet,txt,pille,ort,stern,los,zeig,ton,sm,cl,back,mix,x,W,rand,UT,schnitt} from './g.js';
// 100 m Fall ohne Luft, echte Zeit: t=sqrt(2h/g)
const L=[['Sun',274,0xff8a00],['Jupiter',24.79,0xe3a368],['Earth',9.81,0x2f7bff],['Mars',3.71,0xff4a22],['Moon',1.62,0xe9ebf2]];
const s=szene('#050716','#1b2358',.5);s.add(stern());const HH=8,T0=1.15,bx=i=>(i-2)*1.72;
const B=L.map(([n,g,f],i)=>{const t=Math.sqrt(200/g),X=bx(i),p=planet(.72,n);p.position.set(X,-.72,0);p.hof.position.copy(p.position);s.add(p.hof);s.add(p);const k=kugel(.52,mat(f,.18,.05),[X,HH,0]);s.add(k);
 const tr=mesh(new T.CylinderGeometry(.42,.02,1,24,1,true),new T.MeshBasicMaterial({color:f,transparent:true,opacity:.3,depthWrite:false,side:2}));tr.castShadow=tr.receiveShadow=false;s.add(tr);const r=mesh(new T.TorusGeometry(.5,.07,10,48),new T.MeshBasicMaterial({color:f,transparent:true}));r.castShadow=false;r.rotation.x=Math.PI/2;r.position.set(X,.1,0);s.add(r);
 const rohr=zyl(.68,.68,HH+.6,new T.MeshBasicMaterial({color:0x9fc0ff,transparent:true,opacity:.055,depthWrite:false,side:2}),[X,HH/2+.3,0]);rohr.castShadow=rohr.receiveShadow=false;s.add(rohr);ton(T0+t,i==4?'boom':'pop',.9);if(i<4)ton(T0+t,'impact',.35);return{n,t,k,tr,r,X,p,f}});
const platte=kasten(8.9,.16,1.3,mat(0xffd500,.35),[0,HH-.62,0]);s.add(platte);ton(0,'whoosh',.7);ton(T0,'whoosh',1);for(const a of[3,2,1])ton(T0+B[4].t-a,'tick',.8);
const c=new T.PerspectiveCamera(36,1080/1920,.1,300),END=T0+B[4].t;
let yy=1150;UT.y=()=>yy;los(END+2.9,t=>{const u=Math.max(0,t-T0);let wack=0;platte.position.x=-sm(0,.22,u)*16;platte.visible=u<.25;
 for(const b of B){const q=cl(u/b.t),v=q*q,e=u-b.t;let y=HH-v*(HH-.5);if(e>0){y=.5+Math.max(0,Math.sin(cl(e/.5)*Math.PI))*.7*(b.n=='Moon'?1.5:1);if(e<.35)wack+=Math.sin(e*70)*.07*(1-e/.35)}b.k.position.y=y;b.k.rotation.x=u;const l=Math.min(2.6,(HH-y)*.4*(e<0?1:0));b.tr.visible=l>.05;b.tr.scale.y=l||.01;b.tr.position.set(b.X,y+l/2,0);b.r.visible=e>0&&e<.8;b.r.scale.setScalar(1+e*3);b.r.material.opacity=1-e/.8;b.p.rotation.y=t*.15}
 const z=sm(0,1.1,t),z2=sm(END-.6,END+.5,t);let nah=-1;for(let i=0;i<4;i++){const e=u-B[i].t;if(e>-.5&&e<.62)nah=i}const mond=u>B[3].t+1.25&&u<B[4].t-.55;
 if(nah>=0){const b=B[nah],e=u-b.t;c.fov=40;c.position.set(b.X+1.1,1.35+wack*.6,6.4-.5*(e+.5));c.lookAt(b.X,.62+wack*.4,0)}else if(mond){const b=B[4],y=b.k.position.y;c.fov=40;c.position.set(b.X-1.7,y-1.5,5.6);c.lookAt(b.X-.1,y+.15,0)}else{c.fov=36;c.position.set(0,mix(4.6,3.4,z)+wack,mix(24.6,26.4,z));c.lookAt(0,mix(4.4,3.4,z)+wack*.5,0)}c.updateProjectionMatrix();zeig(s,c);rand(.45);const weit=nah<0&&!mond;yy=weit?1150:1350;
 const ende=t>END+.25;txt(ende?'The Moon took':t<T0+1?'PICK A PLANET':'Same ball. 100 meters.',540,205,t<T0+1?112:84,'#fff',{sc:t<.3?.85+.15*back(t/.3+.3):1});
 if(ende)txt('11 SECONDS 🤯'.replace(' 🤯',''),540,320,128,'#ffd500',{sc:back((t-END-.25)/.3)});else if(t<T0+1)txt('Which ball lands first?',540,308,62,'#ffd500');else txt(Math.min(u,B[4].t).toFixed(1)+' s',540,318,120,'#ffd500');
 if(nah>=0){const b=B[nah],e=u-b.t;if(e>0)txt(b.t.toFixed(1)+' s',540,1560,150,'#'+new T.Color(b.f).getHexString(),{sc:back(e/.2)})}
 if(weit)B.forEach((b,i)=>{const[X,Y]=ort(new T.Vector3(b.X,-1.85,0),c);const ye=Y;txt(b.n,X,ye,46,'#fff',{max:190});const e=u-b.t;if(e>0){txt(b.t.toFixed(1)+'s',X,ye+66,58,'#'+new T.Color(b.f).getHexString(),{sc:back(e/.25)})}});
 if(ende)pille('Where would YOU drop it?',540,430,44,{sc:back((t-END-.9)/.3)});if(t>1.1&&weit)txt('100 m drop, no air, real gravity, real time',540,1745,32,'#cfd8ff',{rand:.1,a:.75})});
