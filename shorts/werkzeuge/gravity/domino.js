import {T,szene,mat,kasten,mesh,RoundedBoxGeometry,txt,pille,ort,los,zeig,ton,sm,cl,back,mix,rand,UT,wolken,bodenmat,kugel,kapsel} from './g.js';import {sache,setz} from './zoom.js';
// Domino 1 = 5 mm, jeder 1.5-mal so hoch: Nr. 29 = 426 m. Abstand und Dicke wachsen mit.
const N=29,h=i=>.005*1.5**i,s=szene('#37b6ff','#ffe9c4',.6),T0=1.5,t0=[];let q=T0;for(let i=0;i<N;i++){t0.push(q);q+=i<6?.46:i<24?.36:.5}const END=t0[N-1];
const bo=mesh(new T.PlaneGeometry(900,900),bodenmat(170,0x6fcf86));bo.rotation.x=-Math.PI/2;bo.castShadow=false;s.add(bo);s.fog=new T.Fog(0xffe2b8,26,95);
const F=[0xff3d4d,0xff8a1c,0xffd500,0x36c96b,0x19a7ff,0x8a5bff,0xff5fb0],geo=new RoundedBoxGeometry(.13,1,.52,4,.03),D=[];geo.translate(-.065,.5,0);// Drehpunkt: untere rechte Kante
const px=[0];for(let i=1;i<N;i++)px[i]=px[i-1]+.42*h(i-1)+.13*h(i);for(let i=0;i<N;i++){const g=mesh(geo,mat(F[i%7],.25));s.add(g);D.push(g)}
const O=[['muenze',.022,3,'a coin'],['handy',.15,8,'your phone'],['newt',1.7,14,'you'],['haus',8,18,'a house'],['freiheit',93,24,'Statue of Liberty'],['empire',443,28,'Empire State']].map(([a,H,i,n])=>{const g=sache(a);s.add(g);return{g,H,i,n}});
for(let i=0;i<N;i++)ton(t0[i]+.25,i>25?'boom':i>20?'impact':'pop',i>20?.4:.7);ton(END+.95,'boom',1);ton(0,'whoosh',.6);
wolken(s);const hand=new T.Group();hand.add(kapsel(.16,.5,mat(0xf7f7fb,.35),[-.42,0,0]),kugel(.17,mat(0xf7f7fb,.35),[0,0,0]),kapsel(.24,1.6,mat(0xff6a13,.5),[-1.75,.0,0]));hand.children[0].rotation.z=hand.children[2].rotation.z=Math.PI/2;s.add(hand);ton(T0-.1,'pop',1);
const c=new T.PerspectiveCamera(36,1080/1920,.1,400),ti=t=>{let i=t0.findLastIndex(a=>t>=a);if(i<0)return 0;return Math.min(N-1,i+cl((t-t0[i])/((t0[i+1]??END+.5)-t0[i])))};
UT.y=1500;los(END+4.2,t=>{const f=Math.max(0,ti(t)),S=mix(1,1,0)*h(Math.min(N-1,f)+.35)*1.15/2.75*Math.exp(-.0*t),i0=Math.floor(f),X=mix(px[i0],px[Math.min(N-1,i0+1)],f-i0)+h(f)*.25;
 D.forEach((g,i)=>{const k=h(i)/S;g.visible=k>.01&&k<40;if(!g.visible)return;const u=t-t0[i];let w=0;if(u>0){const L=i==N-1;w=L?1.5708*cl(u/.95)**2.2:mix(0,1.12,cl(u/.62)**1.8);if(!L&&u>.62)w=1.12+.10*sm(0,.5,u-.62);if(L&&u>.95)w=1.5708-.05*Math.abs(Math.sin((u-.95)*9))*Math.exp(-(u-.95)*5)}g.scale.setScalar(k);g.position.set((px[i]-X)/S,0,0);g.rotation.z=-w});
 for(const o of O){setz(o.g,o.H,S,(px[o.i]-X+h(o.i)*.1)/S);o.g.position.z=(o.i==14?.8:-.62)*Math.max(h(o.i),o.H*.55)/S}
 const wk=t>END+.95?Math.sin(t*60)*.12*Math.exp(-(t-END-.95)*4):0,e=sm(END+.2,END+1.2,t);{const k=h(0)/S,p=sm(.5,T0+.15,t);hand.visible=t<T0+.7;hand.scale.setScalar(k);hand.position.set((px[0]-X)/S-k*(.13+mix(1.7,.16,p)),k*.8,0)}
 const sg=t<T0+.35?0:f<7?1:f<12.5?2:f<17?3:f<23?1:f<27.5?4:5;if(sg==0){const k=h(0)/S;c.position.set((px[0]-X)/S+k*.5-.9*0,k*.95,k*(5.6-.5*t));c.lookAt((px[0]-X)/S+k*.28,k*.72,0)}else if(sg==2){c.position.set(-2.4,1.0,9.4);c.lookAt(.7,1.75,0)}else if(sg==3){c.position.set(5.6,.45,7.6);c.lookAt(.2,1.75,0)}else if(sg==4){c.position.set(-3.6,5.6,10.2);c.lookAt(.9,1.3,0)}else{c.position.set(mix(2.6,5.4,e),2.5+wk+e*1.3,mix(10.8,15,e));c.lookAt(mix(.35,1.6,e),1.75+wk+e*.2,0)}zeig(s,c);rand(.3);
 const n=Math.round(Math.floor(f))+1,H=h(n-1),la=H<.01?(H*1000).toFixed(0)+' mm':H<1?(H*100).toFixed(H<.1?1:0)+' cm':H<10?H.toFixed(1)+' m':Math.round(H)+' m',en=t>END+1;
 if(t<T0+.1){txt('Can a 5 mm domino',540,200,92,'#fff',{sc:t<.2?.9+.1*t/.2:1});txt('topple one as tall as a',540,305,72,'#fff');txt('SKYSCRAPER?',540,425,132,'#ffd500')}
 else if(en){txt('Domino #29 is taller than',540,205,66);txt('the Empire State roof',540,300,80,'#ffd500');pille('All from ONE 5 mm push',540,420,48,{sc:back((t-END-1.3)/.3)})}
 else{txt('Each one is 1.5x bigger',540,190,64);txt('#'+n,300,320,120,'#fff');txt(la,690,320,120,'#ffd500')}
 for(const o of O){if(!o.g.visible)continue;const k=o.H/S;if(k<.5||k>4.6)continue;const[a,b]=ort(new T.Vector3(o.g.position.x,k+.22,o.g.position.z),c);if(b>520&&a>60&&a<1020)pille(o.n,Math.max(190,Math.min(890,a)),b,38,{bg:'#fff',a:cl((k-.5)*3)*cl((4.6-k)*3)})}
 txt('Classic 1.5x rule: L. Whitehead, American Journal of Physics, 1983',540,1755,28,'#fff',{rand:.14,a:.85})});
