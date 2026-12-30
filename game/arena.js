// Builds a whole place: ground, walls, houses, plants, sky and weather. The pieces of scenery are made in Blender.
import * as THREE from 'three';
import {groundMesh,loadGround,living} from './biomes.js';
import {makeLand,outline} from './land.js';
const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a),clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),TAU=Math.PI*2;
// join coloured primitives into one geometry: [geometry, colour, x,y,z, rx,ry,rz, sx,sy,sz]
export function model(parts){
 const pos=[],nor=[],col=[],m=new THREE.Matrix4(),q=new THREE.Quaternion(),c=new THREE.Color();
 for(const [g0,color,x=0,y=0,z=0,rx=0,ry=0,rz=0,sx=1,sy=1,sz=1] of parts){
  const g=g0.index?g0.toNonIndexed():g0.clone();
  m.compose(V(x,y,z),q.setFromEuler(new THREE.Euler(rx,ry,rz)),V(sx,sy,sz));g.applyMatrix4(m);
  c.set(color);const p=g.attributes.position;for(const v of p.array)pos.push(v);for(const v of g.attributes.normal.array)nor.push(v);
  for(let i=0;i<p.count;i++)col.push(c.r,c.g,c.b)}
 const g=new THREE.BufferGeometry();
 g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));return g}
