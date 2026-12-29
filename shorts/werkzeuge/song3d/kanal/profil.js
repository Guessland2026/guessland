import * as W from './mehr.js';import {dj} from './gem.js';const {T,P,hier,glow,sph,box,mesh}=W;
const s=new T.Scene(),c=new T.PerspectiveCamera(24,1,.05,140);W.himmel(s,0x4a14d8,0xff3f9a,{mitte:0xa820d8,fog:[30,80]});W.licht(s,'innen');
// Equalizer aus Bloecken im Halbkreis
const F=[0xffd23f,0xff8a3a,0xff4f9a,0x4ae8ff];for(let i=0;i<25;i++){const a=(i/24-.5)*Math.PI*1.32,n=3+((i*7)%4);for(let k=0;k<n;k++){const r=1.02+k*.145,b=box(.135,.115,.10,glow(F[Math.min(3,k)],1.05),[Math.sin(a)*r,1.98+Math.cos(a)*r,-1.2],[0,0,-a]);b.castShadow=false;s.add(b)}}
const f=dj();s.add(f.g);hier(f,0,0,.10);P.steh(f,1);f.b.rotation.set(0,0,.04);f.head.rotation.set(-.05,-.06,-.10);f.sing(.5);
W.lampe(s,0x60d0ff,3.2,[-1.5,2.5,1.0],5);W.lampe(s,0xff70c0,3.0,[1.5,2.3,1.0],5);W.lampe(s,0xfff0dc,2.4,[.3,2.5,2.4],5);
c.position.set(0,2.10,3.30);c.lookAt(0,2.12,0);c.userData.fokus=4.2;c.userData.scharf=1;c.updateProjectionMatrix();
window.frame=()=>W.zeig(s,c);window.ready=true;
