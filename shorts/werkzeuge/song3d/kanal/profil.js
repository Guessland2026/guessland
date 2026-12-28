import * as W from './mehr.js';import {dj} from './gem.js';const {T,P,hier,glow,sph,mesh}=W;
const s=new T.Scene(),c=new T.PerspectiveCamera(26,1,.05,140);W.himmel(s,0x5a1fd0,0xff4f9a,{mitte:0xb030d0,fog:[30,80]});W.licht(s,'innen');
for(let i=0;i<3;i++){const m=mesh(new T.TorusGeometry(.84+i*.26,.035,14,120),glow([0x4ae8ff,0xffd23f,0xff8ac8][i],1.5),[0,1.98,-1.3-i*.2]);m.castShadow=false;s.add(m)}
const f=dj();s.add(f.g);hier(f,0,0,.16);P.steh(f,1);f.b.rotation.z=.04;f.head.rotation.set(-.03,-.10,-.09);f.sing(.85);f.blick(0,0,0);
const n1=W.note(0xffd23f),n2=W.note(0x4ae8ff);n1.position.set(-.56,1.62,.35);n1.scale.setScalar(.85);n1.rotation.z=.25;n2.position.set(.50,2.42,-.1);n2.scale.setScalar(.8);n2.rotation.z=-.2;s.add(n2);
W.lampe(s,0x60d0ff,2.2,[-1.6,2.4,1.2],5);W.lampe(s,0xff70c0,2.2,[1.6,2.2,1.2],5);
c.position.set(0,2.12,3.2);c.lookAt(0,2.09,0);c.userData.fokus=4.2;c.userData.scharf=1;c.updateProjectionMatrix();
window.frame=()=>W.zeig(s,c);window.ready=true;
