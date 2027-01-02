// Hype-Werkzeug: Renderer, Licht, Stoffe, Schaerfentiefe, Untertitel, Messgeraet
import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
export {T,RoundedBoxGeometry,mergeGeometries};
export const W=1080,H=1920,SK=window.SKAL||.7,w=Math.round(W*SK/2)*2,h=Math.round(H*SK/2)*2;
export const cl=(a,l=0,o=1)=>Math.max(l,Math.min(o,a)),ez=t=>{t=cl(t);return t*t*(3-2*t)},sm=(a,b,t)=>ez((t-a)/(b-a)),mix=(a,b,t)=>a+(b-a)*t,
 back=(t,c=1.9)=>{t=cl(t);return 1+(c+1)*(t-1)**3+c*(t-1)**2},aus=t=>1-(1-cl(t))**3,feder=(t,f=3,d=5)=>t<=0?0:1-Math.exp(-d*t)*Math.cos(t*f*6.283),
 sin=(t,f=1,p=0)=>Math.sin((t*f+p)*6.2832);
export const rng=s=>()=>{s=(s*16807)%2147483647;return s/2147483647};
export const V=(x,y,z)=>new T.Vector3(x,y,z);
export const wack=(t,s=1)=>(Math.sin(t*2.1*s+1)+Math.sin(t*3.7*s+2.2)*.6+Math.sin(t*1.3*s))/2.6;
// ---------- Renderer ----------
export const ren=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});
ren.setPixelRatio(1);ren.setSize(w,h,false);ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFSoftShadowMap;ren.toneMapping=T.NoToneMapping;ren.outputColorSpace=T.LinearSRGBColorSpace;
ren.domElement.style.cssText='position:absolute;width:1080px;height:1920px';document.body.append(ren.domElement);
const ov=document.createElement('canvas');ov.width=W;ov.height=H;ov.style.cssText='position:absolute';document.body.append(ov);export const x=ov.getContext('2d');
// ---------- Stoffe ----------
const RAUSCH=`float h1(vec3 p){p=fract(p*.3183099+vec3(.71,.113,.419));p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
// Oberflaeche je Art: Hoehe b(vec3) in Objektkoordinaten
const ART={vinyl:{h:'n3(p*9.)*.004',f:.18,w:.35},filz:{h:'(n3(p*46.)*.55+n3(p*110.)*.45)*.0065',f:.75,w:.5},leder:{h:'(n3(p*26.)*.6+n3(p*60.)*.4)*.010',f:.25,w:.35},
 strick:{h:'(abs(sin(p.x*46.+sin(p.y*46.)*1.1))*.6+abs(sin(p.y*23.))*.4)*.022',f:.7,w:.5},rauh:{h:'(n3(p*7.)*.6+n3(p*19.)*.3+n3(p*45.)*.1)*.05',f:.1,w:.25},holz:{h:'(n3(vec3(p.x*2.,p.y*40.,p.z*40.))*.6+n3(p*vec3(4.,90.,90.))*.4)*.008',f:.05,w:.15},
 schnee:{h:'(n3(p*5.)*.7+n3(p*30.)*.3)*.03',f:.5,w:.6},glatt:{h:'',f:.06,w:.2}};
export const ZEIT={value:0};
/** stoff(Farbe,{a:Art,r:Rauheit,m:Metall,lack:0-1,s:Musterskala,fz:Fussel,...three}) */
const MC={};
export function stoff(c,o={}){const k=JSON.stringify([c,o,o.map?.uuid,o.emissiveMap?.uuid]);if(MC[k])return MC[k];const {a='vinyl',r,m=0,lack=0,s=1,fz,wr,bs=1,...rest}=o,A=ART[a];
 const M=lack?new T.MeshPhysicalMaterial({color:c,roughness:r??.38,metalness:m,clearcoat:lack,clearcoatRoughness:.12,...rest}):new T.MeshStandardMaterial({color:c,roughness:r??(a=='glatt'?.35:a=='vinyl'?.42:.9),metalness:m,...rest});
 const F=(fz??A.f).toFixed(3),Wr=(wr??A.w).toFixed(3);
 M.onBeforeCompile=q=>{q.vertexShader=q.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vE;').replace('#include <begin_vertex>','#include <begin_vertex>\nvE=position;');
  let f=q.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vE;\n'+RAUSCH+`float hoe(vec3 p){p*=${s.toFixed(3)};return ${A.h||'0.'}*${(bs/s).toFixed(4)};}`);
  if(A.h)f=f.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
  {vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition);vec3 ex=dFdx(vE),ey=dFdy(vE);float px=length(ex)*${(s*40).toFixed(2)};float am=clamp(1.4-px*.9,0.,1.);if(am>0.){float h0=hoe(vE);vec2 dh=vec2(hoe(vE+ex)-h0,hoe(vE+ey)-h0)*am;vec3 r1=cross(sy,normal),r2=cross(normal,sx);float de=dot(sx,r1)*faceDirection;vec3 gr=sign(de)*(dh.x*r1+dh.y*r2);normal=normalize(abs(de)*normal-gr);}}`);
  f=f.replace('#include <lights_physical_pars_fragment>',T.ShaderChunk.lights_physical_pars_fragment.replace('float dotNL = saturate( dot( geometryNormal, directLight.direction ) );',`float dnl0=dot(geometryNormal,directLight.direction);float dotNL=saturate((dnl0+${Wr})/(1.+${Wr}));dotNL*=mix(dotNL,1.,.35);`).replace('reflectedLight.directSpecular += irradiance * BRDF_GGX','reflectedLight.directSpecular += min(saturate(dnl0)*directLight.color,vec3(8.)) * BRDF_GGX'));
  f=f.replace('#include <opaque_fragment>',`{float nv=saturate(dot(normal,normalize(vViewPosition)));float rm=pow(1.-nv,3.);outgoingLight+=(diffuseColor.rgb*.8+.06)*rm*${F}*(.55+.45*normal.y)*1.3;}
#include <opaque_fragment>`);q.fragmentShader=f};
 M.customProgramCacheKey=()=>a+F+Wr+s+bs+(lack?1:0);return MC[k]=M}
