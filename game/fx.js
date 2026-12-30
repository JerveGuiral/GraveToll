// Gravetoll's effects: brush-stroke slashes, blade trails, sound waves, sigils, souls and sparks.
// Everything lives in a few pooled meshes and one particle system that moves on the graphics chip,
// so a busy fight costs only a handful of draw calls.
import * as THREE from 'three';
const TAU=Math.PI*2,rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a);
export const rgb=h=>new THREE.Vector3((h>>16&255)/255,(h>>8&255)/255,(h&255)/255);
// light, middle and deep colour for each weapon
export const TINT={glaive:[0xfff3cf,0xffae42,0xc4420e],staff:[0xffffff,0xc8d4e0,0x53687c],hook:[0xeafff8,0x57e4cf,0x0c6a74],maul:[0xfff2b4,0xff7a1c,0xa81a06],tithe:[0xfff2ff,0xd28cff,0x5c1f9a],spade:[0xfbffe0,0xb4dc62,0x3c6a1c],tollham:[0xffffff,0xffd95c,0xb46a00],anchor:[0xf0ffff,0x5ad0e8,0x0e5a7a],pick:[0xf4faff,0x8ab8ff,0x2a4aa0],scythe:[0xfff8d0,0xf0b030,0x8a3a0a],verger:[0xf4fcff,0x7fd0ff,0x1c5a9a],fenscythe:[0xf2fffb,0x9ff0e0,0x23607a],nails:[0xfff0ec,0xff5a48,0x8a0c14],fangs:[0xf2fff8,0x3affc0,0x0a6a5a],reedbow:[0xfff6d8,0xffc24a,0xa8561a],ribbow:[0xfbf0ff,0xb878ff,0x4a1f9a],wickwand:[0xfff2b4,0xff9a2c,0xb83206],choirwand:[0xffffff,0xd0a4ff,0x5a3ad0]};
export const SOUL=[0xfff0ea,0xff9a86,0xd8432c],GOLD=[0xffffff,0xffd070,0xe06a14],MOLTEN=[0xfff0b8,0xff8a2c,0xb32606],EARTH=[0x54473b,0x7a6a55,0x3c332b];
const NOISE=`float h(vec2 q){return fract(sin(dot(q,vec2(127.1,311.7)))*43758.5);}float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
`;
// letters cast into the rim of a bell: x and y run from 0 to 1 across one letter
const GLYPH=`float glyph(vec2 q,float id){vec2 c=abs(q-.5);if(c.x>.42||c.y>.5)return 0.;float w=.075,g=step(abs(q.x-.5),w);
 for(int i=0;i<3;i++){float f=float(i),r=h(vec2(id,f+3.)),y=.18+f*.32;if(r>.3)g=max(g,step(abs(q.y-y),w*.8)*step(r>.65?.5:.1,q.x)*step(q.x,r>.65?.9:r>.45?.5:.9));}
 float s=h(vec2(id,9.));if(s>.5)g=max(g,step(abs((q.x-.5)*(s>.75?1.:-1.)-(q.y-.5)*.8),w));return g;}
`;
const PM={transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor};
const UVV='varying vec2 p;void main(){p=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';
const NV='varying vec2 p;varying vec3 nn,vv;void main(){p=uv;vec4 q=modelViewMatrix*vec4(position,1.);nn=normalMatrix*normal;vv=-q.xyz;gl_Position=projectionMatrix*q;}';
const mk=(frag,u={},vert=UVV)=>new THREE.ShaderMaterial({...PM,uniforms:{k:{value:0},o:{value:1},t:{value:0},s:{value:0},a:{value:rgb(0xffffff)},b:{value:rgb(0xffae42)},c:{value:rgb(0xc4420e)},...u},vertexShader:vert,fragmentShader:NOISE+GLYPH+'uniform float k,o,t,s;uniform vec3 a,b,c;'+frag});
const out='gl_FragColor=vec4(col*al*o,al*oc*o);';