export const box=new THREE.BoxGeometry(1,1,1),cyl=new THREE.CylinderGeometry(1,1,1,7),cone=new THREE.ConeGeometry(1,1,7),taper=new THREE.CylinderGeometry(.65,1,1,7),roof=new THREE.ConeGeometry(1,1,4);
const slab=new THREE.Shape();slab.moveTo(-.38,-.7);slab.lineTo(-.38,.35);slab.quadraticCurveTo(-.36,.72,0,.74);slab.quadraticCurveTo(.36,.72,.38,.35);slab.lineTo(.38,-.7);
export const slabG=new THREE.ExtrudeGeometry(slab,{depth:.14,bevelSize:.035,bevelThickness:.035,bevelSegments:2}),rock=new THREE.SphereGeometry(1,20,14);
{const p=rock.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=1+.14*Math.sin(x*3+y*2)+.1*Math.sin(z*5+x);p.setXYZ(i,x*k,y*k,z*k)}rock.computeVertexNormals()}
export const bellG=new THREE.LatheGeometry([[0,2.5],[.5,2.48],[.82,2.3],[.98,1.9],[1.05,1.3],[1.2,.7],[1.5,.25],[1.68,.05],[1.66,-.05],[1.45,.02],[1.1,.6]].map(q=>new THREE.Vector2(...q)),40);
export const THEMES={
 stilt:{sky:0x15212e,far:44,near:14,hemi:[0x8fb0d8,0x3a3a40,2.3],sun:[0xbfd8ff,3.4],fire:[0xff8a3a,3.6],moon:0xb8cbe0,halo:[0x2b4056,0x3c566e],mist:.26,mistC:0x9fb8cc,reeds:170,reed:[0x4d5440,0x2a3a34,0x3b2a22],trees:0x0c1219,top:[0x3f5a3a,.35]},
 causeway:{sky:0x0c2a31,far:38,near:12,hemi:[0x84ccd4,0x1f3a40,2.3],sun:[0xb4f0f0,3.2],fire:[0x3fe8d4,2.6],moon:0x8fd8d8,halo:[0x174a50,0x22686c],mist:.34,mistC:0x8fd0d0,reeds:90,reed:[0x2f6a50,0x1f4a48,0x7a8a4a],trees:0x08171a,top:[0x3f8a70,.55]},
 works:{sky:0x2c100a,far:40,near:12,hemi:[0xd88a68,0x5a2010,2.2],sun:[0xffb888,3],fire:[0xff5a1a,6],moon:0xff7a3a,halo:[0x6a2412,0x9a3a16],mist:.3,mistC:0x3a2018,reeds:0,reed:[0,0,0],trees:0x120a08,top:[0x1a1210,.5]},
 reeds:{sky:0x8a6430,far:34,near:11,hemi:[0xffe0a0,0x5a4a20,2.3],sun:[0xffdc94,4.4],fire:[0xffa040,3.4],moon:0xffe8a8,halo:[0xa87a38,0xd0a050],mist:.34,mistC:0xffdc9a,reeds:620,reed:[0xd8a848,0xa87a2c,0x6a3a1c],trees:0x3a2a18,leaf:0xc05a20,top:[0xd8a040,.35]},
 chapel:{sky:0x17184a,far:40,near:12,hemi:[0x9aa0ff,0x3a2a5a,2.3],sun:[0xb8dcff,3.4],fire:[0xc06aff,3.6],moon:0x8fd0ff,halo:[0x2a2f7a,0x3f56a8],mist:.3,mistC:0x8a90ff,reeds:130,reed:[0x5a3a8a,0x2f5a7a,0x8a3a6a],trees:0x0d0c26,top:[0x6a7ac8,.4]},
 tower:{sky:0x1c2a46,far:46,near:15,hemi:[0xa8c4f4,0x5a6484,2],sun:[0xd4e4ff,2.9],fire:[0xffa040,3.6],moon:0xeef4ff,halo:[0x33507c,0x4a7098],mist:.3,mistC:0xdfeaff,reeds:70,reed:[0xb8c4d8,0x7a86a0,0xe8f0ff],trees:0x141a2a,top:[0xe8f2ff,1]},
 pale:{sky:0xd8a47c,far:44,near:15,hemi:[0xffe8cc,0x9a6a4a,2.3],sun:[0xfff0d0,4.6],fire:[0xffa050,2.4],moon:0xfffbe8,halo:[0xf0c890,0xffe4b0],mist:.24,mistC:0xffe8c8,reeds:46,reed:[0xb08a58,0x8a6440,0xd8b888],trees:0x9a6a50,top:[0xf8eee4,.45]},
 moth:{sky:0x0d2a34,far:38,near:12,hemi:[0x8ae0d8,0x402c5a,2.3],sun:[0xc0fff0,2.9],fire:[0xff6ac0,3.6],moon:0xb8ffe4,halo:[0x1f5a5c,0x2f8078],mist:.34,mistC:0x7ae0c8,reeds:190,reed:[0x2a6a5a,0x3a8a62,0x8a4a9a],trees:0x07161c,top:[0x3f7a58,.5]},
 red:{sky:0x34101a,far:42,near:13,hemi:[0xc8b0b8,0x40283a,2.3],sun:[0xffc8a8,3.2],fire:[0xff2a1a,5],moon:0xff3a28,halo:[0x7a1018,0xb01c1c],mist:.3,mistC:0x6a1418,reeds:0,reed:[0,0,0],trees:0x1a0508,top:[0x3a1a20,.4]},
 crag:{sky:0x24344e,far:46,near:16,hemi:[0xb4d0f8,0x5a6484,2.1],sun:[0xffe8cc,3.6],fire:[0x6aa8ff,2.8],moon:0xfff0d8,halo:[0x3f5c88,0x5a7fb0],mist:.34,mistC:0xe4eeff,reeds:60,reed:[0x8a94a8,0x5a6880,0xe8f0ff],trees:0x18202e,top:[0xe6f0ff,.85]}};
const puffC=document.createElement('canvas');puffC.width=puffC.height=64;{const x=puffC.getContext('2d'),g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,64,64)}const puff=new THREE.CanvasTexture(puffC);

