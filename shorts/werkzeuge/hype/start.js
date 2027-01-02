// gemeinsamer Anfang fuer die Filme ab Nr. 9: const S=await start(9)
import * as h from './h.js';import * as F from './figur.js';import * as G from './figur2.js';import * as K from './kulisse.js';import * as N from './neu.js';
export {h,F,G,K,N};
export async function start(nr){const Z=await(await fetch(`/zeit_${nr}.json`)).json();const E=Z.EV=[];const sz=Object.fromEntries(Z.S.map(s=>[s.id,s]));return{Z,sz,ton:(id,u,n,g=.5)=>E.push([sz[id].t+u,n,g]),an:(id,k)=>h.ab(sz[id],k),au:(id,k)=>h.bis(sz[id],k),dauer:id=>{const i=Z.S.findIndex(s=>s.id==id);return(Z.S[i+1]?.t??Z.D)-Z.S[i].t}}}
/** Anfang fuer jede Figur: Gesicht ganz nah, dann zieht die Kamera auf. o.ruh = Schlussbild (gleich dem ersten Bild nach dem Zurueck) */
export const hookkamera=(u,o,{x=0,y=1.84,y0=1.6,D1=5.2,D2=6.9,fov=30,x0=0,v=.08}={})=>{const k=h.ez((u-.85)/.5),D=o.ruh?D2+.3:h.mix(D1,D2,k)-u*v;h.cam([x0,y0,D],[x,y,0],fov,{fokus:D-.5})};
/** Grundhaltung fuer Zweibeiner */
export const ruhe=(f,bx=.19,by=0)=>{f.g.rotation.set(0,0,0);f.rumpf.rotation.set(0,0,0);f.rumpf.position.set(0,0,0);f.bein.forEach((b,i)=>{b.visible=true;b.zu([bx*(i?1:-1),by,.03],[0,0,0],[0,0,0])});f.arm.forEach((a,i)=>{a.visible=true;a.zu([.52*(i?1:-1),.45,.12],[.10*(i?1:-1),.03,0],[0,0,0])})};
export const brille=()=>{const g=new h.T.Group(),s=h.stoff(0x14101c,{a:'glatt',r:.08,lack:1});for(const q of[-1,1])g.add(h.kug(.085,s,[.10*q,.055,.165],[1.15,.85,.35]));g.add(h.box(.10,.022,.03,s,[0,.075,.19],0,.008),h.kap(.010,.16,s,[.185,.07,.06],[1.57,0,0]),h.kap(.010,.16,s,[-.185,.07,.06],[1.57,0,0]));return g};