export const leucht=(c,i=1.5)=>stoff(c,{a:'glatt',emissive:c,emissiveIntensity:i});
export const glas=(c=0xcfe6ff,op=.16)=>{const k='g'+c+op;return MC[k]??=new T.MeshPhysicalMaterial({color:c,roughness:.04,metalness:0,transparent:true,opacity:op,clearcoat:1,clearcoatRoughness:.02,envMapIntensity:2.2,depthWrite:false})};
// ---------- Formen ----------
export const mesh=(g,m,p=[0,0,0],r=[0,0,0])=>{const a=new T.Mesh(g,typeof m=='number'?stoff(m):m);a.position.set(...p);a.rotation.set(...(r||[0,0,0]));a.castShadow=a.receiveShadow=true;return a};
export const kug=(r,m,p,s=[1,1,1],n=40)=>{const a=mesh(new T.SphereGeometry(r,n,Math.round(n*.7)),m,p);a.scale.set(...s);return a};
export const box=(a,b,c,m,p,r,q=.06)=>mesh(new RoundedBoxGeometry(a,b,c,3,Math.min(q,a/2.02,b/2.02,c/2.02)),m,p,r);
export const zyl=(a,b,l,m,p,r,n=40)=>{const e=Math.min(.03,l*.2,Math.max(a,b)*.2);const pt=[[0,-l/2],[b-e,-l/2],[b-e*.3,-l/2+e*.3],[b,-l/2+e],[a,l/2-e],[a-e*.3,l/2-e*.3],[a-e,l/2],[0,l/2]].map(q=>new T.Vector2(Math.max(0,q[0]),q[1]));return mesh(new T.LatheGeometry(pt,n),m,p,r)};
export const kap=(r,l,m,p,ro)=>mesh(new T.CapsuleGeometry(r,l,10,24),m,p,ro);
export const tor=(R,r,m,p,ro,b=6.2832)=>mesh(new T.TorusGeometry(R,r,16,56,b),m,p,ro);
export const dreh=(pts,m,p,r,n=48)=>mesh(new T.LatheGeometry(pts.map(q=>new T.Vector2(...q)),n),m,p,r);
export const gr=(...k)=>{const g=new T.Group();g.add(...k);return g};
export const setz=(o,p,r,s)=>{if(p)o.position.set(...p);if(r)o.rotation.set(...r);if(s!=null)typeof s=='number'?o.scale.setScalar(s):o.scale.set(...s);return o};
export const ohne=o=>{o.traverse(q=>{q.castShadow=false});return o};
/** Schlauch entlang einer Kurve, wird je Bild neu geformt: l.setz([p0,p1,...],r0,r1) */
export function schlauch(m,n=14,k=12){const P=new Float32Array((n+1)*(k+1)*3),N=new Float32Array(P.length),I=[];for(let i=0;i<n;i++)for(let j=0;j<k;j++){const a=i*(k+1)+j,b=a+k+1;I.push(a,b,a+1,b,b+1,a+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(N,3));g.setIndex(I);const o=mesh(g,m);o.frustumCulled=false;
 o.setz=(pts,r0,r1=r0,rf)=>{const c=pts.length==2?new T.LineCurve3(...pts):pts.length==3?new T.QuadraticBezierCurve3(...pts):new T.CatmullRomCurve3(pts);let up=V(.13,.2,1).normalize();const t=V(),b=V(),nn=V(),p=V();for(let i=0;i<=n;i++){const u=i/n;c.getPoint(u,p);c.getTangent(Math.min(.999,Math.max(.001,u)),t);b.crossVectors(t,up).normalize();nn.crossVectors(b,t).normalize();up.copy(nn);const r=rf?rf(u):mix(r0,r1,u);for(let j=0;j<=k;j++){const a=j/k*6.28319,C=Math.cos(a),S=Math.sin(a),q=(i*(k+1)+j)*3;const X=b.x*C+nn.x*S,Y=b.y*C+nn.y*S,Z=b.z*C+nn.z*S;P[q]=p.x+X*r;P[q+1]=p.y+Y*r;P[q+2]=p.z+Z*r;N[q]=X;N[q+1]=Y;N[q+2]=Z}}g.attributes.position.needsUpdate=g.attributes.normal.needsUpdate=true;return o};return o}
/** Fell: kleine Haare auf einer Form. farbe(p,n)->Color, laenge(p,n)->Zahl, kamm(p,n)->Vektor */
export function fell(geo,{n=9000,l=.07,b=.011,farbe,laenge,kamm,seed=7,st=.45}={}){const g=geo.index?geo.toNonIndexed():geo,P=g.attributes.position,N=g.attributes.normal,z=rng(seed),F=[];let s=0;const A=V(),B=V(),C=V(),n0=V(),p=V(),d=V(),e1=V(),e2=V(),c=new T.Color();for(let i=0;i<P.count;i+=3){A.fromBufferAttribute(P,i);B.fromBufferAttribute(P,i+1);C.fromBufferAttribute(P,i+2);s+=B.sub(A).cross(C.sub(A)).length();F.push(s)}
 const po=[],no=[],co=[],ix=[];for(let i=0;i<n;i++){const q=z()*s;let a=0,o=F.length-1;while(a<o){const m=a+o>>1;F[m]<q?a=m+1:o=m}let u=z(),v=z();if(u+v>1){u=1-u;v=1-v}const j=a*3,w2=1-u-v;p.set(0,0,0);n0.set(0,0,0);for(const[k,g2]of[[0,w2],[1,u],[2,v]]){A.fromBufferAttribute(P,j+k);p.addScaledVector(A,g2);A.fromBufferAttribute(N,j+k);n0.addScaledVector(A,g2)}n0.normalize();const L=(laenge?laenge(p,n0):1)*l*(.65+.7*z());if(L<=.001)continue;const km=kamm?kamm(p,n0):V(0,-1,0);d.copy(n0).multiplyScalar(1-st).addScaledVector(km,st);d.x+=(z()-.5)*.35;d.y+=(z()-.5)*.35;d.z+=(z()-.5)*.35;d.normalize();e1.crossVectors(d,n0).normalize();if(!isFinite(e1.x))e1.set(1,0,0);e2.crossVectors(d,e1).normalize();const k0=po.length/3,br=b*(.7+.6*z());c.copy(farbe?farbe(p,n0):new T.Color(0xffffff));const h=.86+.28*z();
  const pu=(o,f,hh)=>{po.push(o.x,o.y,o.z);const m=V().copy(n0).addScaledVector(d,.25).normalize();no.push(m.x,m.y,m.z);co.push(c.r*hh,c.g*hh,c.b*hh)};
  const r0=V().copy(p).addScaledVector(n0,-.012);pu(V().copy(r0).addScaledVector(e1,br),0,h*.62);pu(V().copy(r0).addScaledVector(e1,-br*.5).addScaledVector(e2,br*.87),0,h*.62);pu(V().copy(r0).addScaledVector(e1,-br*.5).addScaledVector(e2,-br*.87),0,h*.62);pu(V().copy(p).addScaledVector(d,L),1,h*1.12);ix.push(k0,k0+1,k0+3,k0+1,k0+2,k0+3,k0+2,k0,k0+3)}
 const r=new T.BufferGeometry();r.setAttribute('position',new T.Float32BufferAttribute(po,3));r.setAttribute('normal',new T.Float32BufferAttribute(no,3));r.setAttribute('color',new T.Float32BufferAttribute(co,3));r.setIndex(ix);const m=mesh(r,stoff(0xffffff,{a:'glatt',r:.85,vertexColors:true,fz:.55,wr:.6,side:T.DoubleSide}));m.castShadow=false;return m}
/** Eckfarben auf eine Form */
export function farben(geo,f){const P=geo.attributes.position,N=geo.attributes.normal,c=new Float32Array(P.count*3),p=V(),n=V();for(let i=0;i<P.count;i++){p.fromBufferAttribute(P,i);n.fromBufferAttribute(N,i);const q=f(p,n);c[i*3]=q.r;c[i*3+1]=q.g;c[i*3+2]=q.b}geo.setAttribute('color',new T.BufferAttribute(c,3));return geo}
export const form=(geo,f)=>{const P=geo.attributes.position,p=V();for(let i=0;i<P.count;i++){p.fromBufferAttribute(P,i);f(p);P.setXYZ(i,p.x,p.y,p.z)}geo.computeVertexNormals();return geo};
export const lw=(c,f=1)=>new T.Color(c).multiplyScalar(f);
export function tafel(w0,h0,f){const c=document.createElement('canvas');c.width=w0;c.height=h0;f(c.getContext('2d'),w0,h0);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t}
// ---------- Szene mit Licht ----------
const pm=new T.PMREMGenerator(ren),EC={};
function umgebung(k1,k2,k3,hi,bo){const k=[k1,k2,k3,hi,bo].join();if(EC[k])return EC[k];const s=new T.Scene();const M=(c,i)=>new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:T.DoubleSide});const r=new T.Mesh(new T.SphereGeometry(20,32,24),new T.ShaderMaterial({side:T.BackSide,uniforms:{a:{value:new T.Color(hi)},b:{value:new T.Color(bo)}},vertexShader:'varying vec3 v;void main(){v=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 v;uniform vec3 a,b;void main(){gl_FragColor=vec4(mix(b,a,smoothstep(-.5,.7,v.y))*.55,1.);}'}));s.add(r);
 const fl=(a,b,c,i,p)=>{const m=new T.Mesh(new T.PlaneGeometry(a,b),M(c,i));m.position.set(...p);m.lookAt(0,0,0);s.add(m)};fl(8,5,k1,9,[6,8,8]);fl(4,9,k2,7,[-11,3,-4]);fl(4,9,k3,7,[11,3,-5]);fl(5,3,0xffffff,4,[-6,7,7]);return EC[k]=pm.fromScene(s,.03).texture}