// ---------- scenery from Blender ----------
const GEO={},b64=(t,s)=>new t(Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer),sets={};
export const loadSet=n=>sets[n]??=import(`./props/${n}.js`).then(m=>{for(const k in m.default){const d=m.default[k],g=new THREE.BufferGeometry(),p=b64(Int16Array,d.p),f=new Float32Array(p.length);for(let i=0;i<p.length;i++)f[i]=p[i]/256;g.setAttribute('position',new THREE.BufferAttribute(f,3));g.setAttribute('normal',new THREE.BufferAttribute(b64(Int8Array,d.n),3,true));g.setAttribute('color',new THREE.BufferAttribute(b64(Uint8Array,d.c),4,true));g.setIndex(new THREE.BufferAttribute(b64(Uint16Array,d.i),1));g.computeBoundingSphere();GEO[k]??=g;GEO[n+'/'+k]=g}}).catch(e=>{delete sets[n];throw e});
export const loadPlace=n=>Promise.all([loadGround(n),loadSet('shared'),loadSet(n)]);
export const geo=(n,k)=>GEO[n+'/'+k]||GEO[k];
// scenery picks up what falls on it (moss, soot, dust or snow), glows where it should, and thins out when it stands in front of Maren
export const hv={value:new THREE.Vector3()},fade={value:1};
const FADE=`if(fade>.5){vec3 fq=-vViewPosition;float fs=fq.z/hv.z;if(fs<.93&&fs>.1){vec2 fe=fq.xy/fs-hv.xy;fe.y*=.8;float fa=smoothstep(1.3,2.7,length(fe));if(max(fa,.14)<fract(52.98*fract(dot(floor(gl_FragCoord.xy),vec2(.0671,.00583)))))discard;}}`;
export const propM=(c,k,wind)=>{const m=new THREE.MeshLambertMaterial({vertexColors:true}),q=new THREE.Color(c);m.onBeforeCompile=s=>{Object.assign(s.uniforms,{tc:{value:q},tk:{value:k},hv,fade},wind?wind.u:{});s.vertexShader='varying float vUp;\n'+(wind?'uniform float wt,wg;\n':'')+s.vertexShader.replace('#include <beginnormal_vertex>','#include <beginnormal_vertex>\nvUp=normal.y;').replace('#include <begin_vertex>','#include <begin_vertex>\n'+(wind?wind.s:''));
 s.fragmentShader='varying float vUp;uniform vec3 tc,hv;uniform float tk,fade;\n'+s.fragmentShader.replace('#include <color_fragment>',FADE+(wind?'\n#include <color_fragment>':`vec3 vc=pow(vColor.rgb,vec3(2.2));float gw=vColor.a;diffuseColor.rgb=mix(mix(vc,tc,smoothstep(.45,.8,vUp)*tk*.75),vec3(0.),gw);`)).replace('#include <emissivemap_fragment>',wind?'':'totalEmissiveRadiance+=vc*gw*1.9;')};m.customProgramCacheKey=()=>'prop'+(wind?'w'+wind.k:'');return m};
// many copies of a few models; only those near the camera are drawn
function scatter(G,mat){const T={};return{add(g,m,x,z,r=3,mt=mat){const t=T[g.uuid+mt.id]??={g,mt,L:[],vis:0};t.L.push({m,x,z,r})},build(){for(const k in T){const t=T[k];t.o=new THREE.InstancedMesh(t.g,t.mt,t.L.length);t.o.frustumCulled=false;t.o.count=0;G.add(t.o)}},
 see(x,z,far){const wx=far?46:19.5,n=far?60:21,s=far?12:9;for(const k in T){const t=T[k];let i=0;for(const q of t.L)if(Math.abs(q.x-x)<wx+q.r&&q.z>z-n-q.r&&q.z<z+s+q.r)t.o.setMatrixAt(i++,q.m);t.o.count=i;t.o.visible=i>0;t.o.instanceMatrix.needsUpdate=true}},get count(){return Object.values(T).reduce((a,t)=>a+t.o.count,0)}}}
const EDGE={stilt:{all:['edge']},causeway:{all:['parapet','parapet','broken',0],lo:['broken',0],s:['rocks',0,0,'coral',0]},works:{hi:['wall','wallb','wall'],side:['wall'],lo:['low'],all:['low']},reeds:{all:['fence',0,0]},
 chapel:{hi:['wall','niche','wall','glass','wall'],side:['wall'],lo:['low']},crag:{hi:['cliff','cliffb','cliffc','cliff'],side:['cliffc','cliff','low'],lo:['low']},tower:{hi:['wall','wallb'],side:['wall'],lo:['low']},
 pale:{hi:['cliff','cliffb','cliffc','cliff'],side:['cliffc','low','cliff'],lo:['low',0]},moth:{hi:['trunk','trunkb','trunk'],side:['trunk','low'],lo:['low']},red:{hi:['wall','wallb','wall'],side:['wall'],lo:['low']}};