// a crescent stroke. u runs along the sweep, v from the inside to the cutting edge
function arcGeo(span=2.9,n=44,m=5){const P=[],U=[],I=[];for(let i=0;i<=n;i++)for(let j=0;j<=m;j++){const u=i/n,v=j/m,a=u*span,r=.36+.64*v;P.push(Math.cos(a)*r,Math.sin(a)*r,-.16*(1-v)*(1-v));U.push(u,v)}
 for(let i=0;i<n;i++)for(let j=0;j<m;j++){const q=i*(m+1)+j;I.push(q,q+1,q+m+1,q+1,q+m+2,q+m+1)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setIndex(I);return g}
const arcF=`varying vec2 p;uniform float side;void main(){float u=side>0.?p.x:1.-p.x,hd=min(1.02,k*2.9),d=hd-u;if(d<0.)discard;
 float tail=pow(1.-clamp(d/1.02,0.,1.),1.25),fade=1.-smoothstep(.42,1.,k);
 float w=pow(max(0.,sin(3.1416*clamp(u*.93+.05,0.,1.))),.55)*(.12+.62*tail)*(.4+.6*fade)*smoothstep(-.01,.24,d);
 float e=1.-p.y,q=e/max(w,.001),st=n(vec2(u*3.2-t*1.6+s,p.y*24.+s*7.)),st2=n(vec2(u*9.+s,p.y*52.));
 float v=(1.-q)*(.25+.95*tail)*(.3+.8*fade)+(st-.5)*.55*smoothstep(0.,.35,q)+(st2-.5)*.18-(1.-fade)*.42*st;
 if(v<.05||q>1.)discard;vec3 col;float al,oc;
 if(q<.16+.1*st&&v>.3){col=a;al=1.;oc=.9;}else if(v>.52){col=mix(b,a,.3);al=1.;oc=.92;}else if(v>.3){col=b;al=.95;oc=.9;}else if(v>.15){col=c;al=.85;oc=.85;}else{col=c*.22;al=.6;oc=1.;}
 al*=smoothstep(0.,.05,v)*min(1.,fade*2.+.15)*smoothstep(0.,.1,p.x)*smoothstep(1.,.9,p.x);${out}}`;
// a piercing thrust
const lanceF=`varying vec2 p;void main(){float y=p.y,x=abs(p.x-.5)*2.,hd=min(1.,k*3.4);if(y>hd)discard;float fade=1.-smoothstep(.3,1.,k),tp=pow(y,.55)*(1.-smoothstep(.72,1.,y/hd));
 float st=n(vec2(x*9.+s,y*3.-t*5.)),w=tp*(.35+.65*fade)*.9+.02,q=x/w,v=(1.-q)*(.5+.6*fade)+(st-.5)*.6*q;if(v<.06||q>1.)discard;
 vec3 col=v>.62?a:v>.28?b:c;float al=(v>.28?.95:.7)*fade*smoothstep(0.,.18,y),oc=.85;${out}}`;
// a wave of sound running along the ground
const shockF=`varying vec2 p;void main(){vec2 q=p*2.-1.;float r=length(q),an=atan(q.y,q.x);if(r>1.)discard;float st=n(vec2(cos(an)*7.+s,sin(an)*7.+r*2.))*.7+n(vec2(an*9.,s))*.3,d=1.-r;
 float ln=smoothstep(.0,.012,d)*smoothstep(.045+.02*st,.03,d),bk=smoothstep(.36*st+.03,.0,d)*.26,r2=smoothstep(.012,.0,abs(d-.13-.02*st))*.6;
 float v=ln+bk+r2;if(v<.02)discard;vec3 col=mix(b,a,ln);float al=min(.9,v)*(1.-k)*(1.-k*.3),oc=.45;${out}}`;
// the ring of letters around a great bell, with the cracked bell at its heart
const sigilF=`varying vec2 p;float ln(float d,float w){return smoothstep(w,w*.35,abs(d));}
void main(){vec2 q=p*2.-1.;float r=length(q);if(r>1.)discard;float an=atan(q.x,q.y),u=an/6.28318+.5,g=0.;
 g=max(ln(r-.98,.007),ln(r-.94,.004));g=max(g,ln(r-.72,.006));g=max(g,ln(r-.69,.004));g=max(g,step(.94,r)*step(r,.98)*step(.55,fract(u*72.+t*.8)));
 float c1=u*36.-t*.5;if(r>.75&&r<.885)g=max(g,glyph(vec2(fract(c1),(r-.75)/.135),mod(floor(c1),36.)+s));
 g=max(g,ln(abs(fract(u*8.+t*.12)-.5)*r*.78-.0,.007)*step(.6,r)*step(r,.69));
 float y=q.y*2.1+.05,w=y>.62?0.:y>.42?.34*sqrt(max(0.,1.-pow((y-.42)/.2,2.))):y>-.42?.34+.12*pow((.42-y)/.84,2.):y>-.55?.46+(-.42-y)*1.1:0.;float bx=abs(q.x*2.1);
 float ed=smoothstep(.028,.012,abs(bx-w))*step(-.56,y)*step(y,.62);ed=max(ed,step(bx,w)*smoothstep(.02,.008,abs(y+.42)));ed=max(ed,step(length(vec2(q.x*2.1,y+.65)),.06));
 float cr=q.x*2.1-(abs(fract(y*3.)-.5)-.25)*.3;ed=max(ed,step(abs(cr),.014)*step(-.3,y)*step(y,.5));g*=smoothstep(k+.004,k-.02,u);g=max(g,ed*step(r,.5)*smoothstep(k*1.5-.75,k*1.5-.8,y));
 float gl=(.05*smoothstep(1.,.2,r)+.16*smoothstep(.09,.0,abs(r-.96)))*min(1.,k*1.2);vec3 col=mix(b,a,g*.35);float al=max(g*.92,gl),oc=.7*g;${out}}`;
const domeF=`varying vec2 p;varying vec3 nn,vv;void main(){float f=1.-abs(dot(normalize(nn),normalize(vv)));float bd=smoothstep(.12,.0,abs(fract(p.y*5.-t*2.2)-.5)-.02),q=n(vec2(p.x*30.,p.y*9.-t*2.));
 float v=pow(f,2.2)*(.75+.5*q)+bd*.12*q;vec3 col=mix(b,a,pow(f,4.));float al=min(.8,v*.62)*(1.-k)*(1.-k)*smoothstep(0.,.12,p.y-.5+.12),oc=.2;${out}}`;
const pillarF=`varying vec2 p;varying vec3 nn,vv;void main(){float f=abs(dot(normalize(vec3(nn.x,0.,nn.z)),normalize(vec3(vv.x,0.,vv.z))));float st=n(vec2(p.x*22.+s,p.y*2.6-t*5.))*.65+n(vec2(p.x*60.,p.y*5.-t*9.))*.35;
 float v=smoothstep(.0,.7,f)*(1.-p.y)*(1.25-k)*1.1+(st-.55)*.9*(1.-p.y*.6);v*=1.-smoothstep(.35,1.,k);if(v<.3)discard;vec3 col=v>1.05?a:v>.62?b:c;float al=v>.62?.5:.3,oc=.55;al*=1.-smoothstep(.6,1.,p.y);${out}}`;
const funnelF=`varying vec2 p;varying vec3 nn,vv;uniform float dir;void main(){float u=p.x+p.y*.55-t*1.5*dir,st=n(vec2(fract(u)*9.,p.y*13.+s))*.6+n(vec2(fract(u)*26.,p.y*30.-t))*.4;float sw=smoothstep(.32,.0,abs(fract(u*2.+p.y*1.3)-.5));
 float v=st*.75+sw*.42-.42-p.y*.1;v*=smoothstep(0.,.12,p.y)*smoothstep(1.,.72,p.y);if(v<.05)discard;vec3 col=v>.3?a:v>.16?b:c;float al=v>.3?.62:v>.16?.5:.28,oc=.5;${out}}`;
// a crack that tears forward through the ground and glows from below
const fissF=`varying vec2 p;void main(){float y=p.y,hd=min(1.,k*7.);if(y>hd)discard;float j=(n(vec2(y*7.+s,s))-.5)*.5+(n(vec2(y*19.+s,2.))-.5)*.22,x=abs(p.x-.5+j*.5*smoothstep(0.,.1,y))*2.;
 float w=(.34*pow(1.-y,.6)+.03)*(.7+.6*n(vec2(y*24.,s)))*(1.-smoothstep(.55,1.,k)*.8),q=x/w;float br=smoothstep(.05,.0,abs(fract(y*5.+s)-.5)-.0)*step(x,.7*(1.-y))*step(.4,n(vec2(floor(y*5.+s),p.x>.5?1.:4.)));
 float cool=smoothstep(.12,.75,k),gl=smoothstep(3.4,1.,q)*(1.-cool);vec3 col;float al,oc;
 if(q<1.){col=q<.42?mix(a,c,cool):q<.75?mix(b,c*.5,cool):vec3(.03,.015,.01);al=1.;oc=1.;}else{col=b;al=gl*.4+br*(1.-cool)*.5;oc=.05;}
 al*=1.-smoothstep(.8,1.,k);if(al<.01)discard;${out}}`;
const trailF=`varying vec2 p;void main(){float g=p.x,v=p.y,st=n(vec2(g*3.+s-t*2.,v*20.));float f=pow(1.-g,1.5),w=smoothstep(0.,.35,v-(g*.85)+(st-.5)*.45);float q=f*w;if(q<.04)discard;
 vec3 col=q>.66&&v>.8?a:q>.26?b:c;float al=min(.9,q*1.6),oc=.8;${out}}`;
const ghostV=`#include <common>
#include <skinning_pars_vertex>
varying vec3 nn,vv;varying float y;void main(){
#include <skinbase_vertex>
#include <beginnormal_vertex>
#include <skinnormal_vertex>
#include <begin_vertex>
#include <skinning_vertex>
vec4 q=modelViewMatrix*vec4(transformed,1.);y=transformed.y;nn=normalMatrix*objectNormal;vv=-q.xyz;gl_Position=projectionMatrix*q;}`;
const ghostF=`varying vec3 nn,vv;varying float y;void main(){float f=1.-abs(dot(normalize(nn),normalize(vv)));float q=smoothstep(.25,.95,f);vec3 col=mix(c,mix(b,a,q),q);float al=(.16+.84*q)*(1.-k),oc=.2;${out}}`;
// one particle system: 0 streak, 1 ember, 2 smoke, 3 star, 4 orbiting soul, 5 homing soul
const partV=`attribute vec4 iP,iV,iC,iS;uniform float t,g;varying vec2 q;varying vec4 col;varying float k,kd,sd;void main(){q=position.xy*2.;kd=iC.w;col=vec4(iC.rgb,1.);sd=iS.w;float a=t-iP.w,L=iV.w;k=a/L;
 if(a<0.||k>=1.||(g>.5&&kd>1.5&&kd<2.5)){gl_Position=vec4(3.,3.,3.,1.);return;}
 vec3 w,v;float sz=iS.x;
 if(kd<3.5){float dr=iS.z,e=exp(-dr*a);w=iP.xyz+iV.xyz*(dr>.01?(1.-e)/dr:a);w.y-=.5*iS.y*a*a;v=iV.xyz*e;v.y-=iS.y*a;if(w.y<.05&&iS.y>0.){w.y=.05;v.y=0.;}}
 else if(kd<4.5){float r=iV.x*(1.-k*iS.z),th=iS.w+iV.z*a;w=iP.xyz+vec3(cos(th)*r,iV.y*a,sin(th)*r);v=vec3(-sin(th)*r*iV.z-cos(th)*iV.x*iS.z/L,iV.y,cos(th)*r*iV.z-sin(th)*iV.x*iS.z/L);}
 else{float m=k*k;vec3 sd3=normalize(vec3(-iV.z,.001,iV.x));w=iP.xyz+iV.xyz*m+sd3*sin(k*3.1416)*iS.y+vec3(0.,sin(k*3.1416)*iS.z,0.);v=iV.xyz*2.*k/L+(sd3*iS.y+vec3(0.,iS.z,0.))*cos(k*3.1416)*3.1416/L;}
 vec4 m=viewMatrix*vec4(w,1.);vec2 o;
 if(kd<.5||kd>3.5){vec2 d=(viewMatrix*vec4(v,0.)).xy;float l=length(d);d=l>.01?d/l:vec2(0.,1.);float st=kd<.5?sz*(2.+min(l*.7,13.)):sz*(1.6+min(l*.42,6.));sz*=kd<.5?1.-k*.75:(1.-k*k)*min(1.,k*8.);o=d*position.y*st*(kd<.5?1.-k*.6:1.)+vec2(-d.y,d.x)*position.x*sz;}
 else if(kd<1.5)o=position.xy*sz*(1.-k*k)*(.8+.35*sin(a*31.+sd*9.));
 else if(kd<2.5)o=position.xy*sz*(.45+1.5*sqrt(k));
 else{float s0=sin(min(1.,k*1.35+.12)*3.1416),c=cos(sd),s1=sin(sd);o=mat2(c,s1,-s1,c)*position.xy*sz*s0;}
 m.xy+=o;gl_Position=projectionMatrix*m;}`;
const partF=NOISE+`varying vec2 q;varying vec4 col;varying float k,kd,sd;void main(){vec3 c=col.rgb;float al,oc=0.;vec2 x=abs(q);float r=length(q);
 if(kd<.5){float f=1.-x.x/(max(.0,1.-x.y)*.9+.02);if(f<=0.)discard;c=mix(c,vec3(1.),smoothstep(.35,.9,f)*(1.-k));al=smoothstep(0.,.35,f)*(1.-k*k);oc=.3;}
 else if(kd<1.5){if(r>1.)discard;float f=1.-r;c=mix(c,vec3(1.,1.,.94),smoothstep(.5,.85,f));al=f*f*.55+smoothstep(.45,.55,f);al*=1.-k*k;}
 else if(kd<2.5){float z=n(q*1.7+sd*7.)*.6+n(q*4.2+sd*3.+k)*.4,f=1.-r+(z-.5)*.85;if(f<.12)discard;c*=f>.42?1.12:.72;al=.5*(1.-smoothstep(.2,1.,k))*smoothstep(.12,.3,f);oc=1.;}
 else if(kd<3.5){float f=1.-r-x.x*x.y*26.;f=max(f,(1.-r*3.2));if(f<=0.)discard;c=mix(c,vec3(1.),smoothstep(.25,.6,f));al=smoothstep(0.,.3,f);}
 else{float y=q.y*.5+.5,f=1.-x.x/(pow(y,1.4)*(1.-smoothstep(.8,1.,y))*1.1+.001);if(f<=0.)discard;c=mix(c,vec3(1.,.97,.94),smoothstep(.3,.9,f)*y);al=smoothstep(0.,.5,f)*y*(1.-k*.4);oc=.15;}
 gl_FragColor=vec4(c*al,al*oc);}`;

export function makeFx({scene,R,cam,hb,stoneG,stoneMat,calm}){
 let level=2,now=0;const amt=()=>[.35,.65,1][level],lit=o=>{o.traverse(m=>m.layers.enable(1));return o},V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z);
 const pools=[],pool=(n,make)=>{const L=Array.from({length:n},()=>{const m=make();m.visible=false;m.frustumCulled=false;scene.add(lit(m));return{m,t:0,d:0,f:null}});let i=0;pools.push(L);
  return(d,f,pal,delay=0)=>{const q=L[i++%n];q.t=-delay;q.d=d;q.f=f;q.m.visible=false;const u=q.m.material.uniforms;if(pal){u.a.value.copy(rgb(pal[0]));u.b.value.copy(rgb(pal[1]));u.c.value.copy(rgb(pal[2]))}u.s.value=rnd(20);u.o.value=1;return q}};
 const plane=new THREE.PlaneGeometry(1,1),flatP=new THREE.PlaneGeometry(2,2).rotateX(-Math.PI/2),AG=arcGeo(),order=(m,n)=>{m.renderOrder=n;return m};
 const arcs=pool(7,()=>order(new THREE.Mesh(AG,mk(arcF,{side:{value:1}})),5)),
 lances=pool(2,()=>{const g=new THREE.BufferGeometry(),P=[],U=[],I=[];for(const q of[0,1,2]){const c=Math.cos(q*1.047),s=Math.sin(q*1.047),b=P.length/3;for(const[x,y]of[[-1,0],[1,0],[1,1],[-1,1]]){P.push(x*c,x*s,y);U.push(x*.5+.5,y)}I.push(b,b+1,b+2,b,b+2,b+3)}g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setIndex(I);return order(new THREE.Mesh(g,mk(lanceF)),5)}),
 waves=pool(12,()=>order(new THREE.Mesh(flatP,mk(shockF)),3)),hoopsV=pool(6,()=>order(new THREE.Mesh(new THREE.PlaneGeometry(2,2),mk(shockF)),5)),
 sigils=pool(3,()=>order(new THREE.Mesh(flatP,mk(sigilF)),2)),domes=pool(4,()=>order(new THREE.Mesh(new THREE.SphereGeometry(1,36,12,0,TAU,0,Math.PI/2),mk(domeF,{},NV)),6)),
 pillars=pool(5,()=>order(new THREE.Mesh(new THREE.CylinderGeometry(1,1,1,28,1,true).translate(0,.5,0),mk(pillarF,{},NV)),5)),fissures=pool(9,()=>order(new THREE.Mesh(new THREE.PlaneGeometry(1,1).translate(0,.5,0).rotateX(-Math.PI/2).rotateY(Math.PI),mk(fissF)),2));
 // two layers of whirling wind, shown while Cyclone runs
 const funG=k=>new THREE.LatheGeometry(Array.from({length:12},(_,i)=>{const y=i/11;return new THREE.Vector2((.55+1.75*Math.pow(y,1.35))*k,y*2.9)}),36),fun=[1,.72].map((k,i)=>{const m=new THREE.Mesh(funG(k),mk(funnelF,{dir:{value:1+i*.35}},NV));m.visible=false;m.frustumCulled=false;m.renderOrder=5+i;scene.add(lit(m));return m}),whirl=[0,1,2].map(()=>{const m=order(new THREE.Mesh(AG,mk(arcF,{side:{value:1}})),5);m.visible=false;m.frustumCulled=false;m.rotation.order='YXZ';scene.add(lit(m));return m});let wind=0;

 // particles
 const N=1100,F=16,data=new Float32Array(N*F),buf=new THREE.InstancedInterleavedBuffer(data,F,1);buf.setUsage(THREE.DynamicDrawUsage);data.fill(-99);const pg=new THREE.InstancedBufferGeometry();pg.setAttribute('position',new THREE.Float32BufferAttribute([-.5,-.5,0,.5,-.5,0,.5,.5,0,-.5,.5,0],3));pg.setIndex([0,1,2,0,2,3]);['iP','iV','iC','iS'].forEach((a,i)=>pg.setAttribute(a,new THREE.InterleavedBufferAttribute(buf,4,i*4)));pg.instanceCount=N;
 const pm=new THREE.ShaderMaterial({...PM,uniforms:{t:{value:0},g:{value:0}},vertexShader:partV,fragmentShader:partF}),pts=new THREE.Mesh(pg,pm);pts.frustumCulled=false;pts.renderOrder=7;scene.add(lit(pts));let pi=0,dirty=0;
 const colC={};function put(kd,x,y,z,vx,vy,vz,life,size,col,g=0,drag=0,ph=rnd(TAU),wait=0){const i=pi++%N*F,c=colC[col]??=rgb(col);data[i]=x;data[i+1]=y;data[i+2]=z;data[i+3]=now+wait;data[i+4]=vx;data[i+5]=vy;data[i+6]=vz;data[i+7]=life;data[i+8]=c.x;data[i+9]=c.y;data[i+10]=c.z;data[i+11]=kd;data[i+12]=size;data[i+13]=g;data[i+14]=drag;data[i+15]=ph;dirty++}
 function flush(){if(!dirty)return;const n=Math.min(dirty,N),e=pi%N;buf.clearUpdateRanges();if(n>=N)buf.addUpdateRange(0,N*F);else if(e>=n)buf.addUpdateRange((e-n)*F,n*F);else{buf.addUpdateRange(0,Math.max(1,e)*F);buf.addUpdateRange((N-n+e)*F,(n-e)*F)}buf.needsUpdate=true;dirty=0}
 const count=n=>{const q=n*amt();return Math.floor(q)+(Math.random()<q%1?1:0)},pick=a=>a[Math.random()*a.length|0];

 // the ribbon left by the real path of the blade
 const TN=56,tp=new Float32Array(TN*2*3),tu=new Float32Array(TN*2*2),tg=new THREE.BufferGeometry();tg.setAttribute('position',new THREE.BufferAttribute(tp,3).setUsage(THREE.DynamicDrawUsage));tg.setAttribute('uv',new THREE.BufferAttribute(tu,2).setUsage(THREE.DynamicDrawUsage));{const I=[];for(let i=0;i<TN-1;i++)I.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);tg.setIndex(I)}const trail=order(new THREE.Mesh(tg,mk(trailF)),6);trail.frustumCulled=false;trail.visible=false;scene.add(lit(trail));let path=[],blade=null;
 function setBlade(mesh,geo){const a=geo.attributes.position,L=[];for(let i=0;i<a.count;i++)L.push(V().fromBufferAttribute(a,i));const far=p=>L.reduce((b,q)=>q.distanceToSquared(p)>b.distanceToSquared(p)?q:b,L[0]),A=far(L[0]),B=far(A),ax=B.clone().sub(A),len=ax.length();ax.normalize();const wide=(e,s)=>{let w=0;for(const q of L){const d=q.clone().sub(e),t=d.dot(ax)*s;if(t<len*.3)w=Math.max(w,d.addScaledVector(ax,-t*s).length())}return w},tipA=wide(A,1)>wide(B,-1),tip=(tipA?A:B).clone(),base=tip.clone().addScaledVector(ax,(tipA?1:-1)*Math.min(.95,len*.5));blade={mesh,tip,base}}
 const cr=(a,b,c,d,t)=>{const o=V();for(const k of['x','y','z'])o[k]=.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t*t*t);return o};
 function trailStep(on,pal,life=.17){path=path.filter(q=>now-q.t<life);if(on&&blade){blade.mesh.updateWorldMatrix(true,false);path.push({a:blade.tip.clone().applyMatrix4(blade.mesh.matrixWorld),b:blade.base.clone().applyMatrix4(blade.mesh.matrixWorld),t:now});if(pal){const u=trail.material.uniforms;u.a.value.copy(rgb(pal[0]));u.b.value.copy(rgb(pal[1]));u.c.value.copy(rgb(pal[2]))}}
  const n=path.length;trail.visible=n>1;if(n<2)return;const sub=Math.max(1,Math.min(6,Math.floor((TN-1)/(n-1)))),P=[];for(let i=0;i<n-1;i++){const q=[path[Math.max(0,i-1)],path[i],path[i+1],path[Math.min(n-1,i+2)]];for(let j=0;j<sub;j++)P.push([cr(q[0].a,q[1].a,q[2].a,q[3].a,j/sub),cr(q[0].b,q[1].b,q[2].b,q[3].b,j/sub),q[1].t+(q[2].t-q[1].t)*j/sub])}P.push([path[n-1].a,path[n-1].b,path[n-1].t]);const m=Math.min(TN,P.length);
  for(let i=0;i<m;i++){const[a,b,t]=P[P.length-m+i],g=Math.min(1,Math.max((now-t)/life,1-i/(m*.45)));tp.set([b.x,b.y,b.z,a.x,a.y,a.z],i*6);tu.set([g,0,g,1],i*4)}tg.attributes.position.needsUpdate=tg.attributes.uv.needsUpdate=true;tg.setDrawRange(0,(m-1)*6)}

 // afterimages: Maren's pose, frozen in light
 const ghosts=Array.from({length:6},()=>{const src=hb.mesh.skeleton,sk=new THREE.Skeleton(src.bones,src.boneInverses);sk.update=()=>{};const m=new THREE.SkinnedMesh(hb.mesh.geometry,mk(ghostF,{},ghostV));m.bind(sk,hb.mesh.bindMatrix);m.frustumCulled=false;m.visible=false;m.renderOrder=4;scene.add(lit(m));return{m,sk,t:9,d:1}});let gi=0;
 function after(pal,d=.32){if(!level)return;const q=ghosts[gi++%(level>1?6:3)],u=q.m.material.uniforms;hb.o.updateMatrixWorld(true);hb.mesh.skeleton.update();if(!q.sk.boneTexture)q.sk.computeBoneTexture();q.sk.boneMatrices.set(hb.mesh.skeleton.boneMatrices);q.sk.boneTexture.needsUpdate=true;u.a.value.copy(rgb(pal[0]));u.b.value.copy(rgb(pal[1]));u.c.value.copy(rgb(pal[2]));q.t=0;q.d=d;q.m.visible=true}

 // gravestones that burst out of the ground
 const SN=18,st=new THREE.InstancedMesh(stoneG,stoneMat,SN),SL=Array.from({length:SN},()=>({t:9,d:1}));st.frustumCulled=false;st.count=SN;scene.add(st);let sti=0;const M=new THREE.Matrix4(),Q=new THREE.Quaternion(),E=new THREE.Euler();
 function erupt(x,z,r,n,wait=0,d=1.25){for(let i=0;i<n;i++){const a=i/n*TAU+rnd(-.2,.2),R0=r*rnd(.85,1.1);Object.assign(SL[sti++%SN],{t:-wait-rnd(.06),d,x:x+Math.sin(a)*R0,z:z+Math.cos(a)*R0,a,s:rnd(.7,1.15),lean:rnd(.25,.55)})}}

 // screen: a glow around every effect, and ripples when a great bell sounds
 const oc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),tri=new THREE.BufferGeometry();tri.setAttribute('position',new THREE.Float32BufferAttribute([-1,-1,0,3,-1,0,-1,3,0],3));const full=(frag,u,o={})=>{const m=new THREE.Mesh(tri,new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:u,vertexShader:'varying vec2 p;void main(){p=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:frag,...o}));m.frustumCulled=false;const s=new THREE.Scene();s.add(m);s.matrixWorldAutoUpdate=false;return{s,u}};
 const rt=()=>new THREE.WebGLRenderTarget(4,4,{depthBuffer:false}),A=rt(),B=rt();let shotT=null;const sz=new THREE.Vector2();
 const blur=full('varying vec2 p;uniform sampler2D m;uniform vec2 d;void main(){vec3 c=texture2D(m,p).rgb*.2;c+=(texture2D(m,p+d*1.4).rgb+texture2D(m,p-d*1.4).rgb)*.17;c+=(texture2D(m,p+d*3.3).rgb+texture2D(m,p-d*3.3).rgb)*.12;c+=(texture2D(m,p+d*5.8).rgb+texture2D(m,p-d*5.8).rgb)*.075;c+=(texture2D(m,p+d*8.8).rgb+texture2D(m,p-d*8.8).rgb)*.035;gl_FragColor=vec4(c,1.);}',{m:{value:null},d:{value:new THREE.Vector2()}}),
 add=full('varying vec2 p;uniform sampler2D m;uniform float g;void main(){vec3 c=texture2D(m,p).rgb*g;gl_FragColor=vec4(c,0.);}',{m:{value:null},g:{value:.85}},{transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor}),
 warpS=full('varying vec2 p;uniform sampler2D m;uniform vec4 w[3];uniform float as,z;uniform vec2 c;void main(){vec2 o=vec2(0.);for(int i=0;i<3;i++){vec2 d=(p-w[i].xy)*vec2(as,1.);float l=length(d),e=(l-w[i].z)/(.05+w[i].z*.22);if(w[i].w>0.&&abs(e)<1.)o-=d/max(l,.001)/vec2(as,1.)*(1.-e*e)*w[i].w*(e<0.?1.:.6);}vec2 r=(p-c)*z;vec3 q=vec3(texture2D(m,p+o*1.08-r).r,texture2D(m,p+o-r*.6).g,texture2D(m,p+o*.92-r*.3).b);gl_FragColor=vec4(q,1.);}',{m:{value:null},w:{value:[0,1,2].map(()=>new THREE.Vector4())},as:{value:1},z:{value:0},c:{value:new THREE.Vector2(.5,.5)}});
 const wl=[0,1,2].map(()=>({t:9,d:1}));let wi=0,punch=0,flashV=0,shakeOn=true;const pc=V();
 function warp(x,z,r,d=.6,s=.03,y=.6){if(level<2||calm||!shakeOn)return;Object.assign(wl[wi++%3],{x,y,z,r,t:0,d,s})}
 function render(dt){flush();const s=R.getDrawingBufferSize(sz);let any=false;if(level>1){const w=Math.max(2,Math.round(s.x/4)),h=Math.max(2,Math.round(s.y/4)),U=warpS.u;if(A.width!==w||A.height!==h){A.setSize(w,h);B.setSize(w,h)}
   U.as.value=s.x/s.y;wl.forEach((q,i)=>{q.t+=dt;const v=U.w.value[i];if(q.t>=q.d){v.w=0;return}any=true;const k=q.t/q.d;pc.set(q.x,q.y,q.z).project(cam);const cx=pc.x*.5+.5,cy=pc.y*.5+.5;pc.set(q.x+q.r,q.y,q.z).project(cam);v.set(cx,cy,Math.abs(pc.x*.5+.5-cx)*U.as.value*(1-(1-k)**2),q.s*(1-k))});
   punch=Math.max(0,punch-dt*3.2);U.z.value=punch*punch*.035;if(punch>0)any=true;
   if(any){if(!shotT||shotT.image.width!==s.x||shotT.image.height!==s.y){shotT?.dispose();shotT=new THREE.FramebufferTexture(s.x,s.y);shotT.minFilter=shotT.magFilter=THREE.LinearFilter}R.copyFramebufferToTexture(new THREE.Vector2(0,0),shotT);U.m.value=shotT;R.autoClear=false;R.render(warpS.s,oc);R.autoClear=true}
   const bg=scene.background,au=scene.matrixWorldAutoUpdate;scene.background=null;scene.matrixWorldAutoUpdate=false;cam.layers.set(1);pm.uniforms.g.value=1;R.setRenderTarget(A);R.render(scene,cam);cam.layers.set(0);pm.uniforms.g.value=0;scene.background=bg;scene.matrixWorldAutoUpdate=au;
   blur.u.m.value=A.texture;blur.u.d.value.set(1/w,0);R.setRenderTarget(B);R.render(blur.s,oc);blur.u.m.value=B.texture;blur.u.d.value.set(0,1/h);R.setRenderTarget(A);R.render(blur.s,oc);R.setRenderTarget(null);add.u.m.value=A.texture;add.u.g.value=.36+flashV*.7;R.autoClear=false;R.render(add.s,oc);R.autoClear=true}
  flashV=Math.max(0,flashV-dt*3.5)}

 const F2={lit,put,count,setBlade,trailStep,after,erupt,warp,render,get now(){return now},get level(){return level},set level(v){level=v;if(v<2)punch=flashV=0},set shakeOn(v){shakeOn=v},
  punch(v){if(!calm&&shakeOn)punch=Math.max(punch,v)},flash(v){if(!calm)flashV=Math.max(flashV,v)},
  step(dt){now+=dt;pm.uniforms.t.value=now;trail.material.uniforms.t.value=now;
   for(const L of pools)for(const q of L)if(q.f){q.t+=dt;if(q.t<0)continue;const k=q.t/q.d;if(k>=1){q.m.visible=false;q.f=null;continue}const u=q.m.material.uniforms;q.m.visible=true;u.t.value=now;u.k.value=k;q.f(k,u,q.m,q.t)}
   for(const q of ghosts)if(q.m.visible){q.t+=dt;q.m.material.uniforms.k.value=Math.min(1,q.t/q.d);if(q.t>=q.d)q.m.visible=false}
   SL.forEach((s,i)=>{s.t+=dt;let y=-9;if(s.t>0&&s.t<s.d){const u=Math.min(1,s.t/.13),e=s.d-s.t;y=(-1.1+1.35*(1-(1-u)**3))-(e<.35?(.35-e)*4:0);if(!s.p){s.p=1;for(let j=count(3);j--;)put(2,s.x,.2,s.z,rnd(-1,1),rnd(.6,1.6),rnd(-1,1),rnd(.5,.9),rnd(.7,1.2),0x6b5e50,0,2)}}else if(s.t>=s.d)s.p=0;if(y<-8)M.makeScale(0,0,0);else M.compose(V(s.x,y,s.z),Q.setFromEuler(E.set(s.lean,s.a,0,'YXZ')),V(s.s,s.s*1.15,s.s));st.setMatrixAt(i,M)});st.instanceMatrix.needsUpdate=true},
  clear(){for(const L of pools)for(const q of L){q.f=null;q.m.visible=false}for(const q of ghosts)q.m.visible=false;for(const s of SL)s.t=99;for(const q of wl)q.t=9;path=[];trail.visible=false;F2.wind(0);data.fill(-99);dirty=N;punch=flashV=0},
  // ---- building blocks ----
  // a slash: tilt leans the stroke over, roll turns it on edge
  slash(x,y,z,dir,{r=2.9,side=1,d=.34,pal=TINT.glaive,tilt=0,upright=false,wait=0,o=1}={}){const q=arcs(d,(k,u,m)=>{m.scale.setScalar(r*(1+k*.12))},pal,wait);q.m.material.uniforms.side.value=side;q.m.material.uniforms.o.value=o;q.m.position.set(x,y,z);q.m.rotation.order='YXZ';
   if(upright)q.m.rotation.set(0,dir-Math.PI/2,-.95,'YXZ');else{q.m.rotation.set(-Math.PI/2,0,dir-Math.PI/2-1.45,'YXZ');q.m.quaternion.premultiply(new THREE.Quaternion().setFromAxisAngle(V(Math.sin(dir),0,Math.cos(dir)),tilt))}return q},
  lance(x,y,z,dir,L,pal,w=.42){const q=lances(.3,(k,u,m)=>{m.scale.set(w*(1-k*.5),w*(1-k*.5),L*(1+k*.12))},pal);q.m.position.set(x,y,z);q.m.rotation.set(0,dir,0)},
  wave(x,z,r,d=.45,pal=GOLD,wait=0){const q=waves(d,(k,u,m)=>{m.scale.setScalar(.3+r*(1-(1-k)**2.4))},pal,wait);q.m.position.set(x,.09+rnd(.02),z);return q},
  // an upright ring, facing along dir
  ringAt(x,y,z,dir,r,pal,d=.28,wait=0){const q=hoopsV(d,(k,u,m)=>{m.scale.setScalar(.1+r*(1-(1-k)**2))},pal,wait);q.m.position.set(x,y,z);q.m.rotation.set(0,dir,0)},
  sigil(x,z,r,d,pal=GOLD,{grow=.35,hold=.7,o=1}={}){const q=sigils(d,(k,u,m)=>{u.k.value=Math.min(1.01,k/grow);u.o.value=o*(k>hold?1-(k-hold)/(1-hold):1);m.scale.setScalar(r*(.9+.1*Math.min(1,k/grow)))},pal);q.m.position.set(x,.075,z);return q},
  dome(x,z,r,d=.6,pal=GOLD,wait=0){const q=domes(d,(k,u,m)=>{const s=.2+r*(1-(1-k)**2.2);m.scale.set(s,s*.62,s)},pal,wait);q.m.position.set(x,0,z)},
  pillar(x,z,r,h,d=.5,pal=GOLD,wait=0){const q=pillars(d,(k,u,m)=>{m.scale.set(r*(1-k*.45),h*Math.min(1,k*6),r*(1-k*.45))},pal,wait);q.m.position.set(x,0,z)},
  fissure(x,z,dir,L,w=1.3,d=1.7,pal=MOLTEN,wait=0){const q=fissures(d,()=>{},pal,wait);q.m.position.set(x,.045+rnd(.01),z);q.m.rotation.set(0,dir,0);q.m.scale.set(w,1,L)},
  // ---- particles ----
  sparks(x,y,z,n,dir,spread,sp,pal=GOLD,{life=.42,size=.085,g=9,up=2.5}={}){for(let i=count(n);i--;){const a=dir===undefined?rnd(TAU):dir+rnd(-spread,spread),v=sp*rnd(.35,1);put(0,x,y,z,Math.sin(a)*v,rnd(-.3,1)*up,Math.cos(a)*v,life*rnd(.6,1.2),size*rnd(.7,1.4),pal[Math.random()<.35?0:1],g,2.2)}},
  embers(x,y,z,n,r,pal=GOLD,{life=1,size=.11,up=1.6,sp=1}={}){for(let i=count(n);i--;){const a=rnd(TAU),q=r*Math.sqrt(rnd());put(1,x+Math.sin(a)*q,y+rnd(.4),z+Math.cos(a)*q,rnd(-sp,sp),up*rnd(.4,1.3),rnd(-sp,sp),life*rnd(.6,1.3),size*rnd(.6,1.4),pal[1+(Math.random()<.4)],-.6,.9)}},
  dust(x,z,n,r,sp=2.5,col=EARTH,size=1.3){for(let i=count(n);i--;){const a=rnd(TAU);put(2,x+Math.sin(a)*r,.25,z+Math.cos(a)*r,Math.sin(a)*sp*rnd(.5,1.1),rnd(.3,1),Math.cos(a)*sp*rnd(.5,1.1),rnd(.5,1),size*rnd(.7,1.4),pick(col),0,2.6)}},
  star(x,y,z,s,c=0xffe2a0,d=.2){put(3,x,y,z,0,0,0,d,s,c,0,0,rnd(-.5,.5))},
  orbit(x,y,z,n,r,{rise=1.5,spin=5,close=.8,life=.8,size=.16,pal=SOUL,wait=0}={}){for(let i=count(n);i--;)put(4,x,y+rnd(.6),z,r*rnd(.75,1.1),rise*rnd(.6,1.3),spin*rnd(.8,1.2),life*rnd(.7,1.1),size*rnd(.7,1.3),pal[Math.random()<.3?0:1],0,close,rnd(TAU),rnd(wait))},
  home(x,y,z,X,Y,Z,n,pal=SOUL,{life=.5,size=.17,bow=1}={}){for(let i=count(n)||1;i--;)put(5,x+rnd(-.2,.2),y+rnd(-.2,.2),z+rnd(-.2,.2),X-x,Y-y,Z-z,life*rnd(.75,1.2),size*rnd(.7,1.2),pal[Math.random()<.3?0:1],rnd(-bow,bow),rnd(0,bow),0)},
  // the storm around Maren; v runs from 0 to 1
  wind(v,x=0,z=0,t=0,pal=SOUL){wind=v;for(const m of fun)m.visible=v>.01&&level>0;whirl.forEach((m,i)=>m.visible=v>.01&&(level>0||i<2));if(v<=.01)return;fun.forEach((m,i)=>{const u=m.material.uniforms;u.t.value=now;u.o.value=v*(i?1.:.85);if(pal){u.a.value.copy(rgb(pal[0]));u.b.value.copy(rgb(pal[1]));u.c.value.copy(rgb(pal[2]))}m.position.set(x,0,z);m.scale.set(.75+.35*v,.55+.45*v,.75+.35*v)});
   whirl.forEach((m,i)=>{const u=m.material.uniforms;u.t.value=now;u.k.value=.36;u.o.value=v;if(pal){u.a.value.copy(rgb(pal[0]));u.b.value.copy(rgb(pal[1]));u.c.value.copy(rgb(pal[2]))}m.position.set(x,.6+i*.55,z);m.rotation.set(-Math.PI/2+.1*Math.sin(now*7+i*2),0,0,'YXZ');m.rotation.order='YXZ';m.rotateZ(now*(17+i*2)+i*2.1);m.scale.setScalar(2.5+i*.42)})}};
 return F2}
// a flying crescent has its own mesh so several can be in the air at once
export function shotMesh(scene,fx){const G=new THREE.Group(),geo=arcGeo(),L=[0,1,2].map(i=>{const m=new THREE.Mesh(geo,mk(arcF,{side:{value:1}}));m.renderOrder=5;m.frustumCulled=false;m.position.y=-i*.55;m.scale.setScalar(1-i*.14);const u=m.material.uniforms;u.s.value=i*3+rnd(9);G.add(m);return m});G.visible=false;scene.add(fx.lit(G));
 G.userData.tint=pal=>{for(const m of L){const u=m.material.uniforms;u.a.value.copy(rgb(pal[0]));u.b.value.copy(rgb(pal[1]));u.c.value.copy(rgb(pal[2]))}};G.userData.set=(o,t)=>L.forEach((m,i)=>{const u=m.material.uniforms;u.k.value=.37;u.t.value=t*1.6;u.o.value=o*[1,.5,.25][i];m.visible=i===0||fx.level>0&&(i<2||fx.level>1)});return G}
export const bellM=()=>new THREE.ShaderMaterial({...PM,uniforms:{o:{value:0},t:{value:0},x:{value:0}},vertexShader:'varying vec3 n0,v0,p0;void main(){vec4 p=modelViewMatrix*vec4(position,1.);n0=normalMatrix*normal;v0=-p.xyz;p0=position;gl_Position=projectionMatrix*p;}',
 fragmentShader:NOISE+GLYPH+`varying vec3 n0,v0,p0;uniform float o,t,x;void main(){float f=pow(1.-abs(dot(normalize(n0),normalize(v0))),1.6),u=atan(p0.x,p0.z)/6.28318+.5,g=0.,y=p0.y;
 if(y>.72&&y<1.14){float c=u*14.+t*.25;g=glyph(vec2(fract(c),(y-.72)/.42),floor(c));}g=max(g,smoothstep(.035,.015,abs(y-.66)));g=max(g,smoothstep(.035,.015,abs(y-1.2)));g=max(g,smoothstep(.05,.02,abs(y-.12)));g=max(g,smoothstep(.03,.012,abs(y-2.05)));
 float cr=(u-.5)*7.-(abs(fract(y*1.7)-.5)-.25)*.9;g=max(g,smoothstep(.09,.04,abs(cr))*step(.1,y)*step(y,1.9)*step(0.,p0.z));
 float d=n(vec2(u*24.,y*7.))*.7+n(vec2(u*60.,y*19.))*.3;if(d<x)discard;float ed=smoothstep(.12,.0,d-x)*step(.01,x);
 vec3 col=mix(vec3(.42,.12,.03),vec3(1.,.66,.24),smoothstep(.15,.85,f));col=mix(col,vec3(1.,.9,.62),max(g,ed));float al=min(1.,f*.6+.42+g*.6+ed)*o;gl_FragColor=vec4(col*al,al*.9);}`});
