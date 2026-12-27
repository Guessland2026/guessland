// Feste Besetzung (Wunsch von Adrian, 27.12.2026): Aussehen NIE zwischen Szenen oder Videos aendern. Duette: beide Figuren aus dieser Liste.
import {figur,cyl,sph,mesh,mat,rng,T} from './lib3.js';
const L={
 kanye:{top:0xe2572b,pants:0x1b1d2a,skin:0x7a4a30,haar:0x120d0b,bart:.98,brille:'gitter'},
 drake:{top:0x1d1f28,pants:0x15161f,skin:0xb9825a,ac:0xffcf4a,haar:0x15100e,bart:1.04,brille:'augen'},
 badbunny:{top:0xf3ead6,pants:0x8a6b46,skin:0xc48f68,haar:0x1d120d,bart:.96,brille:'balken',ac:0xe8b93a},
 bruno:{top:0xb3204a,pants:0xf0e6d2,skin:0xb07a52,shoe:0x3a1f18,haar:0x1a100c,brille:'balken'}};
export function rolle(n){const f=figur(L[n]);
 if(n=='badbunny'){const st=mat(0xe3bd6a,{roughness:1});f.head.add(cyl(.62,.66,.04,st,[0,.45,-.02],[-.06,0,0],24),mesh(new T.ConeGeometry(.33,.36,18),st,[0,.62,-.03],[-.06,0,0]),cyl(.335,.34,.06,0x7a3b22,[0,.49,-.025],[-.06,0,0],18))}
 if(n=='bruno'){const hm=mat(0xf3e2bd);f.head.add(cyl(.5,.5,.035,hm,[0,.44,-.02],[-.08,0,0],22),cyl(.27,.31,.26,hm,[0,.57,-.03],[-.08,0,0],18),cyl(.315,.318,.07,0x3a1f18,[0,.485,-.025],[-.08,0,0],18));const r=rng(6);for(let i=0;i<18;i++){const a=r()*6.28;f.head.add(sph(.075,mat(0x1a100c),[Math.cos(a)*.27,.36+r()*.05,Math.sin(a)*.24-.04]))}}
 return f}
