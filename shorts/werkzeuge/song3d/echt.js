// Echtere Oberflaechen: Haut (Poren, Flecken, durchscheinendes Licht), Haar (Straehnen), Stoff und Leder (Falten, Gewebe). echt(material, art)
import * as T from 'three';
const N=`
float eh(vec3 p){p=fract(p*.3183099+vec3(.71,.113,.419));p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float en(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(eh(i),eh(i+vec3(1,0,0)),f.x),mix(eh(i+vec3(0,1,0)),eh(i+vec3(1,1,0)),f.x),f.y),mix(mix(eh(i+vec3(0,0,1)),eh(i+vec3(1,0,1)),f.x),mix(eh(i+vec3(0,1,1)),eh(i+vec3(1,1,1)),f.x),f.y),f.z);}
float ef(vec3 p){return en(p)*.55+en(p*2.03+7.1)*.29+en(p*4.1+3.7)*.16;}
float er(vec3 p){float n=2.*en(p)-1.,m=2.*en(p*1.9+4.3)-1.;return (1.-sqrt(n*n+.06))*.72+(1.-sqrt(m*m+.10))*.28;}
float weit(float f){return 1.-smoothstep(.35,1.0,length(fwidth(vE))*f);}
`;
const H={
 haut:`float hh=vG.y;float po=(en(vE*150.)-.5)*weit(150.)*.0005+(en(vE*62.)-.5)*weit(62.)*.00025;
  float st=WEIB>.5?en(vec3(atan(vE.x,vE.z)*42.,vE.y*5.,1.)):en(vE*88.)*.6+en(vE*41.)*.4;float ha=(st-.5)*.0085*weit(88.);eH=mix(po*(1.-.6*vG.x),ha,hh);eD=mix(1.,.62+.76*st,hh);`,
 haar:`float a=atan(vE.x,vE.z);float st=en(vec3(a*34.,vE.y*3.2,2.))*.5+en(vec3(a*88.,vE.y*5.,5.))*.5;eH=(st-.5)*.010;eD=.55+.9*st;`,
 straehne:`float st=en(vec3(vG.x*11.,vG.y*2.2,1.))*.6+en(vec3(vG.x*27.,vG.y*4.,4.))*.4;eH=(st-.5)*.0022*weit(40.);eD=.84+.32*st;`,
 locke:`float st=en(vE*70.);eH=(st-.5)*.004;eD=.7+.6*st;`,
 stoff:`float fa=er(vec3(vE.x*4.2,vE.y*8.5+vE.x*3.,vE.z*4.2)+SEED);float kl=ef(vE*15.+SEED);eH=fa*.0230+kl*.0035;eD=.92+.09*fa+.05*(kl-.5);`,
 leder:`float fa=er(vec3(vE.x*4.6,vE.y*10.+vE.x*4.,vE.z*4.6)+SEED);float kl=ef(vE*24.+SEED),ko=en(vE*95.);eH=fa*.0230+kl*.0030+ko*.0008*weit(95.);eD=.90+.12*fa;`,
 filz:`float kl=ef(vE*30.),ko=en(vE*120.);eH=kl*.0022+ko*.0014*weit(120.);eD=.90+.2*kl;`};
export function echt(m,art='haut',o={}){
 const alt=m.clone;m.onBeforeCompile=s=>{
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vE;varying vec2 vG;\n'+(o.kopf?'attribute vec2 aG;':'')).replace('#include <begin_vertex>','#include <begin_vertex>\nvE=position;vG='+(o.kopf?'aG':'vec2(0.)')+';');
  let f=s.fragmentShader.replace('#include <common>','#include <common>\n#define WEIB '+(o.weib?'1.':'0.')+'\n#define SEED '+(o.seed||0).toFixed(1)+'\nvarying vec3 vE;varying vec2 vG;'+N);
  f=f.replace('#include <color_fragment>',`#include <color_fragment>\nfloat eH=0.,eD=1.;{${H[art]}}diffuseColor.rgb*=eD;`+(art=='haut'?`{float fl=ef(vE*9.)-.5,f2=en(vE*70.)-.5;vec3 k=vec3(1.+.06*fl+.04*f2,1.-.07*fl+.04*f2,1.-.09*fl+.03*f2);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(dot(diffuseColor.rgb,vec3(.3,.55,.15))),.17*(1.-vG.y)*(1.-vG.x));diffuseColor.rgb*=mix(k,vec3(1.),max(vG.y,vG.x*.6));}`:''));
  if(art=='haut')f=f.replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\nroughnessFactor=mix(mix(roughnessFactor+.16*(ef(vE*12.)-.5),.27,vG.x),.82,vG.y);');
  f=f.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>\n{vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition);vec2 dh=vec2(dFdx(eH),dFdy(eH));vec3 r1=cross(sy,normal),r2=cross(normal,sx);float de=dot(sx,r1)*faceDirection;vec3 gr=sign(de)*(dh.x*r1+dh.y*r2);normal=normalize(abs(de)*normal-gr);}`);
  if(art=='haut')f=f.replace('#include <lights_physical_pars_fragment>',T.ShaderChunk.lights_physical_pars_fragment.replace(/vec3 irradiance = dotNL \* directLight\.color;/,'float rN=dot(geometryNormal,directLight.direction);vec3 wr=vec3(.17,.08,.05)*(1.-vG.y);vec3 irrD=clamp((vec3(rN)+wr)/(1.+wr),0.,1.)*directLight.color;vec3 irradiance = dotNL * directLight.color;').replace(/reflectedLight\.directDiffuse \+= irradiance \*/,'reflectedLight.directDiffuse += irrD *'));
  s.fragmentShader=f};
 m.customProgramCacheKey=()=>'echt'+art+(o.kopf?1:0)+(o.weib?1:0)+(o.seed||0);
 m.clone=function(){return echt(alt.call(this),art,o)};return m}
