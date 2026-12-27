import {T,ren,zeig,scene,light,box,run} from './lib3.js';import {rolle} from './cast.js';
const s=scene(0x3a4668,[14,45]);light(s,{sky:0xcfdcff,ground:0x6a5a70,si:2.8});s.add(box(40,.2,40,0x4a567c,[0,-.1,0]));const F=['drake','kanye','badbunny','bruno'].map(n=>{const f=rolle(n);s.add(f.g);return f});const c=new T.PerspectiveCamera(30,1080/1920,.1,99);
run(9,t=>{const i=Math.floor(t)%4;F.forEach((f,j)=>{f.g.visible=j==i;f.g.rotation.y=t%1;f.geh(0,0);f.arme(-.3,.15,-.5)});if(t<4){c.position.set(0,2.25,2.6);c.lookAt(0,2.12,0)}else{c.position.set(0,1.7,6.2);c.lookAt(0,1.35,0)}zeig(s,c)});