/** szene({key,rl,rr,hi,bo,bg,nebel,ks,env,pos,weit}) rl/rr = farbiges Gegenlicht links/rechts */
export function szene(o={}){const q={key:0xffe3c0,rl:0x8a5cff,rr:0xff8a3c,hi:0x8fb0ff,bo:0x6a4a5a,bg:0x2b2350,ks:2.6,rs:3.2,env:.62,pos:[4,7,6],weit:4.5,nebel:null,ziel:[0,1,0],map:1024,...o};const s=new T.Scene();s.background=q.bg?.isTexture?q.bg:new T.Color(q.bg);if(q.nebel)s.fog=new T.Fog(q.nebel[0],q.nebel[1],q.nebel[2]);s.environment=umgebung(q.key,q.rl,q.rr,q.hi,q.bo);s.environmentIntensity=q.env;
 const l=new T.DirectionalLight(q.key,q.ks);l.castShadow=true;l.shadow.mapSize.set(q.map,q.map);Object.assign(l.shadow.camera,{left:-q.weit,right:q.weit,top:q.weit,bottom:-q.weit,near:.1,far:60});l.shadow.bias=-.0006;l.shadow.normalBias=.035;s.add(l,l.target);s.L=l;
 const a=new T.DirectionalLight(q.rl,q.rs),b=new T.DirectionalLight(q.rr,q.rs*.9);s.add(a,b,a.target,b.target);s.ra=a;s.rb=b;
 s.licht=(x,y,z)=>{l.position.set(x+q.pos[0],y+q.pos[1],z+q.pos[2]);l.target.position.set(x,y,z);a.position.set(x-6,y+4,z-6);a.target.position.set(x,y,z);b.position.set(x+6,y+3,z-6);b.target.position.set(x,y,z)};s.licht(...q.ziel);s.q=q;return s}
