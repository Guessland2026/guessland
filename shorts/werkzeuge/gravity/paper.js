import {T,szene,mat,kasten,mesh,planet,stern,txt,pille,ort,los,zeig,ton,sm,cl,back,mix} from './g.js';import {sache,setz} from './zoom.js';
// Papier 0.1 mm, jede Faltung verdoppelt: 42 -> 439 805 km (Mond im Mittel 384 400 km)
const hh=n=>1e-4*2**n,N=42,T0=1.5,t0=[T0];for(let i=1;i<=N;i++)t0.push(t0[i-1]+(i<7?.42:i<30?.31:.24));const END=t0[N-1]+.24,s=szene('#39a9ff','#dff4ff',.6),st=stern(1100,150);s.add(st);
const bo=mesh(new T.CircleGeometry(400,64),new T.MeshStandardMaterial({color:0x62b978,roughness:1,transparent:true}));bo.rotation.x=-Math.PI/2;bo.castShadow=false;s.add(bo);
const erde=planet(1,['#1d62c9','#2f9e4f','#3fae5a','#e9f1f6'],2,5);s.add(erde);const mond=planet(1,['#b9bcc4','#7d818c','#e2e4ea'],0,3);s.add(mond);
const pap=[];for(let i=0;i<14;i++){const p=kasten(1.25,.14,.95,mat(i%2?0xfffdf3:0xe9e3cf,.75),[0,0,0],.05);s.add(p);pap.push(p)}
const O=[['muenze',.022,'a coin',-1],['handy',.15,'your phone',1],['newt',1.7,'you',-1],['haus',8,'a house',1],['freiheit',93,'Statue of Liberty',-1],['turm',828,'Burj Khalifa',1],['berg',8849,'Mount Everest',-1]].map(([a,H,n,d])=>{const g=sache(a);s.add(g);return{g,H,n,d}});
for(let i=1;i<=N;i++)ton(t0[i-1],i%6==0?'pop':'tick',i%6==0?.9:.75);ton(END,'boom',1);ton(END+.1,'ding',.9);ton(0,'whoosh',.6);
const c=new T.PerspectiveCamera(36,1080/1920,.1,500),A=new T.Color('#39a9ff'),B=new T.Color('#dff4ff'),C=new T.Color('#02030c'),D=new T.Color('#10173a');const fm=n=>{const H=hh(n);return H<.01?(H*1000).toFixed(1)+' mm':H<1?(H*100).toFixed(H<.1?1:0)+' cm':H<1000?(H<10?H.toFixed(1):Math.round(H))+' m':H<1e4?(H/1000).toFixed(1)+' km':Math.round(H/1000).toLocaleString('en-US')+' km'};
los(END+4,t=>{let n=t0.slice(0,N).filter(a=>t>=a).length;const u=n?t-t0[n-1]:0,f=n?n-1+back(Math.min(1,u/.2))*1:0,w=n?n-1+sm(0,.22,u):0;const e=sm(END,END+1,t),S=hh(mix(w,42.1,e))/2.85,Ht=hh(f)/S;
 const k=Math.max(Ht,.02)/14;pap.forEach((p,i)=>{p.scale.set(1,k/.14,1);p.position.y=(i+.5)*k});
 const sp=cl(Math.log10(S*4/2e4)/1.1);s.himmel('#'+A.clone().lerp(C,sp).getHexString(),'#'+B.clone().lerp(D,sp).getHexString());st.material.opacity=sp;st.visible=sp>.02;const re=6.371e6/S;erde.visible=re<900;bo.visible=!erde.visible||re>300;if(re<2000&&re>300)erde.visible=false;if(erde.visible){erde.scale.setScalar(re);erde.position.y=-re;erde.rotation.set(1.1,.6,0)}bo.material.color.set(re<3000?0x2f7fc2:0x62b978);
 const mr=1.737e6/S*6;mond.visible=S>6e6;if(mond.visible){mond.scale.setScalar(Math.max(.001,mr));mond.position.set(1.35,3.844e8/S,-.6);mond.rotation.y=t*.2}
 for(const o of O){setz(o.g,o.H,S,o.d*(.78+o.H/S*(o.H>5000?1.3:.56)));o.g.position.z=-.3;if(o.H/S<.05||o.H/S>3.4)o.g.visible=false}
 c.position.set(Math.sin(t*.22)*2.2,3.4,12.6);c.lookAt(0,1.75,0);zeig(s,c);const en=t>=END;
 if(t<T0){txt('Fold a paper',540,210,112);txt('42 TIMES...',540,345,138,'#ffd500');pille('how high does it get?',540,470,50)}else{txt(en?'42 folds =':n+(n==1?' fold':' folds'),540,205,86);txt(fm(Math.max(1,n)),540,330,en?140:132,'#ffd500',{sc:en?back((t-END)/.3):.92+.08*back(u/.2)});if(en)pille('You just passed the MOON',540,460,54,{sc:back((t-END-.5)/.3)})}
 for(const o of O){const q=o.H/S;if(!o.g.visible||q<.35||q>3.2)continue;const[a,b]=ort(new T.Vector3(o.g.position.x,q+.25,-.3),c);if(b>540)pille(o.n,Math.max(210,Math.min(870,a)),b,38,{bg:'#fff',a:cl((q-.35)*4)*cl((3.2-q)*3)})}
 if(mond.visible&&3.844e8/S<5.6){const[a,b]=ort(new T.Vector3(1.35,3.844e8/S+mr+.28,-.6),c);if(b>520)pille('the Moon',Math.min(860,a),b,42,{bg:'#fff',a:cl((5.6-3.844e8/S)*2)})}
 txt(en?'Moon distance: 384,400 km (average). Moon drawn 6x bigger.':'Thought experiment: paper 0.1 mm thick, doubling each fold',540,1755,32,'#fff',{rand:.14,a:.85})});