export function buildArena(scene,lights,name,level=2,mirror=false){
 const T=THEMES[name],mat=propM(...T.top),G=new THREE.Group(),land=makeLand(name,mirror),add=(g,m)=>{const o=new THREE.Mesh(g,m);G.add(o);return o};scene.background=new THREE.Color(T.sky);scene.fog=new THREE.Fog(T.sky,T.near,T.far);
 lights.hemi.color.set(T.hemi[0]);lights.hemi.groundColor.set(T.hemi[1]);lights.hemi.intensity=T.hemi[2];lights.sun.color.set(T.sun[0]);lights.sun.intensity=T.sun[1];lights.fire.color.set(T.fire[0]);lights.fire.intensity=T.fire[1];
 // sky, which moves with the camera
 const sky=new THREE.Group();G.add(sky);const disc=(r,c,z)=>{const m=new THREE.Mesh(new THREE.CircleGeometry(r,48),new THREE.MeshBasicMaterial({color:c,fog:false,transparent:true,opacity:z,depthWrite:false}));m.position.set(9,13,-52);m.lookAt(0,2,8);m.renderOrder=-1;sky.add(m)};disc(11,T.halo[0],.35);disc(8,T.halo[1],.4);disc(5.6,T.moon,1);
 const ground=groundMesh(name,land);G.add(ground.o);const A=loadGround(name);let gone=false;A.then(t=>{if(!gone)ground.set(t)}).catch(()=>{});
 const S=scatter(G,mat),M=new THREE.Matrix4(),Q=new THREE.Quaternion(),E=new THREE.Euler(),put=(k,x,z,r=0,s=1,sx=s,y=0)=>{const g=geo(name,k);if(!g)return;S.add(g,new THREE.Matrix4().compose(V(x,y,z),Q.setFromEuler(E.set(0,r,0)),V(sx,s,s)),x,z,g.boundingSphere.radius*s+Math.abs(g.boundingSphere.center.y)*.5)};
 for(const p of land.L.props)put(p.n,p.x,p.z,p.r,p.s);
 // walls, cliffs, railings along the edge of the ground
 const R=EDGE[name],near=(x,z,r)=>land.L.props.some(p=>/house|hut|barn|mill|mine|light|furnace|tollhouse/.test(p.n)&&Math.hypot(p.x-x,p.z-z)<(p.n==='tollhouse'?11:r));let n=0;for(const e of outline(land,2.4)){n++;const side=e.nz>.3?'hi':e.nz<-.4?'lo':'side',L=e.e==='s'&&R.s?R.s:e.e!=='w'&&R.all?R.all:R[side]||R.all,k=L[(n*7+(n>>2)*3)%L.length];if(!k)continue;if(near(e.x,e.z,2.6)&&(name!=='chapel'))continue;if(land.gate&&Math.hypot(e.x-land.gate.x,e.z-land.gate.z)<1.2)continue;
  const c=/cliff/.test(k),o=c?.35:name==='causeway'&&e.e!=='s'?-.28:k==='low'&&name==='crag'?.1:0;put(k,e.x-e.nx*o,e.z-e.nz*o,Math.atan2(e.nx,e.nz),c?rnd(.85,1.15):k==='rocks'||k==='coral'?rnd(.6,1.1):1,k==='rocks'||k==='coral'?rnd(.6,1.1):e.w/2.4*(k==='fence'||k==='edge'?1:c?1.12:1.05))}
 // the gate to the boss, the bells and what swings on them
 const doors=[],bells=[];if(land.gate){put('gatepost',land.gate.x,land.gate.z);for(const s of[-1,1]){const h=new THREE.Group(),m=new THREE.Mesh(geo(name,'gateleaf'),mat);if(s>0)m.scale.x=-1;h.position.set(land.gate.x+s*2.18,0,land.gate.z-.5);h.add(m);G.add(h);doors.push({h,s})}}
 const bm=new THREE.MeshLambertMaterial({vertexColors:true});for(const b of land.L.bells){const m=new THREE.Mesh(geo(name,'bell'),mat);m.position.set(b[0],2.98,b[1]);G.add(m);bells.push({m,x:b[0],z:b[1],a:0,v:0,rung:false})}
 // reeds, kelp or frosted grass, bending in the wind
 const wt=ground.u.t,wg={value:0};{const tall=name==='reeds',[c0,c1,c2]=T.reed;if(T.reeds){const rg=model([[cone,c0,0,.8,0,0,0,.05,.05,1.6,.05],[cone,c1,.12,.6,.05,0,0,-.15,.05,1.2,.05],[cyl,c2,0,1.45,0,0,0,.05,.07,.32,.07]]),wm=propM(0,0,{k:name,u:{wt,wg},s:`{vec3 ip=vec3(instanceMatrix[3]);float b=transformed.y*transformed.y;float w=sin(wt*${name==='chapel'?'.9':'1.9'}-ip.x*.45+ip.z*.2);transformed.x+=b*(${tall?'.1':'.06'}*w+wg*(.22+.1*w));transformed.z+=b*.04*sin(wt*1.3+ip.x);}`}),st=tall?.62:1.5,keep=[.55,.8,1][level]*(tall?1:Math.min(.9,T.reeds/220)),deep=tall?-4.2:-3.4;
  if(name!=='chapel'&&name!=='tower')for(let z=land.z0+1;z<land.z0+land.H*land.cell-1;z+=st)for(let x=land.x0+1;x<land.x0+land.W*land.cell-1;x+=st){if(Math.random()>keep)continue;const px=x+rnd(-st,st)*.6,pz=z+rnd(-st,st)*.6,d=land.solid(px,pz);if(d>-.3||d<deep)continue;const low=land.solid(px,pz-1)>land.solid(px,pz+1),s=rnd(.8,1.5)*(tall?1.75:1);S.add(rg,new THREE.Matrix4().compose(V(px,-.15,pz),Q.setFromEuler(E.set(rnd(-.08,.08),tall?rnd(-.4,.4):rnd(6),rnd(-.1,.1))),V(s,s*(low?.55:1),s)),px,pz,1,wm)}}}
 S.build();
 const mist=Array.from({length:12},(_,i)=>{const m=add(new THREE.PlaneGeometry(13,6),new THREE.MeshBasicMaterial({map:puff,color:T.mistC,transparent:true,opacity:T.mist,depthWrite:false,fog:false}));m.rotation.x=-Math.PI/2;m.userData=[rnd(40),rnd(34)];m.renderOrder=3;return m});
 const live=living(name,G,ground,level);scene.add(G);let gust=0,sx=1e9,sz=1e9,sf=null,st=0,doorA=0;const wind={reeds:.9,tower:.5,crag:.8,causeway:.8,stilt:.35}[name]||.15,wrap=(v,c,w)=>((v-c+w/2)%w+w)%w-w/2+c;
 const self={name,G,land,bells,mat,get flash(){return live.flash},get drawn(){return S.count},ready:A,dispose(){gone=true;scene.remove(G);live.dispose();ground.dispose();G.traverse(o=>{if(!Object.values(GEO).includes(o.geometry))o.geometry?.dispose();o.material?.dispose?.()})},
  ring(i){const b=bells[i];b.rung=true;b.v=9},
  see(x,z,far){if(far!==sf||Math.abs(x-sx)>1.6||Math.abs(z-sz)>1.6){sx=x;sz=z;sf=far;S.see(x,z,far)}},
  air(dt,t,x){live.step(dt,t,x);sky.position.set(x.c.x,0,x.c.z);if(ground.gust){ground.gust=0;gust=1}gust=Math.max(0,gust-dt*.4);wg.value+=((gust>.05?1.5:0)+wind*.25-wg.value)*Math.min(1,dt*2.4);
   for(const b of bells){b.v+=(-b.a*26-b.v*(b.rung?.16:.8))*dt+(b.rung?0:Math.sin(t*1.1)*dt*.3);b.a+=b.v*dt;b.m.rotation.z=Math.max(-.9,Math.min(.9,b.a))}
   if(land.gate){doorA+=((land.gate.open?1:0)-doorA)*Math.min(1,dt*2.2);for(const d of doors)d.h.rotation.y=d.s*-1.75*doorA*-1}
   mist.forEach((m,i)=>{m.userData[0]+=dt*(.15+i%3*.08)*(1+wind*2+gust*9);m.position.set(wrap(m.userData[0]+i*3.3,x.c.x,40),.12+i*.01,wrap(m.userData[1],x.c.z-4,34))})}};return self}