export const punkt=(s,c,i,p,d=6)=>{const l=new T.PointLight(c,i,d,1.6);l.position.set(...p);s.add(l);return l};
/** weicher Verlauf als Hintergrund */
export const verlauf=(...c)=>tafel(16,1024,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));g.fillStyle=q;g.fillRect(0,0,w,h)});
export const schein=(c,r,a=.6)=>{const s=new T.Sprite(new T.SpriteMaterial({map:SCH??=tafel(128,128,(g)=>{const q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.35,'rgba(255,255,255,.35)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,128,128)}),color:c,transparent:true,opacity:a,depthWrite:false,blending:T.AdditiveBlending,fog:false}));s.scale.setScalar(r);return s};let SCH;
// Teilchen: n Kugeln, f(i,t)->[x,y,z,s]
export function teilchen(n,m,geo=new T.SphereGeometry(1,10,8)){const o=new T.InstancedMesh(geo,m,n);o.frustumCulled=false;o.castShadow=false;const D=new T.Object3D();o.f=(fn)=>{for(let i=0;i<n;i++){const q=fn(i);D.position.set(q[0],q[1],q[2]);D.scale.setScalar(Math.max(.0001,q[3]));if(q[4])D.rotation.set(...q[4]);D.updateMatrix();o.setMatrixAt(i,D.matrix)}o.instanceMatrix.needsUpdate=true};return o}
// ---------- Kamera ----------
export const kam=new T.PerspectiveCamera(32,W/H,.05,120);
/** cam(pos,ziel,fov,{fokus,blende,roll,wackel}) */
export function cam(p,z,fov=32,o={}){const t=ZEIT.value,a=(o.hand??1)*.012*Math.hypot(p[0]-z[0],p[1]-z[1],p[2]-z[2])/3;kam.fov=fov;kam.near=.05;kam.far=o.fern||120;kam.position.set(p[0]+wack(t,.5)*a,p[1]+wack(t+9,.45)*a,p[2]);const r=o.ruck||0;kam.up.set(Math.sin(o.roll||0),Math.cos(o.roll||0),0);kam.lookAt(z[0]+wack(t*22,1)*r,z[1]+wack(t*25+3,1)*r,z[2]);kam.updateProjectionMatrix();kam.fokus=o.fokus??kam.position.distanceTo(V(...z));kam.blende=o.blende??1;return kam}
export const zw=(a,b,t)=>a.map((q,i)=>mix(q,b[i],t));
// ---------- Nachbearbeitung ----------
const RT=(a,b,o={})=>new T.WebGLRenderTarget(a,b,{type:T.HalfFloatType,minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:false,...o});
const A=RT(w,h,{samples:window.MSA??4,depthBuffer:true});A.depthTexture=new T.DepthTexture(w,h);A.depthTexture.type=T.UnsignedIntType;
const w2=w/2,h2=h/2,w4=Math.ceil(w/4),h4=Math.ceil(h/4),w8=Math.ceil(w/8),h8=Math.ceil(h/8),AO=RT(w2,h2),AO2=RT(w2,h2),C0=RT(w2,h2),DF=RT(w2,h2),B1=RT(w4,h4),B2=RT(w4,h4),B3=RT(w8,h8),B4=RT(w8,h8);
const Q=new T.Mesh(new T.PlaneGeometry(2,2)),QS=new T.Scene();QS.add(Q);const QC=new T.OrthographicCamera(-1,1,1,-1,0,1);
const VS='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const LIN='uniform float near,far;float lin(float d){return near*far/(far-d*(far-near));}';
const sh=(fs,un)=>new T.ShaderMaterial({vertexShader:VS,fragmentShader:'varying vec2 u;\n'+fs,uniforms:un,depthTest:false,depthWrite:false});
const U={near:{value:.1},far:{value:100},fokus:{value:5},bl:{value:1},asp:{value:new T.Vector2()},zeit:{value:0}};
const mAO=sh(LIN+`uniform sampler2D tD;uniform vec2 tf,px;vec3 P(vec2 q){float z=lin(texture2D(tD,q).x);return vec3((q*2.-1.)*tf*z,z);}
void main(){vec3 p=P(u);if(p.z>60.){gl_FragColor=vec4(1.);return;}vec3 r=P(u+vec2(px.x,0.))-p,l=p-P(u-vec2(px.x,0.)),t=P(u+vec2(0.,px.y))-p,b=p-P(u-vec2(0.,px.y));vec3 dx=abs(r.z)<abs(l.z)?r:l,dy=abs(t.z)<abs(b.z)?t:b;vec3 n=normalize(cross(dy,dx));
float R=.38,s=0.;float a0=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2832;float sr=min(R/(p.z*tf.y)*.5,.12);for(int i=0;i<12;i++){float a=a0+float(i)*2.39996,q=sqrt((float(i)+.5)/12.)*sr;vec3 v=P(u+vec2(cos(a)*tf.y/tf.x,sin(a))*q)-p;float d=length(v);s+=max(0.,dot(v,n)/(d+.001)-.10)*smoothstep(R*1.6,R*.3,d);}
gl_FragColor=vec4(vec3(clamp(1.-s/12.*2.1,0.,1.)),1.);}`,{...U,tD:{value:A.depthTexture},tf:{value:new T.Vector2()},px:{value:new T.Vector2(1/w,1/h)}});
const mAOb=sh(LIN+`uniform sampler2D tA,tD;uniform vec2 px;void main(){float z=lin(texture2D(tD,u).x),s=0.,w=0.;for(int i=-2;i<2;i++)for(int j=-2;j<2;j++){vec2 q=u+(vec2(i,j)+.5)*px;float k=exp(-abs(lin(texture2D(tD,q).x)-z)*9./(1.+z*.1));s+=texture2D(tA,q).r*k;w+=k;}gl_FragColor=vec4(vec3(s/max(w,.001)),1.);}`,{...U,tA:{value:AO.texture},tD:{value:A.depthTexture},px:{value:new T.Vector2(1/w2,1/h2)}});
const COC=`uniform float fokus,bl;float coc(float z){float d=(z-fokus)/z;float s=abs(d)-.10;return clamp(s*2.1*bl,0.,1.);}`;
// halbe Aufloesung: Farbe * AO, alpha = Unschaerfe
const mC0=sh(LIN+COC+`uniform sampler2D tC,tA,tD;void main(){float z=lin(texture2D(tD,u).x);gl_FragColor=vec4(min(texture2D(tC,u).rgb,vec3(14.))*mix(vec3(.16,.09,.14)+texture2D(tA,u).r*vec3(.84,.91,.86),vec3(1.),step(60.,z)),coc(z)*(z<fokus?-1.:1.));}`,{...U,tC:{value:A.texture},tA:{value:AO2.texture},tD:{value:A.depthTexture}});
const mDF=sh(`uniform sampler2D tC;uniform vec2 px;uniform float R;void main(){vec4 c=texture2D(tC,u);float k=abs(c.a);vec3 s=c.rgb;float w=1.,mk=k;float a0=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.28;for(int i=1;i<30;i++){float a=float(i)*2.39996+a0*.18,r=sqrt(float(i)/29.)*R;vec4 q=texture2D(tC,u+vec2(cos(a),sin(a))*r*px);float kq=abs(q.a);float g=(q.a<-.02||kq<=k+.05&&c.a>=-.02?smoothstep(r-1.5,r+1.5,(q.a<-.02?kq:min(kq,k))*R+.6):smoothstep(r-1.5,r+1.5,min(kq,k)*R));g*=1.+.5*smoothstep(1.,3.,max(q.r,max(q.g,q.b)));s+=q.rgb*g;w+=g;if(q.a<0.)mk=max(mk,kq*smoothstep(r-2.,r+2.,kq*R));}gl_FragColor=vec4(s/w,mk);}`,{tC:{value:C0.texture},px:{value:new T.Vector2(1/w2,1/h2)},R:{value:17*SK}});
const mBr=sh(`uniform sampler2D tC;void main(){vec3 c=texture2D(tC,u).rgb;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(.85,1.9,l),1.);}`,{tC:{value:DF.texture}});
const mBl=sh(`uniform sampler2D tC;uniform vec2 d;void main(){vec3 s=texture2D(tC,u).rgb*.204;s+=(texture2D(tC,u+d*1.41).rgb+texture2D(tC,u-d*1.41).rgb)*.304;s+=(texture2D(tC,u+d*3.29).rgb+texture2D(tC,u-d*3.29).rgb)*.094;gl_FragColor=vec4(s,1.);}`,{tC:{value:null},d:{value:new T.Vector2()}});
const mF=sh(LIN+COC+`uniform sampler2D tC,tA,tD,tF,b1,b2;uniform float zeit,bloom,bel,satt,vig,kon;uniform vec3 sch,li,ueb;uniform float uea;float hh(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
vec3 agx(vec3 v){const mat3 m=mat3(.842479,.0784336,.0792237,.0423303,.878469,.0791661,.0423757,.0784336,.879142);v=m*v;v=clamp(log2(max(v,1e-5)),-12.47393,4.026069);v=(v+12.47393)/16.5;vec3 a=v*v,b=a*a;v=15.5*b*a-40.14*b*v+31.96*b-6.868*a*v+.4298*a+.1191*v-.00232;return v;}
vec3 agi(vec3 v){const mat3 m=mat3(1.19688,-.0980209,-.0990297,-.0528969,1.15190,-.0989612,-.0529716,-.0980435,1.15107);return m*v;}
void main(){float z=lin(texture2D(tD,u).x);vec3 c=texture2D(tC,u).rgb*mix(vec3(.16,.09,.14)+texture2D(tA,u).r*vec3(.84,.91,.86),vec3(1.),step(60.,z));vec4 f=texture2D(tF,u);float k=max(f.a,coc(z));c=mix(c,f.rgb,smoothstep(.04,.22,k));
c+=(texture2D(b1,u).rgb*.55+texture2D(b2,u).rgb*.65)*bloom;c*=bel;
float pk=max(c.r,max(c.g,c.b));vec3 n=c;{float s=.74,d=.26;if(pk>s){float np=1.-d*d/(pk+d-s);n=c*np/pk;float g=1.-1./(.16*(pk-np)+1.);n=mix(n,vec3(np),g);}}
c=pow(clamp(n,0.,1.),vec3(1./2.2));c=mix(c,c*c*(3.-2.*c),kon);float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,satt);c+=li*smoothstep(.4,.95,l)+sch*(1.-smoothstep(0.,.45,l));
float v=length((u-vec2(.5,.52))*vec2(.80,.92));c*=1.-vig*smoothstep(.28,.78,v);c=mix(c,ueb,uea);c+=(hh(u*vec2(1080.,1920.)+fract(zeit)*91.7)-.5)*.022*(1.1-l);gl_FragColor=vec4(c,1.);}`,
 {...U,tC:{value:A.texture},tA:{value:AO2.texture},tD:{value:A.depthTexture},tF:{value:DF.texture},b1:{value:B1.texture},b2:{value:B3.texture},bloom:{value:.5},bel:{value:1},satt:{value:1.16},vig:{value:.42},kon:{value:.32},sch:{value:V(.004,-.002,.030)},li:{value:V(.016,.004,-.014)},ueb:{value:V(1,1,1)},uea:{value:0}});
export const GRAD=mF.uniforms;
const pass=(m,z)=>{Q.material=m;ren.setRenderTarget(z);ren.render(QS,QC)};
export function zeig(s,c=kam){U.near.value=c.near;U.far.value=c.far;U.fokus.value=c.fokus;U.bl.value=c.blende;U.zeit.value=ZEIT.value;const ty=Math.tan(c.fov*Math.PI/360);mAO.uniforms.tf.value.set(ty*c.aspect,ty);
 ren.setRenderTarget(A);ren.render(s,c);pass(mAO,AO);pass(mAOb,AO2);pass(mC0,C0);pass(mDF,DF);pass(mBr,B1);const bl=(a,b,x,y)=>{mBl.uniforms.tC.value=a.texture;mBl.uniforms.d.value.set(x,y);pass(mBl,b)};bl(B1,B2,1/w4,0);bl(B2,B1,0,1/h4);bl(B1,B3,1/w8,0);bl(B3,B4,0,1.5/h8);bl(B4,B3,2/w8,0);pass(mF,null)}
// ---------- Schrift ----------
for(const[n,d]of[['Lilita','lilita-one'],['Lucky','luckiest-guy'],['Titan','titan-one']]){const f=new FontFace(n,`url(/t/${d}-latin-400-normal.woff2)`);await f.load();document.fonts.add(f)}
export function txt(s,X,Y,g,c='#fff',{f='Titan',a=1,sc=1,rot=0,rand=.2,max=980,k2='#1a0f2e',dick=.07}={}){if(a<=0||sc<=0)return;x.save();x.globalAlpha=cl(a);x.translate(X,Y);x.rotate(rot);x.font=`${g}px ${f}`;const m=x.measureText(s).width;const q=Math.min(1,max/m)*sc;x.scale(q,q);x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.strokeStyle=k2;x.lineWidth=g*rand;x.shadowColor='rgba(10,0,30,.55)';x.shadowBlur=g*.2;x.shadowOffsetY=g*.08;x.strokeText(s,0,g*dick);x.shadowColor='transparent';x.strokeText(s,0,0);x.fillStyle=c;x.fillText(s,0,0);x.restore()}
const FC={N:'#ffffff',R:'#8fe0ff',B:'#9dffb0',K:'#ffd0f0',W:'#ffc46b',M:'#b8ffe9'};
export const UT={y:1400};
function untertitel(t,Z){const c=Z.C.findLast(c=>t>=c[0]&&t<c[1]);if(!c||(t<2.2&&/^(YOU'RE|SO|COOKED|YOU'RE SO)[,]?$/.test(c[2])))return;const u=(t-c[0]);const s=.78+.22*back(Math.min(1,u/.11),2.6);const fig=c[3]!='N';txt(c[2],540,UT.y,fig?118:112,FC[c[3]],{sc:s,rand:.24,rot:fig?-.035:0})}
/** feste Hook-Schrift, in jedem Video gleich */
function hook(t){if(t>2.1)return;const a=1-sm(1.95,2.1,t),b=back(t<.001?1:.86+t*.9,2),p=1+.02*sin(t,2.6);txt("YOU'RE SO",540,214,120,'#fff',{a,rand:.22});const g=x.createLinearGradient(0,-110,0,110);g.addColorStop(0,'#fff36b');g.addColorStop(.5,'#ffd400');g.addColorStop(1,'#ff9a00');txt('COOKED',540,405,236,g,{a,f:'Lucky',sc:b*p,rand:.17,rot:-.035+.012*sin(t,1.3),dick:.06,max:1000})}
/** COOKED-Messgeraet: w in Prozent */
const MG=tafel;
function messer(t,Z){const S=Z.S;let i=S.findLastIndex(s=>t>=s.t);const vor=i?S[i-1].p:S[0].p,nun=Math.min(S[i].p,320),t0=S[i].t+Math.min(.9,(S[i].z[0]?.[2]-S[i].z[0]?.[1])*.55||.5);let p=i?mix(vor,nun,back((t-t0)/.45,1.6)):S[0].p;const letzte=i==S.length-1,knall=letzte?t0+.25:1e9;const a=sm(2.12,2.4,t);if(a<=0)return;const u=t-knall;
 if(u>1.1)return;const jolt=i&&t>t0?Math.exp(-(t-t0)*5):0,zit=(p>100?3+(p-100)*.035:0)+jolt*16;const X=540+wack(t*30,1)*zit,Y=250+wack(t*33+5,1)*zit*.7+(1-a)*-120;
 x.save();x.globalAlpha=a*(1-sm(.0,.16,u));x.translate(X,Y);const s=(1+.16*jolt+(letzte&&u<0?.12*sm(t0-.1,knall,t):0))*(1+2.2*cl(u/.16));x.scale(s,s);x.rotate(wack(t*19,1)*zit*.002);
 if(u<.16){const B=560,Hh=92;x.shadowColor='rgba(10,0,30,.5)';x.shadowBlur=26;x.shadowOffsetY=10;x.fillStyle='#21143c';rr(-B/2-16,-Hh/2-16,B+32,Hh+32,62);x.fill();x.shadowColor='transparent';x.fillStyle='#fff';rr(-B/2-8,-Hh/2-8,B+16,Hh+16,54);x.fill();x.fillStyle='#37235c';rr(-B/2,-Hh/2,B,Hh,46);x.fill();x.save();rr(-B/2,-Hh/2,B,Hh,46);x.clip();const f=cl(p/100)*B;const g=x.createLinearGradient(-B/2,0,B/2,0);g.addColorStop(0,'#3fe07a');g.addColorStop(.45,'#ffd400');g.addColorStop(.75,'#ff7a1a');g.addColorStop(1,'#ff2447');x.fillStyle=g;x.fillRect(-B/2,-Hh/2,f,Hh);if(p>100){x.fillStyle=`rgba(255,255,255,${.25+.25*Math.sin(t*26)})`;x.fillRect(-B/2,-Hh/2,B,Hh)}x.fillStyle='rgba(255,255,255,.32)';rr(-B/2+18,-Hh/2+9,B-36,20,10);x.fill();x.restore();
 txt('COOKED '+(p>310?'???':Math.round(p)+'%'),0,3,58,'#fff',{rand:.24,dick:.04})}x.restore();
 // Rauch ueber 100 %
 if(p>100&&u<0){for(let j=0;j<9;j++){const q=((t*.9+j*.137)%1),sx=X+(((j*71)%11)/11-.5)*480;x.globalAlpha=.34*(1-q)*cl((p-100)/60)*a;x.fillStyle=j%2?'#efe6ff':'#bfb2d6';x.beginPath();x.arc(sx+Math.sin(q*5+j)*22,Y-44-q*120,16+q*46,0,7);x.fill()}x.globalAlpha=1}
 // Platzen
 if(u>=0){for(let j=0;j<34;j++){const an=j*2.39996,v=300+((j*97)%50)*13,q=cl(u/1.05);x.globalAlpha=1-q*q;x.fillStyle=['#ffd400','#ff2447','#fff','#ff7a1a','#3fe07a'][j%5];x.save();x.translate(X+Math.cos(an)*v*aus(q),Y+Math.sin(an)*v*.7*aus(q)+620*q*q);x.rotate(an+q*9);rr(-15,-9,30+j%4*6,18,5);x.fill();x.restore()}x.globalAlpha=(1-cl(u/.35))*.9;x.strokeStyle='#fff';x.lineWidth=26*(1-cl(u/.35));x.beginPath();x.ellipse(X,Y,90+u*1300,60+u*800,0,0,7);x.stroke();x.globalAlpha=1}}
const rr=(a,b,c,d,r)=>{x.beginPath();x.roundRect(a,b,c,d,r)};export {rr};
// ---------- Film ----------
/** film(Z,{id:{s:Szene,f(u,t,M,d)}}) u = Zeit in der Szene, M(w) = Mundoeffnung Sprecher w, d = Dauer */
export function film(Z,B,{titel=true}={}){window.DUR=Z.D;window.SCHNITTE=Z.S.map(s=>s.t);window.EV=Z.EV||[];
 window.frame=t=>{t=Math.min(t,Z.D-.001);ZEIT.value=t;x.clearRect(0,0,W,H);const i=Z.S.findLastIndex(s=>t>=s.t),S=Z.S[i],d=(Z.S[i+1]?.t??Z.D)-S.t;const M=w=>{const m=Z.M[w];if(!m)return 0;const k=t*24,a=Math.floor(k);return mix(m[a]||0,m[a+1]||0,k-a)};
  GRAD.uea.value=0;GRAD.bel.value=1;const b=B[S.id];UT.y=b.uy||1400;window.AKT=b;b.f(t-S.t,t,M,d,S);zeig(b.s(),kam);if(!window.OHNETXT){if(titel)hook(t);messer(t,Z);untertitel(t,Z)}ren.getContext().finish()};
 window.frame(0);window.ready=true}
/** Zeitpunkt (in der Szene), an dem Zeile k beginnt / endet */
export const ab=(S,k)=>S.z[k][1]-S.t,bis=(S,k)=>S.z[k][2]-S.t;
