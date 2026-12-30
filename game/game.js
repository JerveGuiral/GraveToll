import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {clone as cloneRig} from 'three/addons/utils/SkeletonUtils.js';
import {MODELS} from './models.js';
import {GEAR} from './gear.js';
import {bindInfo,Ragdoll,Springs} from './physics.js';
import {buildArena,loadPlace,geo,hv,fade,model,box,cyl,cone,slabG,bellG,rock} from './arena.js';
import {FOES,nameOf,modelOf} from './foes.js';
import {makeQuest,mobOf} from './quest.js';
import {RAR,register,base,affText} from './loot.js';
import {AREAS,BOSSES,ITEMS,START,STORY} from './world.js';
import {makeScreens} from './screens.js';
import {view,wide} from './view.js';
import {makeFx,shotMesh,bellM,TINT,SOUL,GOLD,MOLTEN,EARTH} from './fx.js';
import {makeSound} from './sound.js';
import {TIERS,KEEP,OMENS,ELITES,SUPPLY,CARRY,BOUNTY,PAR,upgrade,gain,refill} from './meta.js';
// Gravetoll. Tune the numbers in RULES and FOES here; areas, bosses, gear and story are in world.js, enemies in foes.js, maps in land.js.
const RULES={hp:100,speed:6,reach:2.2,hit:10,hitEvery:.38,dash:25,dashWait:1.5,dashTime:.2,dashSpeed:30,
 swing:40,charge:1,swingR:3.6,soulLife:6,soulHeal:3,maxAllies:5,allyHit:2.5,allyHp:1.8,arena:14,attackers:6,crowd:30,gravity:17,fury:100};
// the four skills: cooldown in seconds, damage before the Grave bonus
const SKILLS=[{id:'crescent',name:'Crescent',cd:5,hit:30},{id:'leap',name:'Grave Leap',cd:8,hit:45,r:3.8},{id:'cyclone',name:'Cyclone',cd:12,hit:11,r:3,time:1.8},{id:'toll',name:'Last Toll',cd:0,hit:90,r:11}];
// how each kind of blow behaves: push, launch height, and whether it ignores shields
const BLOW={basic:{k:2.2},thrust:{k:4.5},cleave:{k:5,up:4.5,heavy:1},swing:{k:8,up:5.5,heavy:1},dash:{k:4,heavy:1},crescent:{k:6,up:3.5,heavy:1},slam:{k:7,up:7.5,heavy:1,pierce:1},cyclone:{k:0,heavy:1,pierce:1},toll:{k:9,up:9,heavy:1,pierce:1},blast:{k:8,up:8,heavy:1,pierce:1},body:{k:4,pierce:1},ally:{k:2.2},burn:{k:0}};
const COMBO=[{a:'slash1',t:.3,cd:.36,m:1,k:'basic',arc:1.05,r:2.3},{a:'slash2',t:.3,cd:.36,m:1,k:'basic',arc:1.05,r:2.3},{a:'slash3',t:.36,cd:.42,m:1.4,k:'thrust',arc:.5,r:3},{a:'slash4',t:.48,cd:.6,m:2,k:'cleave',arc:1.2,r:2.7}];
// boss attacks: a = which animation, w = warning time, rec = recovery, far = usable from a distance
const MOVES={slam:{a:1,w:.95,rec:.75},sweep:{a:2,w:.85,rec:.8},charge:{a:4,w:.85,rec:.95,far:1},hook:{a:4,w:.95,rec:.9,far:1},rings:{a:3,w:1,rec:1.5,far:1},toll:{a:3,w:1.2,rec:2.3,far:1},lob:{a:3,w:.8,rec:.9,far:1},firering:{a:3,w:1.1,rec:.9,far:1},graves:{a:3,w:1.1,rec:.9,far:1},call:{a:3,w:.9,rec:.8,far:1}};

const $=i=>document.getElementById(i),V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a);
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),TAU=Math.PI*2;
const angDiff=(a,b)=>{let d=(a-b)%TAU;if(d>Math.PI)d-=TAU;if(d<-Math.PI)d+=TAU;return d};
const dist=(a,b)=>Math.hypot(a.x-b.x,a.z-b.z),ang=(from,to)=>Math.atan2(to.x-from.x,to.z-from.z);
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
let save;const store={get(k,d){try{return localStorage.getItem('gravetoll-'+k)??d}catch{return d}},set(k,v){try{localStorage.setItem('gravetoll-'+k,v)}catch{}}};
let gore=+store.get('gore',2),sound=store.get('sound','1')==='1';
try{save=JSON.parse(store.get('save','null'))}catch{}save=upgrade({...structuredClone(START),...save});for(const k in save.gear)register(k,save.gear[k]);let quake=store.get('quake','1')==='1',fxSet=+store.get('fx',3);const keep=()=>store.set('save',JSON.stringify(save));
// what the equipped gear adds up to
let G;function stats(){const e=Object.fromEntries(Object.entries(save.eq).map(([k,v])=>[k,ITEMS[v]])),L=Object.values(e).filter(Boolean),mul=k=>L.reduce((a,i)=>a*(i[k]??1),1),aff=k=>L.reduce((a,i)=>{for(const q of i.aff||[])if(q[0]===k)a+=q[1];return a},0),w=e.weapon||ITEMS.staff,lw=save.lv[save.eq.weapon]||0,lp=save.lv[save.eq.plate]||0;
 G={dmg:w.dmg*(1+.08*lw),rate:w.rate*(e.mask?.rate||1),reach:w.reach,hp:RULES.hp+L.reduce((a,i)=>a+(i.hp||0),0)+(e.plate?6*lp:0)+aff('hp'),armor:mul('armor')*(1-Math.min(.4,aff('armor'))),fury:mul('fury')*(1+aff('fury')),cd:mul('cd')*(1-Math.min(.4,aff('cd'))),max:RULES.maxAllies,speed:mul('speed')*(1+aff('speed')),dash:mul('dash')*(1-Math.min(.5,aff('dash'))),grave:e.mantle?.grave||10,crit:L.reduce((a,i)=>a+(i.crit||0),0)+aff('crit'),soul:RULES.soulHeal+(e.charm?.soul||0)+aff('soul'),gold:1+aff('gold'),perk:new Set([w,...L].map(i=>i.perk))};const t=k=>save.tal[k]||0;for(const k in KEEP)if(save.clear[k]){const q=KEEP[k];G.hp+=q.hp||0;G.dash*=q.dash||1;G.fury*=q.fury||1;G.dmg*=q.dmg||1;G.gold=(G.gold||1)*(q.gold||1)}
 G.dmg*=(1+aff('dmg'))*(1+.04*t('edge'))*(1+.01*(save.level-1));G.hp+=2*(save.level-1)+8*t('blood');G.dash*=1-.07*t('quick');G.crit+=.03*t('keen');G.exec=1+.12*t('exec');G.ally=(1+aff('ally'))*(1+.12*t('loud'));G.life=RULES.soulLife+1.5*t('echo');G.grave=Math.max(4,G.grave-t('light'));G.max+=t('rope');G.armor*=1-.04*t('skin');G.soul+=t('warm');G.breath=6*t('breath');G.sk=save.sk.map(l=>1+.12*(l-1));G.skcd=save.sk.map(l=>1-.05*(l-1));return G}
stats();

// ---------- scene ----------
const R=new THREE.WebGLRenderer({canvas:$('c'),antialias:true,powerPreference:'high-performance'});
let ratio=Math.min(devicePixelRatio||1,2);R.setPixelRatio(ratio);
const scene=new THREE.Scene();
const cam=new THREE.PerspectiveCamera(42,1,.4,90),look=V();
const hemi=new THREE.HemisphereLight(0x9ab6dc,0x4a4038,2.7);scene.add(hemi);
const sun=new THREE.DirectionalLight(0xcfe0ff,4.0);sun.position.set(-7,10,6);scene.add(sun);
const fire=new THREE.DirectionalLight(0xff8240,3.0);fire.position.set(9,4,-7);scene.add(fire);
const ramp=new THREE.DataTexture(new Uint8Array([38,46,205,255]),4,1,THREE.RedFormat);ramp.minFilter=ramp.magFilter=THREE.NearestFilter;ramp.needsUpdate=true;
// cel shading with a rim of light
function toon(o={}){const m=new THREE.MeshToonMaterial({vertexColors:true,gradientMap:ramp,...o});m.onBeforeCompile=s=>{
 s.vertexShader='attribute float glow;varying float vGlow;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvGlow=glow;');
 s.fragmentShader='varying float vGlow;\n'+s.fragmentShader.replace('#include <opaque_fragment>',`vec3 vd=normalize(vViewPosition);float fr=1.-saturate(dot(normal,vd));
 float rim=smoothstep(.6,.72,fr)*saturate(normal.y*.5+normal.x*.45+.45);outgoingLight+=rim*(diffuseColor.rgb*.9+vec3(.05,.075,.12));
 float sp=pow(saturate(dot(normal,normalize(vd+vec3(-.5,.75,.35)))),46.);outgoingLight+=smoothstep(.45,.55,sp)*(diffuseColor.rgb*1.6+vec3(.03));
 outgoingLight=mix(outgoingLight,vColor.rgb*2.1+vec3(.08),vGlow);
 #include <opaque_fragment>`)};return m}
const mat=new THREE.MeshLambertMaterial({vertexColors:true}),skinM=toon(),pieceM=toon({side:THREE.DoubleSide}),soulMat=toon({emissive:0xd8432c,emissiveIntensity:.75}),openMat=toon({emissive:0x7a6420}),flashMat=new THREE.MeshBasicMaterial({color:0xfff3dc}),goreM=new THREE.MeshToonMaterial({color:0x8c1013,gradientMap:ramp});
const inkW={value:.016},inkM=new THREE.MeshBasicMaterial({color:0x120d10,side:THREE.BackSide});inkM.onBeforeCompile=s=>{s.uniforms.inkW=inkW;s.vertexShader='uniform float inkW;\n'+s.vertexShader.replace('#include <begin_vertex>','vec3 transformed=position+normal*inkW;')};

// ---------- characters from Blender ----------
const LIMBS={head:['head','jaw'],armL:['uarmL','farmL','handL','shield'],armR:['uarmR','farmR','handR'],legL:['thighL','shinL','footL'],legR:['thighR','shinR','footR']},ROOT={head:'head',armL:'uarmL',armR:'uarmR',legL:'thighL',legR:'thighR',torso:'spine'};
const LOWER=/^(hips|thigh|shin|foot|skirt)/,ONCE=/slash|spin|die|hit|windup|dash|charge|air|down|getup|rise|flinch|leap|cast|ult|ring|win|wind\d|roar/,T={};
const blob=new THREE.IcosahedronGeometry(1,2);
async function loadChar(k,data=MODELS[k],boss=false){
 const raw=Uint8Array.from(atob(data),c=>c.charCodeAt(0)),g=await new GLTFLoader().parseAsync(raw.buffer,'');
 const ms=[];g.scene.traverse(o=>{if(o.isSkinnedMesh)ms.push(o)});const mesh=mergeSkins(ms),clips={};
 for(const c of g.animations){c.tracks=c.tracks.filter(t=>t.name.endsWith('.quaternion')||t.name==='hips.position');
  if(k==='maren'){const lo=t=>LOWER.test(t.name);clips[c.name]=[new THREE.AnimationClip(c.name+'L',c.duration,c.tracks.filter(lo)),new THREE.AnimationClip(c.name+'U',c.duration,c.tracks.filter(t=>!lo(t)))]}else clips[c.name]=[c]}
 T[k]={scene:g.scene,clips,mesh,pieces:k==='maren'||boss?{}:pieces(mesh),bind:bindInfo(mesh),free:[]}}
// Blender exports the body and its glowing parts separately: join them, and mark what glows
function mergeSkins(ms){const A={position:[],normal:[],color:[],skinIndex:[],skinWeight:[],glow:[],tag:[]},ix=[],sz={position:3,normal:3,color:3,skinIndex:4,skinWeight:4};let base=0;
 for(const m of ms){const g=m.geometry,n=g.attributes.position.count,gl=/glow/.test(m.material.name)?1:0,tg={plate:1,cape:2,mask:3}[m.material.name]||0;for(const k in sz){const a=g.attributes[k];for(let i=0;i<n;i++)for(let j=0;j<sz[k];j++)A[k].push(a.getComponent(i,j))}for(let i=0;i<n;i++){A.glow.push(gl);A.tag.push(tg)}for(const i of g.index.array)ix.push(i+base);base+=n}
 const q=new THREE.BufferGeometry();for(const k in sz)q.setAttribute(k,k==='skinIndex'?new THREE.Uint16BufferAttribute(A[k],4):new THREE.Float32BufferAttribute(A[k],sz[k]));q.setAttribute('glow',new THREE.Float32BufferAttribute(A.glow,1));q.setIndex(ix);q.userData={tag:A.tag,index:ix,color:A.color};
 ms[0].geometry=q;for(const m of ms.slice(1))m.removeFromParent();return ms[0]}
// split the skinned mesh into loose parts for dismemberment
function pieces(mesh){const g=mesh.geometry,ix=g.index.array,si=g.attributes.skinIndex,sw=g.attributes.skinWeight,names=mesh.skeleton.bones.map(b=>b.name),of=n=>Object.keys(LIMBS).find(l=>LIMBS[l].includes(n))||'torso',lab=[];
 for(let i=0;i<si.count;i++){let b=0,w=-1;for(let j=0;j<4;j++){const x=sw.getComponent(i,j);if(x>w){w=x;b=si.getComponent(i,j)}}lab.push(of(names[b]))}
 const out={};for(const part of[...Object.keys(LIMBS),'torso']){const P=[],N=[],C2=[],Gl=[],inv=mesh.skeleton.boneInverses[names.indexOf(ROOT[part])],v=new THREE.Vector3(),nm=new THREE.Matrix3().getNormalMatrix(inv),c=g.attributes.color;
  for(let i=0;i<ix.length;i+=3){const t=[ix[i],ix[i+1],ix[i+2]];if(t.filter(j=>lab[j]===part).length<2)continue;for(const j of t){v.fromBufferAttribute(g.attributes.position,j).applyMatrix4(mesh.bindMatrix).applyMatrix4(inv);P.push(v.x,v.y,v.z);v.fromBufferAttribute(g.attributes.normal,j).applyMatrix3(nm).normalize();N.push(v.x,v.y,v.z);C2.push(c.getX(j),c.getY(j),c.getZ(j));Gl.push(g.attributes.glow.getX(j))}}
  const q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute(P,3));q.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));q.setAttribute('color',new THREE.Float32BufferAttribute(C2,3));q.setAttribute('glow',new THREE.Float32BufferAttribute(Gl,1));q.computeBoundingSphere();const mid=q.boundingSphere.center.clone();q.translate(-mid.x,-mid.y,-mid.z);out[part]={g:q,mid}}return out}
function rig(k){const t=T[k],old=t.free.pop();if(old)return old;
 const o=new THREE.Group(),sc=cloneRig(t.scene);o.add(sc);let mesh;sc.traverse(x=>{if(x.isSkinnedMesh)mesh=x});mesh.material=skinM;mesh.frustumCulled=false;
 const ink=new THREE.SkinnedMesh(mesh.geometry,inkM);ink.bind(mesh.skeleton,mesh.bindMatrix);ink.frustumCulled=false;mesh.parent.add(ink);
 const bones={};for(const b of mesh.skeleton.bones)bones[b.name]=b;const mx=new THREE.AnimationMixer(sc),acts={};
 for(const n in t.clips)acts[n]=t.clips[n].map(c=>{const a=mx.clipAction(c);if(ONCE.test(n)){a.setLoop(THREE.LoopOnce);a.clampWhenFinished=true}return a});
 const rest=mesh.skeleton.bones.map(b=>[b,b.position.clone(),b.quaternion.clone()]);
 return{k,o,mesh,ink,bones,mx,acts,rest,now:[],cut:[],stumps:[]}}
function play(b,name,layer=0,speed=1,fade=.1,again=false){const a=b.acts[name][layer],was=b.now[layer];if(was===a&&!again){a.timeScale=speed;return}b.now[layer]=a;a.reset().setEffectiveTimeScale(speed).setEffectiveWeight(1).play();if(was&&was!==a){if(fade)a.crossFadeFrom(was,fade,false);else was.stop()}}
function sever(b,part){b.cut.push(part);const bone=b.bones[ROOT[part]];bone.scale.setScalar(.001);const s=new THREE.Mesh(blob,goreM);s.position.copy(bone.position);s.scale.setScalar(part==='head'?.055:part[0]==='l'?.085:.065);bone.parent.add(s);b.stumps.push(s)}
function putBack(b){scene.remove(b.o);if(b.aura){scene.remove(b.aura);b.aura=null}b.mx.stopAllAction();b.now=[];for(const p of b.cut)b.bones[ROOT[p]].scale.setScalar(1);for(const s of b.stumps)s.removeFromParent();b.cut=[];b.stumps=[];b.mesh.material=skinM;b.o.rotation.set(0,0,0);b.o.position.set(0,0,0);for(const [n,p,q] of b.rest){n.position.copy(p);n.quaternion.copy(q)}T[b.k].free.push(b)}
await Promise.all([loadPlace('stilt'),...Object.keys(MODELS).map(k=>loadChar(k))]);
const hb=rig('maren');hb.o.scale.setScalar(1.06);scene.add(hb.o);
const cloth=new Springs(hb,[{n:'cape1',len:.36,min:.16,stiff:20},{n:'cape2',len:.46,min:.2,stiff:9,grav:9},{n:'skirtB',len:.42,min:.1,stiff:24},{n:'skirtF',len:.4,stiff:40},{n:'tail1',len:.2,stiff:30},{n:'tail2',len:.36,stiff:12,grav:6}]);

// ---------- effects (see fx.js) ----------
const F=makeFx({scene,R,cam,hb,stoneG:model([[slabG,0x5d6d7a]]),stoneMat:mat,calm});F.shakeOn=quake;F.level=fxSet<3?fxSet:+store.get('fxauto',2);
const buzz=ms=>{if(quake&&!calm&&navigator.maxTouchPoints)try{navigator.vibrate?.(ms)}catch{}};let dim=0,dimTo=0,base0=[2.7,4,3];
const mix=(a,b,k)=>[16,8,0].reduce((o,i)=>o|Math.round((a>>i&255)*(1-k)+(b>>i&255)*k)<<i,0),palC={},palOf=c=>palC[c]??=[mix(c,0xffffff,.72),c,mix(c,0x000000,.45)];

// ---------- gear on Maren ----------
const b64=(t,s)=>new t(Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer),gearG={};
for(const k in GEAR){const d=GEAR[k],g=new THREE.BufferGeometry(),c=b64(Uint8Array,d.c),n=c.length/4,col=new Float32Array(n*3),gl=new Float32Array(n),t=new THREE.Color();for(let i=0;i<n;i++){t.setRGB(c[i*4]/255,c[i*4+1]/255,c[i*4+2]/255,THREE.SRGBColorSpace);col.set([t.r,t.g,t.b],i*3);gl[i]=c[i*4+3]/255}
 g.setAttribute('position',new THREE.BufferAttribute(b64(Float32Array,d.p),3));g.setAttribute('normal',new THREE.BufferAttribute(b64(Int8Array,d.n),3,true));g.setAttribute('color',new THREE.BufferAttribute(col,3));g.setAttribute('glow',new THREE.BufferAttribute(gl,1));g.setIndex(new THREE.BufferAttribute(b64(Uint16Array,d.i),1));gearG[k]={rest:g};
 const bi=hb.mesh.skeleton.bones.findIndex(b=>b.name===d.bone),q=g.clone();q.deleteAttribute('normal');q.setAttribute('normal',new THREE.BufferAttribute(Float32Array.from(b64(Int8Array,d.n),v=>v/127),3));q.applyMatrix4(hb.mesh.bindMatrix).applyMatrix4(hb.mesh.skeleton.boneInverses[bi]);const m=new THREE.Mesh(q,skinM);m.add(new THREE.Mesh(q,inkM));m.visible=false;hb.bones[d.bone].add(m);gearG[k].m=m}
function dress(){const e=Object.fromEntries(Object.entries(save.eq).map(([k,v])=>[k,v&&base(v)])),u=hb.mesh.geometry.userData,hide=[0,!e.plate,!e.mantle,e.mask!=='tollmask'],ca=hb.mesh.geometry.attributes.color,cape=e.mantle&&new THREE.Color(ITEMS[e.mantle].color),pt=new THREE.Color({bogiron:0xe09a70,waxhide:0xf0c890,gravepl:0xc8d6e6}[e.plate]||0xffffff),red=.27;
 hb.mesh.geometry.setIndex(u.index.filter((v,i)=>!hide[u.tag[u.index[i-i%3]]]));
 for(let i=0;i<ca.count;i++){const t=u.tag[i],r0=u.color[i*3],g0=u.color[i*3+1],b0=u.color[i*3+2];if(t===2&&cape){const l=r0/red;ca.setXYZ(i,cape.r*l,cape.g*l,cape.b*l)}else if(t===1&&e.plate!=='ringplate')ca.setXYZ(i,r0*pt.r*1.5,g0*pt.g*1.5,b0*pt.b*1.5);else ca.setXYZ(i,r0,g0,b0)}ca.needsUpdate=true;
 for(const k in gearG)gearG[k].m.visible=k===(e.weapon||'staff')||k===e.mask||k===e.plate;const w=gearG[e.weapon||'staff'].m;F.setBlade(w,w.geometry);stats()}
// small pictures of every item, drawn once with the game's own shading
function makeIcons(){const out={},sc=new THREE.Scene(),oc=new THREE.OrthographicCamera(-1,1,1,-1,.1,50),wasW=inkW.value;const inkC=new THREE.Color(0x120d10),clear=new THREE.Color(0),whiteM=new THREE.MeshBasicMaterial({color:0xffffff}),whiteInk=inkM.clone();whiteInk.color.set(0xffffff);whiteInk.onBeforeCompile=inkM.onBeforeCompile;sc.background=inkC;sc.add(new THREE.HemisphereLight(0xcfe0ff,0x7a6a58,5));const l=new THREE.DirectionalLight(0xffffff,4);l.position.set(-3,5,6);sc.add(l);const l2=new THREE.DirectionalLight(0xff8a4a,3);l2.position.set(5,1,-3);sc.add(l2);R.setPixelRatio(1);R.setSize(132,132,false);
 const u=hb.mesh.geometry.userData,part=(tag,f)=>{const g=hb.mesh.geometry.clone();g.setIndex(u.index.filter((v,i)=>{const a=u.index[i-i%3];return u.tag[a]===tag&&(!f||f(g.attributes.position.getY(a)))}));return g.toNonIndexed()},charm={tooth:()=>model([[new THREE.ConeGeometry(.3,1.5,8),0xe8dfc4,0,-.2,0,0,0,2.7],[new THREE.TorusGeometry(.2,.06,6,14),0x9c6a34,-.32,.52,0]]),coin:()=>model([[new THREE.CylinderGeometry(.8,.8,.14,28),0xb07a3a,0,0,0,1.35],[new THREE.TorusGeometry(.62,.06,6,28),0x6b4420,0,0,.1,-.22],[box,0x5a3a1c,0,0,.12,-.22,0,.785,.28,.28,.08]]),candle:()=>model([[new THREE.CylinderGeometry(.34,.44,1,10),0xd8c49c,0,-.3,0],[new THREE.CylinderGeometry(.62,.5,.2,10),0xb89f74,0,-.8,0],[new THREE.ConeGeometry(.17,.6,8),0xffa030,0,.52,0]]),pouch:()=>model([[new THREE.SphereGeometry(.7,16,12),0x9a8a70,0,-.2,0,0,0,0,1,.92,.8],[new THREE.CylinderGeometry(.42,.24,.42,12),0x857558,0,.6,0],[new THREE.TorusGeometry(.27,.07,6,16),0x7a1a1c,0,.42,0,1.57]])};
 const bottle=(c,cork=0x8a6a44)=>model([[new THREE.LatheGeometry([[0,-.8],[.5,-.8],[.58,-.6],[.58,0],[.4,.3],[.2,.42],[.2,.75],[.26,.78],[.26,.86],[0,.86]].map(q=>new THREE.Vector2(...q)),18),c],[cyl,cork,0,.98,0,0,0,0,.15,.26,.15],[new THREE.TorusGeometry(.21,.05,6,14),0xc9a05a,0,.45,0,1.57]]),EXTRA={tonic:bottle(0x6fc04a),brandy:bottle(0xd8641c),salt:charm.pouch(),jar:model([[new THREE.SphereGeometry(.68,16,12),0x8a4a2a,0,-.25,0],[cyl,0x5a2e1c,0,.42,0,0,0,0,.3,.3,.3],[cone,0xff9a2a,0,.85,0,0,0,0,.26,.75,.26],[cone,0xffe08a,0,.76,.1,0,0,0,.13,.42,.13]]),
  bronze:charm.coin(),iron:model([[new THREE.IcosahedronGeometry(.62,0),0x7c8894,-.25,-.2,0,.4,.3,0],[new THREE.IcosahedronGeometry(.45,0),0x9a6a4c,.45,-.35,.2,1,0,.4],[new THREE.IcosahedronGeometry(.38,0),0xa9b6c2,.15,.4,0,.2,1,0]]),shard:model([[new THREE.TetrahedronGeometry(.95),0xd98a3c,0,0,0,.5,.4,.2,.62,1.25,.4],[new THREE.TetrahedronGeometry(.5),0xffc27a,.5,-.5,.2,1,.4,.2,.6,1.1,.5]]),
  'keep-stilt':model([[new THREE.TorusKnotGeometry(.5,.16,60,8,2,3),0xb09a5a]]),'keep-causeway':model([[cyl,0x22302f,0,.62,0,0,0,0,.42,.16,.42],[cyl,0x22302f,0,-.62,0,0,0,0,.46,.18,.46],[cyl,0x7dffe0,0,0,0,0,0,0,.32,1.05,.32],[new THREE.TorusGeometry(.26,.05,6,16),0x33464a,0,.95,0]]),'keep-works':charm.candle(),'keep-crag':model([[cyl,0x4a5664,-.2,0,0,0,0,.32,0,.09,1.9,.09],[cyl,0x4a5664,.2,0,0,0,0,-.32,0,.09,1.9,.09],[new THREE.SphereGeometry(.16,10,8),0xb0763a,0,.1,.06],[box,0xff9a3a,0,1,0,0,0,.785,0,.34,.34,.3]]),'keep-reeds':model([[new THREE.SphereGeometry(.68,16,12),0x6a3a5a,0,-.2,0,0,0,0,1,.92,.85],[cyl,0x54304a,0,.52,0,0,0,0,.4,.36,.4],[new THREE.TorusGeometry(.3,.06,6,16),0xd9a24a,0,.38,0,1.57],[cyl,0xd9a24a,.55,-.75,.3,.9,0,0,.24,.07,.24]]),'keep-chapel':model([[box,0x5a4636,0,-.35,0,0,0,0,.85,.8,.36],...[0,1,2,3].map(i=>[box,0x6a523e,-.32+i*.215,.35+(i%3?.08:0),0,0,0,0,.18,.75,.3]),[box,0x6a523e,.56,-.2,0,0,0,-.7,.2,.62,.28],[box,0x9a6530,0,-.72,0,0,0,0,.95,.16,.42]])};
 for(const k of[...Object.keys(ITEMS).filter(k=>!ITEMS[k].drop),...Object.keys(EXTRA)]){const k_=k;const it=ITEMS[k]||{};let g,rot=[0,0,0];if(EXTRA[k]){g=EXTRA[k];rot=[.15,.35,0]}else if(it.slot==='charm')g=charm[it.shape]();else if(k==='tollmask')g=part(3);else if(k==='ringplate')g=part(1,y=>y>1.15);else if(it.slot==='mantle'){g=part(2);const c=g.attributes.color,t=new THREE.Color(it.color);for(let i=0;i<c.count;i++){const l=.5+.6*Math.min(1,c.getX(i)/.27);c.setXYZ(i,t.r*l,t.g*l,t.b*l)}}else g=gearG[k].rest;
  if(it.slot==='weapon')rot=[-.72,Math.PI/2,0];else if(it.slot==='mantle')rot=[0,2.6,0];else if(it.slot==='mask')rot=[0,.5,0];else if(it.slot==='plate')rot=[0,k==='ringplate'?.4:-.9,0];
  const q=g.clone();if(it.slot==='weapon')q.applyMatrix4(new THREE.Matrix4().makeRotationY(-Math.PI/2)).applyMatrix4(new THREE.Matrix4().makeRotationZ(.78+Math.PI));else q.applyMatrix4(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(...rot)));q.computeBoundingSphere();const b=q.boundingSphere,m=new THREE.Mesh(q,skinM),n=new THREE.Mesh(q,inkM),z=b.radius*(it.slot==='weapon'?.46:.95);inkW.value=b.radius*.022;sc.add(m,n);oc.left=oc.bottom=-z;oc.right=oc.top=z;oc.position.set(b.center.x,b.center.y,b.center.z+20);if(it.slot==='weapon'){const f=b.radius*.36;oc.position.x+=f;oc.position.y+=f}oc.lookAt(oc.position.x,oc.position.y,b.center.z);oc.updateProjectionMatrix();
  {const w=132,C=()=>Object.assign(document.createElement('canvas'),{width:w,height:w}).getContext('2d',{willReadFrequently:true}),cx=C(),mk=C();R.render(sc,oc);cx.drawImage(R.domElement,0,0,w,w);sc.background=clear;m.material=n.material=whiteM;n.material=whiteInk;R.render(sc,oc);sc.background=inkC;mk.drawImage(R.domElement,0,0,w,w);const d=cx.getImageData(0,0,w,w),a=d.data,k=mk.getImageData(0,0,w,w).data;for(let i=0;i<a.length;i+=4)a[i+3]=k[i];cx.putImageData(d,0,0);out[k_]=cx.canvas.toDataURL();for(let i=0;i<a.length;i+=4){a[i]=70;a[i+1]=84;a[i+2]=98;a[i+3]=k[i]*.55}cx.putImageData(d,0,0);out[k_+'?']=cx.canvas.toDataURL()}sc.remove(m,n);q.dispose()}
 inkW.value=wasW;R.setPixelRatio(ratio);return out}
const icons=makeIcons();
let arena,land,area=AREAS[0],tier=0,omen=null;const NIGHT={id:'tower',name:'The Long Night',theme:'tower',endless:true,lv:1,mob:{drowned:3},sp:['reedback','wick'],props:[8,5]},aLv=()=>area.endless?.9+(S?.wave||0)*.13:area.lv;const lights={hemi,sun,fire};
function setArena(n,again=false,mirror=false){if(arena?.name===n&&!again)return;arena?.dispose();arena=buildArena(scene,lights,n,F.level,mirror);land=arena.land;base0=[hemi.intensity,sun.intensity,fire.intensity]}
setArena('stilt');

// ---------- things that break ----------
const props=[],later=[],stoneM=[0x66737e,0x55616c].map(c=>model([[slabG,c]])),urnG=model([[new THREE.LatheGeometry([[0,0],[.2,0],[.34,.22],[.38,.45],[.28,.72],[.17,.82],[.21,.92],[.16,.93],[.12,.82]].map(q=>new THREE.Vector2(...q)),16),0x8a4a2a],[new THREE.TorusGeometry(.375,.03,6,18),0xffa040,0,.45,0,Math.PI/2],[new THREE.TorusGeometry(.2,.03,6,14),0x2c1a14,0,.8,0,Math.PI/2]]);
const shardG=[0x66737e,0x7a4228].map(c=>[0,1,2].map(i=>model([[new THREE.TetrahedronGeometry(.2+.05*i,0),c,0,0,0,i,i*2,0,1,.7,.8]]))),stoneMat=new THREE.MeshLambertMaterial({vertexColors:true,flatShading:true});
const woodG=[0,1,2].map(i=>model([[box,[0x7a5a3a,0x5a4028,0x8a6a44][i],0,0,0,0,0,0,0,.5-.1*i,.05,.14]])),HEAPS={grave:[.48,1.2],urn:[.42,.9],crate:[.5,.9],barrel:[.44,1.05]};
function putProp(kind,x,z){const m=new THREE.Mesh(kind==='urn'?urnG:kind==='grave'?stoneM[props.length%2]:geo('shared',kind),kind==='urn'||kind==='grave'?mat:arena.mat);m.position.set(x,kind==='grave'?.52:0,z);m.rotation.set(kind==='grave'?rnd(-.15,.15):0,rnd(-.5,.5),kind==='grave'?rnd(-.18,.18):0);scene.add(m);props.push({m,kind,urn:kind==='urn',p:m.position,r:HEAPS[kind][0],h:HEAPS[kind][1],gone:false})}
function setProps(all){for(let i=props.length;i--;)if(all||props[i].urn){if(props[i].m)scene.remove(props[i].m);props.splice(i,1)}
 const free=(x,z)=>props.every(p=>Math.hypot(p.p.x-x,p.p.z-z)>1.8)&&Math.hypot(x-hero.p.x,z-hero.p.z)>2.6,L=land.L;
 if(area.endless||arena.name!==area.theme){const put=(kind,r0,r1)=>{for(let n=0;n<20;n++){const t=rnd(TAU),r=rnd(r0,r1),x=Math.cos(t)*r,z=Math.sin(t)*r;if(free(x,z)&&land.d(x,z)>.8){putProp(kind,x,z);return}}};if(all)for(let i=0;i<8;i++)put('grave',4.5,13);for(let i=0;i<5;i++)put('urn',3.5,11.5);return}
 if(!all)return;const[a,b]=area.props,mix=[...Array(a).fill(area.theme==='works'?'barrel':'grave'),...Array(b+4).fill('urn'),...Array(9).fill('crate'),...Array(8).fill('barrel')];
 // near the walls of the rooms, clear of the bells, the gate and the chests
 const away=[...L.bells,...L.chests,...(L.gate?[L.gate]:[])];for(const k of mix)for(let n=0;n<40;n++){const x=land.x0+rnd(land.W*land.cell),z=land.z0+rnd(land.H*land.cell),d=land.d(x,z),lair=Math.hypot(x-L.lair[0],z-L.lair[1])<14;if(d<.75||d>(k==='urn'?3.4:1.7)&&!lair||lair&&k!=='urn'&&k!=='grave'||Math.hypot(x,z-2)<4.5||!free(x,z)||away.some(q=>Math.hypot(q[0]-x,q[1]-z)<2.8))continue;putProp(k,x,z);break}}
function smash(p,a,pow=5){if(p.gone)return;p.gone=true;S.smash++;scene.remove(p.m);props.splice(props.indexOf(p),1);const wood=p.kind==='crate'||p.kind==='barrel';
 for(let i=0;i<(p.urn?7:10);i++){const m=wood?new THREE.Mesh(woodG[i%3],stoneMat):new THREE.Mesh(shardG[p.urn?1:0][i%3],stoneMat);m.position.set(p.p.x+rnd(-.3,.3),rnd(.2,1.1),p.p.z+rnd(-.3,.3));m.scale.setScalar(rnd(.6,1.5));scene.add(m);const b=a===undefined?rnd(TAU):a+rnd(-.8,.8),f=pow*rnd(.4,1.1);debris.push({m,v:V(Math.sin(b)*f,rnd(2,6),Math.cos(b)*f),r:V(rnd(-14,14),rnd(-6,6),rnd(-14,14)),l:rnd(2.5,4),b:0,dry:true})}
 if(p.urn)blast(p.p.x,p.p.z);else{snd(wood?'crate':'stone',p.p,wood?.85:1);spray(V(p.p.x,.6,p.p.z),8,a,3,wood?[0x7a5a3a,0xa88a5c]:[0x66737e,0x7c8994]);if(wood)quest.crate(p.p.x,p.p.z);else shake=Math.max(shake,.2)}}
function blast(x,z,p0=area.theme==='works'){const c=V(x,0,z);shock(x,z,3.6,.45,0xff8a3a);F.dome(x,z,3.2,.4,MOLTEN);F.pillar(x,z,1,4,.4,MOLTEN);F.dust(x,z,9,.6,4,[0x4a3a30,0x2c2420],1.8);F.embers(x,.4,z,16,1.4,MOLTEN,{sp:3,up:3});F.warp(x,z,3.4,.4,.022);F.flash(.25);buzz(30);glare(x,1,z,0xff7a2a,60);spray(V(x,.7,z),34,undefined,8,[0xff7a2a,0xffc46a,0xffe9b0]);shake=Math.max(shake,.5);snd('blast',c,1);
 later.push({t:.07,f(){for(const u of[...foes])if(dist(u.pos,c)<3.4)strike(u,35,c,'blast');if(p0)fires.add(x,z,1.5,3);for(const p of[...props])if(Math.hypot(p.p.x-x,p.p.z-z)<2.6)smash(p,ang(c,p.p),7);for(const f of fallen)f.rd.shove(x,z,3,rnd(-.1,.1),rnd(-.1,.1),.12)}})}

// ---------- effects ----------
const flat=(r,seg,c,o)=>{const m=new THREE.Mesh(r,new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:o,depthWrite:false,side:THREE.DoubleSide}));m.rotation.x=-Math.PI/2;return m};
function pool(geo,material,n){const m=new THREE.InstancedMesh(geo,material,n);m.frustumCulled=false;m.count=n;const z=new THREE.Matrix4().makeScale(0,0,0);for(let i=0;i<n;i++){m.setMatrixAt(i,z);m.setColorAt(i,new THREE.Color(1,1,1))}scene.add(m);return m}
const M=new THREE.Matrix4(),Q=new THREE.Quaternion(),E=new THREE.Euler(),C=new THREE.Color();
const shadows=pool(new THREE.CircleGeometry(.5,30).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({color:0x000000,transparent:true,opacity:.5,depthWrite:false}),64);shadows.renderOrder=2;
const NB=420,bits=pool(new THREE.IcosahedronGeometry(.62,1),new THREE.MeshLambertMaterial(),NB),bit=Array.from({length:NB},()=>({l:0,p:V(),v:V(),s:0,stain:false}));let bi=0;
const NS=150,splG=new THREE.CircleGeometry(1,26).rotateX(-Math.PI/2);{const p=splG.attributes.position;for(let i=1;i<p.count;i++){const k=i===p.count-1?p.getX(1)/1:0;if(i<p.count-1){const w=(i-1)/26*TAU,s=.78+.14*Math.sin(w*3)+.1*Math.sin(w*5+1);p.setXYZ(i,p.getX(i)*s,0,p.getZ(i)*s)}else p.setXYZ(i,p.getX(1),0,p.getZ(1))}}
const stains=pool(splG,new THREE.MeshBasicMaterial({transparent:true,opacity:.8,depthWrite:false}),NS);stains.renderOrder=1;let si=0;
const BLOOD=[0x8a0c12,0xa8121a,0x5e070d],MUD=[0x4a4a34,0x39443a,0xd9b98a];
function stain(x,z,s){if(gore<2||land.solid(x,z)<.1)return;const i=si++%NS;M.compose(V(x,.012+i*.00012,z),Q.setFromEuler(E.set(0,rnd(TAU),0)),V(s,1,s*rnd(.7,1.2)));stains.setMatrixAt(i,M);stains.setColorAt(i,C.set(BLOOD[i%3]));stains.instanceMatrix.needsUpdate=stains.instanceColor.needsUpdate=true}
function spray(p,n,dir,pow=4,pal){if(gore===1)n=Math.ceil(n*.35);pal=pal||(gore?BLOOD:MUD);
 for(let i=0;i<n;i++){const k=bi++%NB,b=bit[k];b.l=rnd(.5,1.1);b.p.set(p.x+rnd(-.2,.2),p.y+rnd(-.2,.3),p.z+rnd(-.2,.2));const a=dir===undefined?rnd(TAU):dir+rnd(-.7,.7),f=rnd(.3,1)*pow;b.v.set(Math.sin(a)*f,rnd(1,4.5),Math.cos(a)*f);b.s=rnd(.05,.15);b.stain=pal===BLOOD;bits.setColorAt(k,C.set(pal[k%pal.length]))}
 bits.instanceColor.needsUpdate=true}
function clearFx(){const z=new THREE.Matrix4().makeScale(0,0,0);for(let i=0;i<NS;i++)stains.setMatrixAt(i,z);stains.instanceMatrix.needsUpdate=true;for(const b of bit)b.l=0;for(const d of debris)scene.remove(d.m);debris.length=0}
const debris=[];
const wet=()=>arena.name==='stilt'||arena.name==='causeway'||arena.name==='works',floorAt=(x,z)=>land.solid(x,z)<-.35&&wet()?-1.1:0;
function fling(u,part,src,pow){ // throw a severed part and leave a stump
 const b=u.b,pc=T[u.m].pieces[part];if(b.cut.includes(part))return;b.o.updateMatrixWorld(true);const m=new THREE.Mesh(pc.g,pieceM);M.copy(b.bones[ROOT[part]].matrixWorld).multiply(new THREE.Matrix4().makeTranslation(pc.mid.x,pc.mid.y,pc.mid.z)).decompose(m.position,m.quaternion,m.scale);
 const e=new THREE.Mesh(blob,goreM);e.position.copy(pc.mid).negate();e.scale.setScalar(part==='torso'?.11:part==='head'?.06:.07);m.add(e,new THREE.Mesh(pc.g,inkM));sever(b,part);scene.add(m);
 const a=src?ang(src,m.position)+rnd(-.6,.6):rnd(TAU);debris.push({m,v:V(Math.sin(a)*pow*rnd(.5,1),rnd(2.5,5.5),Math.cos(a)*pow*rnd(.5,1)),r:V(rnd(-9,9),rnd(-9,9),rnd(-9,9)),l:rnd(4,6),b:0});
 if(debris.length>70){scene.remove(debris[0].m);debris.shift()}}



function shock(x,z,r,d=.45,c=0xffc36a){F.wave(x,z,r,d+.08,palOf(c))}
const lamp=new THREE.PointLight(0xff8a3a,0,16,1.6);scene.add(lamp);function glare(x,y,z,c,v){lamp.position.set(x,y+.6,z);lamp.color.set(c);lamp.intensity=v}
const crackG=(()=>{const P=[];for(let i=0;i<11;i++){let a=i/11*TAU+rnd(-.2,.2),r=.25,x=Math.cos(a)*r,z=Math.sin(a)*r,w=.055;for(let k=0;k<4;k++){a+=rnd(-.35,.35);const l=rnd(.45,.95),X=x+Math.cos(a)*l,Z=z+Math.sin(a)*l,nx=-Math.sin(a),nz=Math.cos(a),e=w*(k===3?0:.7);P.push(x+nx*w,0,z+nz*w,X+nx*e,0,Z+nz*e,x-nx*w,0,z-nz*w,x-nx*w,0,z-nz*w,X+nx*e,0,Z+nz*e,X-nx*e,0,Z-nz*e);x=X;z=Z;w=e}}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));return g})();
const cracks=[0,1,2].map(()=>{const m=new THREE.Mesh(crackG,new THREE.MeshBasicMaterial({color:0xff7a2a,transparent:true,opacity:0,depthWrite:false,side:THREE.DoubleSide}));m.renderOrder=3;m.visible=false;scene.add(m);return{m,t:0}});let crackI=0;
function crack(x,z,s){const c=cracks[crackI++%3];c.t=3;c.m.position.set(x,.035,z);c.m.rotation.y=rnd(TAU);c.m.scale.setScalar(s);c.m.visible=true}
const chargeR=flat(new THREE.RingGeometry(.93,1,40),0,0xffc36a,0);chargeR.position.y=.06;scene.add(chargeR);
const mark=flat(new THREE.RingGeometry(.28,.38,20),0,0xefe6d2,.7);mark.position.y=.05;scene.add(mark);
const warnG=new THREE.CircleGeometry(1,18),soulG=new THREE.OctahedronGeometry(.2,0),soulM=new THREE.MeshBasicMaterial({color:0xff9a86}),haloG=new THREE.CircleGeometry(.5,18).rotateX(-Math.PI/2),haloM=new THREE.MeshBasicMaterial({color:0xff9a86,transparent:true,opacity:.35,depthWrite:false});

// warnings on the ground: 0 circle, 1 arc, 2 line
const teleM=()=>new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,uniforms:{k:{value:0},s:{value:0},w:{value:.1},o:{value:1},c:{value:new THREE.Color(0xff3a22)}},vertexShader:'varying vec2 p;void main(){p=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 p;uniform float k,s,w,o;uniform vec3 c;void main(){float r=length(p),d,f;if(s<.5){d=1.-r;f=step(r,k);}else if(s<1.5){float a=abs(atan(p.x,-p.y));d=min(1.-r,(w-a)*max(r,.2));f=step(r,k);}else{d=min(1.-abs(p.x),(1.-abs(p.y))*w);f=step((1.-p.y)*.5,k);}if(d<0.)discard;float e=1.-smoothstep(.0,.05,d);float e2=1.-smoothstep(.0,.028,d);gl_FragColor=vec4(mix(c,vec3(1.,.93,.82),e2*.9),min(1.,.2+.3*f+.6*e+.3*e2)*o);}'});
const teles=Array.from({length:26},()=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(2,2),teleM());m.renderOrder=2;m.visible=false;scene.add(m);return{m,t:0,d:1,u:null}});let teleI=0;
function warnAt(u,shape,x,z,dir,sx,sz,d,w=.1){const q=teles[teleI++%26];q.t=0;q.d=d;q.u=u;q.m.visible=true;q.m.position.set(x,.05+teleI%8*.011,z);q.m.rotation.set(-Math.PI/2,0,dir,'XYZ');q.m.scale.set(sx,sz,1);q.m.material.uniforms.s.value=shape;q.m.material.uniforms.w.value=w;return q}
const hoops=Array.from({length:9},()=>{const m=flat(new THREE.RingGeometry(.93,1,64),0,0xff6a3a,.9);m.position.y=.1;m.visible=false;m.renderOrder=3;scene.add(m);return{m,on:false}});
function hoop(u,x,z,dmg,wait=0,sp=7.5,c=0xff6a3a){const h=hoops.find(q=>!q.on);if(!h)return;Object.assign(h,{on:true,u,x,z,dmg,r:-wait*sp,sp,hit:false,had:new Set()});h.m.material.color.set(c);h.m.position.set(x,.1,z)}
const NOISE='float h(vec2 q){return fract(sin(dot(q,vec2(127.1,311.7)))*43758.5);}float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}';
// upright tongues of flame, turned toward the camera
const tongueM=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{t:{value:0}},vertexShader:'varying vec2 p;varying float s;void main(){p=vec2(uv.x*2.-1.,uv.y);vec4 w=instanceMatrix*vec4(0.,0.,0.,1.);s=w.x*3.1+w.z*5.7;float k=length(instanceMatrix[0].xyz);vec4 v=viewMatrix*w;v.xy+=vec2(position.x*.62,position.y*1.25)*k;gl_Position=projectionMatrix*v;}',fragmentShader:NOISE+'varying vec2 p;varying float s;uniform float t;void main(){float y=p.y,q=n(vec2(p.x*2.2+s,y*2.6-t*3.2+s))*.7+n(vec2(p.x*5.+s,y*6.-t*5.5))*.3;float x=p.x+(q-.5)*y*1.1;float f=(1.-y)*(.35+y*.0+.5*smoothstep(0.,.22,y))-abs(x)*.62+(q-.42)*.55*y;if(f<.03||y<.01)discard;vec3 c=f<.13?vec3(.75,.12,.02):f<.27?vec3(1.,.45,.08):vec3(1.,.85,.42);gl_FragColor=vec4(c,.94);}'});
const tongues=new THREE.InstancedMesh(new THREE.PlaneGeometry(2,1).translate(0,.5,0),tongueM,120);tongues.count=0;tongues.frustumCulled=false;tongues.renderOrder=4;scene.add(tongues);
const flameM=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{t:{value:0}},vertexShader:'varying vec2 p;void main(){p=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}',fragmentShader:NOISE+'varying vec2 p;uniform float t;void main(){float q=n(p*3.5+t*.6)*.6+n(p*8.-t*1.3)*.4;float f=smoothstep(1.05,.2,length(p)+q*.5);gl_FragColor=vec4(mix(vec3(.55,.05,.01),vec3(1.,.5,.1),smoothstep(.35,.9,f*(.55+q))),f*.75);}'});
const fires={L:[],m:new THREE.InstancedMesh(new THREE.PlaneGeometry(2,2).rotateX(-Math.PI/2),flameM,40),add(x,z,r,t,mine=false){if(this.L.length<40)this.L.push({x,z,r,t,mine,k:0})}};fires.m.count=0;fires.m.frustumCulled=false;fires.m.renderOrder=3;scene.add(fires.m);
const jarM=new THREE.Mesh(model([[new THREE.SphereGeometry(.2,10,8),0x8a4a2a],[cone,0xffb040,0,.28,0,0,0,0,.12,.34,.12]]),new THREE.MeshBasicMaterial({vertexColors:true})),lobs=[];
const lobM={rock:new THREE.Mesh(rock,new THREE.MeshLambertMaterial({color:0x5a6676})),net:new THREE.Mesh(new THREE.IcosahedronGeometry(.42,1),new THREE.MeshBasicMaterial({color:0xd8c48a,wireframe:true})),orb:new THREE.Mesh(new THREE.IcosahedronGeometry(.24,1),new THREE.MeshBasicMaterial({color:0xc89aff}))};lobM.rock.scale.setScalar(.42);F.lit(lobM.orb);
const LOBC={rock:[0x9ab0c8,0x5a6676,0xdfe8f4],net:[0xd8c48a,0xa89468,0xfff0c8],orb:[0xc89aff,0x8a5aff,0xffffff]};
function lob(u,x,z,dmg,t=.9,ally=false,kind=''){const m=(lobM[kind]||jarM).clone();scene.add(m);lobs.push({m,u,x0:u.pos.x,z0:u.pos.z,x,z,t:0,d:t,dmg,ally,kind});if(!ally)warnAt(u,0,x,z,0,1.5,1.5,t)}
function hazards(dt){flameM.uniforms.t.value+=dt;tongueM.uniforms.t.value+=dt;
 for(const q of teles)if(q.m.visible){q.t+=dt;q.m.material.uniforms.k.value=Math.min(1,q.t/q.d);q.m.material.uniforms.o.value=q.t>q.d?Math.max(0,1-(q.t-q.d)*7):Math.min(1,q.t*8);if(q.t>q.d+.15||q.u&&q.u.hp<=0)q.m.visible=false}
 for(const h of hoops)if(h.on){h.r+=h.sp*dt;h.m.visible=h.r>0;if(h.r>0){h.m.scale.setScalar(h.r);h.m.material.opacity=Math.min(.9,(14-h.r)*.3);if(!h.hit&&Math.abs(Math.hypot(hero.p.x-h.x,hero.p.z-h.z)-h.r*.965)<.42){if(hero.dashT>0||hero.y>.5)h.hit=true;else{h.hit=true;hurt(h.u,h.dmg)}}for(const a of[...allies])if(!h.had.has(a)&&Math.abs(Math.hypot(a.pos.x-h.x,a.pos.z-h.z)-h.r)<.5){h.had.add(a);strike(a,h.dmg*2,V(h.x,0,h.z),'ally')}}if(h.r>13.5||h.u.hp<=0){h.on=false;h.m.visible=false}}
 fires.L=fires.L.filter(f=>{f.t-=dt;f.k-=dt;if(f.k<=0){f.k=.45;if(f.mine){for(const u of[...foes])if(gap(u,f)<f.r)u.burn=Math.max(u.burn||0,1.6)}else if(hero.y<.4&&Math.hypot(hero.p.x-f.x,hero.p.z-f.z)<f.r*.85)hurt({pos:V(f.x,0,f.z),fire:true},3*aLv()**.5)}if(Math.random()<dt*9)spray(V(f.x+rnd(-f.r,f.r)*.5,.2,f.z+rnd(-f.r,f.r)*.5),1,undefined,.8,[0xff7a2a,0xffc46a]);return f.t>0});
 fires.L.forEach((f,i)=>{const k=f.r*1.15*Math.min(1,f.t*1.5);M.compose(V(f.x,.07+i*.001,f.z),Q.setFromEuler(E.set(0,f.x*9,0)),V(k,1,k));fires.m.setMatrixAt(i,M);for(let j=0;j<3;j++){const a=f.x*5+j*2.1,w=.62+.3*Math.sin(f.z*7+j*4);M.compose(V(f.x+Math.cos(a)*f.r*.42,.03,f.z+Math.sin(a)*f.r*.42),Q.identity(),V(k*w*.72,k*w*.72,k*w*.72));tongues.setMatrixAt(i*3+j,M)}});tongues.count=fires.L.length*3;tongues.instanceMatrix.needsUpdate=true;fires.m.count=fires.L.length;fires.m.instanceMatrix.needsUpdate=true;
 for(const q of[...lobs]){q.t+=dt;const k=Math.min(1,q.t/q.d);q.m.position.set(q.x0+(q.x-q.x0)*k,q.y0?q.y0*(1-k*k):1.4*(1-k)+Math.sin(k*Math.PI)*3.4,q.z0+(q.z-q.z0)*k);q.m.rotation.x+=dt*9;if(k>=1){scene.remove(q.m);lobs.splice(lobs.indexOf(q),1);if(q.kind){const L=LOBC[q.kind];shock(q.x,q.z,q.kind==='rock'?2.6:1.9,.35,L[0]);spray(V(q.x,.4,q.z),q.kind==='net'?6:14,undefined,5,L);snd(q.kind==='net'?'net':q.kind==='rock'?'rock':'curse',q,q.kind==='orb'?.45:1,q.kind==='orb'?1.7:1);if(q.kind==='rock'){crack(q.x,q.z,.5);F.dust(q.x,q.z,7,.6,3);shake=Math.max(shake,.2);breakNear(V(q.x,0,q.z),1.6,6)}const R=q.kind==='net'?1.5:1.65;if(q.ally){for(const u of[...foes])if(gap(u,q)<1.9){strike(u,q.dmg,V(q.x,0,q.z),'ally');if(q.kind==='net')u.stun=Math.max(u.stun,1.6)}}else{if(Math.hypot(hero.p.x-q.x,hero.p.z-q.z)<R&&hero.y<1&&hero.dashT<=0){hurt(q.u,q.dmg);if(q.kind==='net'&&!hero.act){hero.root=1.5;pop(hero.p,'Netted')}if(q.kind==='orb')hero.grave=Math.min(100,hero.grave+6)}for(const a of[...allies])if(Math.hypot(a.pos.x-q.x,a.pos.z-q.z)<R)strike(a,q.dmg,V(q.x,0,q.z),'ally')}continue}shock(q.x,q.z,1.9,.3,0xff8a3a);glare(q.x,.6,q.z,0xff7a2a,26);spray(V(q.x,.4,q.z),12,undefined,5,[0xff7a2a,0xffc46a]);snd(q.mine?'jar':'blast',q,q.mine?1:.6,q.mine?1:1.2);
  if(q.mine){for(const u of[...foes])if(gap(u,q)<2.6){strike(u,q.dmg,V(q.x,0,q.z),'blast');u.burn=3}for(let i=0;i<3;i++)fires.add(q.x+Math.cos(i*2.1),q.z+Math.sin(i*2.1),1.2,4,true);shock(q.x,q.z,3,.4,0xffc46a);shake=Math.max(shake,.35)}else if(q.ally){for(const u of[...foes])if(gap(u,q)<1.8){strike(u,q.dmg,V(q.x,0,q.z),'ally');u.burn=2}}else{fires.add(q.x,q.z,1.35,3.2);if(Math.hypot(hero.p.x-q.x,hero.p.z-q.z)<1.55)hurt(q.u,q.dmg);for(const a of[...allies])if(Math.hypot(a.pos.x-q.x,a.pos.z-q.z)<1.55)strike(a,q.dmg,V(q.x,0,q.z),'ally')}}}}
function clearHaz(){for(const q of teles)q.m.visible=false;for(const h of hoops){h.on=false;h.m.visible=false}fires.L=[];fires.m.count=tongues.count=0;for(const q of lobs)scene.remove(q.m);lobs.length=0}

// skill visuals: flying crescents, a whirling double blade and the spectral bell
const shots=[],shotM=Array.from({length:6},()=>shotMesh(scene,F));let shotI=0;
const ghostM=bellM(),ghost=new THREE.Mesh(bellG,ghostM);ghost.visible=false;ghost.renderOrder=5;scene.add(F.lit(ghost));for(const m of[tongues,fires.m])F.lit(m);for(const h of hoops)F.lit(h.m);
function fx(dt){ lamp.intensity*=Math.exp(-7*dt);if(lamp.intensity<.05)lamp.intensity=0;for(const c of cracks)if(c.t>0){c.t-=dt;c.m.material.opacity=Math.min(1,c.t/1.6);c.m.material.color.setRGB(.95,.1+.16*Math.max(0,c.t-1.8),.02);if(c.t<=0)c.m.visible=false}}

// what each move looks like
const tint=()=>TINT[base(save.eq.weapon||'staff')],fwd=(d,a=hero.dir)=>V(hero.p.x+Math.sin(a)*d,0,hero.p.z+Math.cos(a)*d);let hitN=0;
const show={
 combo(c,any){const h=hero,P=tint(),r=c.r+.75,y=1.12,hot=S.combo>=15,q=fwd(1.5);
  if(c.a==='slash1')F.slash(h.p.x,y,h.p.z,h.dir,{r,side:1,tilt:.32,pal:P});
  if(c.a==='slash2')F.slash(h.p.x,y,h.p.z,h.dir,{r,side:-1,tilt:-.34,pal:P});
  if(c.a==='slash3'){F.lance(h.p.x,1.15,h.p.z,h.dir,c.r+1.5,P,.5);const e=fwd(c.r+.2);F.ringAt(e.x,1.15,e.z,h.dir,1.15,P);F.ringAt(e.x-Math.sin(h.dir),1.15,e.z-Math.cos(h.dir),h.dir,.7,P,.24,.03);F.sparks(e.x,1.15,e.z,8,h.dir,.35,11,P,{g:3,up:1,life:.3})}
  if(c.a==='slash4'){F.slash(h.p.x,1.35,h.p.z,h.dir,{r:r+.35,side:-1,upright:true,pal:P,d:.42});F.slash(h.p.x,.5,h.p.z,h.dir,{r:r+.2,side:1,pal:P,d:.38,wait:.05,o:.75});F.fissure(q.x-Math.sin(h.dir)*.7,q.z-Math.cos(h.dir)*.7,h.dir,c.r+1.9,1.5,1.5,P);F.wave(q.x,q.z,2.6,.42,P);F.dust(q.x,q.z,7,.5,3);F.sparks(q.x,.2,q.z,16,h.dir,.9,8,P,{up:6});F.punch(.45);F.warp(q.x,q.z,2.4,.35,.012,.3);buzz(18);snd('hit-big',null,.7,.8)}
  if(hot&&c.a!=='slash3'){F.slash(h.p.x,y,h.p.z,h.dir,{r:r+.55,side:c.a==='slash1'?1:-1,tilt:c.a==='slash1'?.2:-.2,pal:P,wait:.055,o:.5});F.embers(q.x,.8,q.z,4,1.4,P)}
  if(G.perk.has('burn'))F.embers(q.x,.8,q.z,5,1.2,MOLTEN,{up:2.4})},
 hit(u,a,heavy,kind){if(hitN++>7)return;const k=u.boss?u.rad*.7:.25,x=u.pos.x-Math.sin(a)*k,z=u.pos.z-Math.cos(a)*k,y=1.1+u.y+(u.boss?.6:0)+rnd(-.15,.25),P=kind==='cyclone'?SOUL:kind==='slam'||kind==='toll'||kind==='crescent'?GOLD:tint();F.star(x,y,z,heavy?2.5:1.7,P[1],heavy?.24:.17);if(heavy)F.star(x,y,z,1.3,P[0],.14);F.sparks(x,y,z,heavy?10:6,a,.7,heavy?11:8,P);if(heavy&&hitN<4)F.ringAt(x,y,z,a,.95,P,.24)},
 slain(u,burst){F.orbit(u.pos.x,.3,u.pos.z,burst?7:4,.55,{rise:2.6,spin:7,close:.5,life:.75,size:.15});if(burst)F.sparks(u.pos.x,1,u.pos.z,8,undefined,0,8,SOUL,{up:5})},
 dash(a){const h=hero;F.wave(h.p.x,h.p.z,1.7,.32,tint());F.dust(h.p.x,h.p.z,5,.3,2);F.ringAt(h.p.x,1.1,h.p.z,a,1.3,tint(),.3);h.gT=0;snd('dash')},
 dashing(dt){const h=hero;if((h.gT-=dt)<=0){h.gT=.036;F.after(tint(),.34);for(const o of[-.45,.45])F.put(0,h.p.x+Math.cos(h.dashA)*o,rnd(.4,1.6),h.p.z-Math.sin(h.dashA)*o,Math.sin(h.dashA)*-9,0,Math.cos(h.dashA)*-9,.24,.05,tint()[1],0,3)}},
 charging(full){const h=hero;if(!h.sig)h.sig=F.sigil(h.p.x,h.p.z,RULES.swingR*.82,6,tint(),{grow:1/6,hold:.95,o:.9});if(Math.random()<.5)F.orbit(h.p.x,.2,h.p.z,2,3.1,{rise:1.6,spin:4,close:.95,life:.6,size:.13,pal:tint()});if(full){F.star(h.p.x,1.9,h.p.z,2.6,tint()[1],.4);F.wave(h.p.x,h.p.z,2,.4,tint());buzz(12)}},
 uncharge(){const q=hero.sig;if(q){if(q.t<5.4)q.t=5.7;hero.sig=null}},
 swing(){const h=hero,P=tint(),R1=RULES.swingR+.9;F.slash(h.p.x,1,h.p.z,h.dir,{r:R1,pal:P,d:.45,tilt:.08});F.slash(h.p.x,1.15,h.p.z,h.dir+Math.PI,{r:R1,pal:P,d:.45,tilt:-.08});F.dome(h.p.x,h.p.z,R1,.5,P);F.wave(h.p.x,h.p.z,R1+1.6,.6,P,.1);F.sparks(h.p.x,.7,h.p.z,22,undefined,0,12,P,{g:4,up:1.5});F.dust(h.p.x,h.p.z,10,1.2,4.5);F.warp(h.p.x,h.p.z,5,.5,.026);F.punch(.6);buzz(28)},
 crescent(){const h=hero,P=tint(),q=fwd(1.2);F.slash(h.p.x,1.05,h.p.z,h.dir,{r:3.4,pal:P,d:.36});F.ringAt(q.x,1.1,q.z,h.dir,1.9,P,.34);F.star(q.x,1.2,q.z,4,P[1],.26);F.sparks(q.x,1,q.z,14,h.dir,.8,13,P,{g:3,up:2});F.dust(h.p.x,h.p.z,5,.6,2.5);F.punch(.35);F.warp(q.x,q.z,3,.35,.016);buzz(15);snd('crescent');snd('maren-e',null,.8)},
 flying(q,dt){const P=q.pal;q.w=(q.w||0)-dt;if(q.w<=0){q.w=.07;F.wave(q.p.x,q.p.z,1.9,.4,P);F.dust(q.p.x,q.p.z,1.4,1.2,1.4)}const o=rnd(-2.3,2.3),x=q.p.x+Math.cos(q.a)*o,z=q.p.z-Math.sin(q.a)*o;F.sparks(x,.8,z,1.6,q.a+Math.PI,.3,6,P,{g:4,up:1.5});if(Math.random()<.5)F.embers(x,.5,z,1,.2,P)},
 leapUp(a){const h=hero;F.wave(h.p.x,h.p.z,2.4,.4,MOLTEN);F.pillar(h.p.x,h.p.z,.55,4.5,.36,GOLD);F.dust(h.p.x,h.p.z,9,.4,4);F.sigil(a.x1,a.z1,2.9,1.05,MOLTEN,{grow:.4,hold:.6});a.gT=0;snd('leapup');snd('maren-e',null,1)},
 leaping(a,dt){if((a.gT-=dt)<=0){a.gT=.062;F.after(MOLTEN,.36)}F.embers(hero.p.x,hero.y+.6,hero.p.z,1.2,.4,MOLTEN,{up:.5})},
 slam(r){const x=hero.p.x,z=hero.p.z,a0=rnd(TAU);for(let i=0;i<6;i++)F.fissure(x+Math.sin(a0+i*TAU/6)*.35,z+Math.cos(a0+i*TAU/6)*.35,a0+i*TAU/6+rnd(-.2,.2),rnd(3.2,4.4),1.5,2);F.erupt(x,z,r*.8,F.level?10:7,.03);F.wave(x,z,r+2.4,.6,MOLTEN);F.wave(x,z,r*.8,.4,GOLD,.08);F.dome(x,z,r+.6,.5,MOLTEN);F.pillar(x,z,1.25,6.5,.5,MOLTEN);F.dust(x,z,16,1.2,5.5,EARTH,1.8);F.sparks(x,.3,z,26,undefined,0,10,MOLTEN,{up:9,life:.7});F.embers(x,.3,z,16,3,MOLTEN,{life:1.5});F.warp(x,z,6,.6,.036);F.punch(.9);F.flash(.45);buzz([35,30,20])},
 storm(dt,t,T2){const h=hero;h.sT=(h.sT||0)-dt;if(h.sT<=0){h.sT=.07;F.orbit(h.p.x,.1,h.p.z,4,2.9,{rise:3.4,spin:11,close:.35,life:.8,size:.15});F.orbit(h.p.x,.1,h.p.z,2,2.5,{rise:2,spin:14,close:.3,life:.6,size:.09,pal:[0xffffff,0xd8e4ec]});F.dust(h.p.x,h.p.z,2.4,2,1.6)}h.wT=(h.wT||0)-dt;if(h.wT<=0){h.wT=.3;F.wave(h.p.x,h.p.z,3.6,.45,SOUL);snd('spin',null,.9)}},
 burst(r){const h=hero;F.wave(h.p.x,h.p.z,r+2.6,.6,SOUL);F.dome(h.p.x,h.p.z,r+1,.5,SOUL);F.slash(h.p.x,1,h.p.z,h.dir,{r:r+1.4,pal:SOUL,d:.45});F.slash(h.p.x,1,h.p.z,h.dir+Math.PI,{r:r+1.4,pal:SOUL,d:.45});F.sparks(h.p.x,1,h.p.z,26,undefined,0,13,SOUL,{g:3,up:3});F.dust(h.p.x,h.p.z,10,1.5,5);F.warp(h.p.x,h.p.z,5.5,.5,.026);F.punch(.55);buzz(28)},
 tollStart(){const h=hero;F.sigil(h.p.x,h.p.z,7.6,2.7,GOLD,{grow:.27,hold:.68});F.wave(h.p.x,h.p.z,3,.5,GOLD);h.sT=0;buzz(20);snd('tollrise')},
 tollRise(dt,t){const h=hero;h.sT-=dt;if(h.sT<=0){h.sT=.045;F.orbit(h.p.x,.1,h.p.z,5,rnd(4,7.5),{rise:4.2,spin:3.2,close:.93,life:.85,size:.2});const a=rnd(TAU),r=rnd(5,7.4);F.pillar(h.p.x+Math.sin(a)*r,h.p.z+Math.cos(a)*r,.22,3.4,.45,SOUL)}},
 toll(r){const x=hero.p.x,z=hero.p.z,a0=rnd(TAU);for(let i=0;i<8;i++)F.fissure(x+Math.sin(a0+i*TAU/8)*1.7,z+Math.cos(a0+i*TAU/8)*1.7,a0+i*TAU/8+rnd(-.12,.12),rnd(6,8.5),2.1,2.6,GOLD);for(let i=0;i<3;i++){F.dome(x,z,r*(.7+.18*i),.8,i%2?SOUL:GOLD,i*.2);F.wave(x,z,r*(.65+.22*i)+1,.85,i%2?SOUL:GOLD,i*.2)}F.pillar(x,z,2.6,12,.6,GOLD,.3);F.erupt(x,z,5.2,F.level?16:9,.12,1.5);F.dust(x,z,13,3,8,EARTH,2);F.sparks(x,.4,z,60,undefined,0,17,GOLD,{up:11,life:.9,size:.07});F.embers(x,.4,z,46,8,GOLD,{life:2.2,up:2.6});F.orbit(x,.2,z,26,6,{rise:6,spin:2,close:.3,life:1.5,size:.24,wait:.5});F.warp(x,z,12,.8,.045,1);F.warp(x,z,13,.9,.035,1);later.push({t:.2,f(){F.warp(x,z,13,.8,.03,1)}});F.punch(1.25);F.flash(1);buzz([70,40,40,40,25])}};

// ---------- sound ----------
const PENT=[0,3,5,7,10,12,15,17,19,22],A=makeSound(store,sound);
// name of the sound, where it is, how loud, how fast
const snd=(n,p,v,r,o)=>A.play(n,{...(p?{x:p.x,z:p.z}:{}),v,r,...o});
// how each weapon swings and lands, and what each body is made of
const WS={staff:['staff','blunt'],glaive:['blade','blade'],hook:['chain','blade','x-chain'],maul:['heavy','blunt','x-burn'],tithe:['fast','blade'],spade:['tool','blunt'],tollham:['heavy','blunt','x-bell'],anchor:['chain','blunt','x-chain'],pick:['tool','blade'],scythe:['blade','blade']},wsOf=()=>WS[base(save.eq.weapon||'staff')]||WS.staff;
const BODY={reedback:'m-straw',crawler:'m-shell',frozen:'x-ice',cragram:'m-stone',quarrier:'m-stone',stoker:'m-metal',cinder:'m-ember',strawman:'m-straw',moorman:'x-chain',pallbearer:'m-wood',fenhound:'m-bone',thatch:'m-straw',ferryman:'x-chain',hask:'m-stone',wickmother:'m-ember',tithe:'x-chain',crail:'m-metal'};
// a voice from an enemy: n notices you, a attacks, h is hit, d dies
const cry=(u,w,v=1)=>{const big=u.el?.84:1;snd(`${u.boss?'huge':u.k}-${w}`,u.pos,v*(u.ally?.45:u.boss?.9:1),big*(u.ally?1.06:1),{max:w==='h'?2:2,gap:w==='h'?.16:.07})};
const bossId=u=>{const k=Object.keys(BOSSES).find(k=>BOSSES[k]===u.boss);return k==='tithe'?S.units.indexOf(u)?'younger':'elder':k},NAMES={elder:'Elder Brother',younger:'Younger Brother'};
let sayT=0;function bark(u,when,o){if(!u?.boss||S.hail&&when!=='enter')return false;const id=bossId(u),q=A.bark(id,when,{...o,x:u.pos.x});if(!q)return false;const e=$('say');e.innerHTML='';if(u.boss.pair){const b=document.createElement('b');b.textContent=NAMES[id];e.append(b)}e.append(q.t);e.hidden=false;clearTimeout(sayT);sayT=setTimeout(()=>e.hidden=true,q.d*1000+500);return true}
const mute=()=>{A.hush();$('say').hidden=true};

// ---------- state ----------
const gap=(u,p)=>Math.hypot(u.pos.x-(p.x),u.pos.z-(p.z))-(u.rad||0),corpses=[];
let mode='title',S,foes=[],allies=[],souls=[],hero,shake=0,stop=0,hurtA=0;
const input={down:false,id:null,sx:0,sy:0,x:0,y:0,t:0,kind:''},keys={};
const netM=new THREE.Mesh(new THREE.SphereGeometry(.85,12,8,0,TAU,0,1.7),new THREE.MeshBasicMaterial({color:0xd8c48a,wireframe:true,transparent:true,opacity:.75}));netM.visible=false;scene.add(netM);
function reset(){quest.clear();for(const a of[...foes,...allies]){scene.remove(a.warn);putBack(a.b)}for(const f of fallen)putBack(f.b);fallen.length=0;for(const s of souls)scene.remove(s.o);for(const q of shots)q.m.visible=false;shots.length=later.length=0;clearHaz();for(const c of corpses)putBack(c.b);corpses.length=0;ghost.visible=false;F.clear();cloth.reset();foes=[];allies=[];souls=[];clearFx();
 hero={p:V(0,0,2),dir:0,hp:G.hp,grave:0,to:null,foe:null,dashT:0,dashCd:0,dashA:0,dashHit:null,charge:0,atk:0,swingT:0,spin:0,walk:0,moving:false,flash:0,y:0,act:null,step:-1,since:9,cds:[0,0,0,0],flinch:0,ringT:0,revive:G.perk.has('revive'),pull:null,root:0};netM.visible=false;
 S={gold:0,loot:[],opened:0,wave:0,rest:1.2,queue:[],time:0,kills:0,raised:0,absorbed:0,laid:0,combo:0,comboT:0,frames:0,low:0,peak:0,fury:0,best:0,skills:0,elites:0,bosses:0,smash:0,air:0,crowd:0,iron:0,shard:0,used:{},el:0,boss:null,down:0,did:S?.did||{}};hb.o.rotation.set(0,0,0);setProps(true)}
const maxHp=()=>G.hp*(1-.05*hero.grave/10),power=()=>1+.04*hero.grave/10;
function big(t){const b=$('big');b.textContent=t;b.style.opacity=1;clearTimeout(big.t);big.t=setTimeout(()=>b.style.opacity=0,1500)}
function pop(p,t){if(document.querySelectorAll('.pop').length>6)return;const v=V(p.x,2.3,p.z).project(cam),e=document.createElement('div');e.className='pop';e.textContent=t;e.style.transform=`translate(${(v.x+1)/2*view.W}px,${(1-v.y)/2*view.H}px) translate(-50%,-50%)`;$('hud').append(e);setTimeout(()=>e.remove(),650)}

function makeUnit(k,x,z,ally,f0){const l=TIERS[tier].k*aLv(),f=f0||{...FOES[k],hp:FOES[k].hp*1.1*(1+(l-1)*.7),dmg:FOES[k].dmg*1.2*(1+(l-1)*.65),speed:FOES[k].speed*(ally?1:omen?.speed||1)},b=rig(modelOf(k)),u={k,m:modelOf(k),f,b,o:b.o,px:x,pz:z,see:true,rec:0,go:0,spew:0,idle:0,pos:V(x,0,z),dir:0,hp:f.hp*(ally?RULES.allyHp*G.ally:1),ally,st:'walk',t:0,cd:rnd(.6),stun:0,open:0,flash:0,walk:rnd(6),target:null,think:0,kv:V(),rise:.9,missing:0,y:0,vy:0,air:false,lie:0,up:0,fl:0};
 u.warn=flat(warnG,0,0xc3241f,0);u.warn.position.y=.04;b.o.scale.setScalar(f.size*rnd(.95,1.05));scene.add(b.o,u.warn);play(b,b.acts.rise?'rise':'roar',0,1.15,0);b.mx.update(0);if(ally)paint(u,soulMat);else if(FOES[k]?.tint){u.skin=tintM[k]??=toon({emissive:FOES[k].tint,emissiveIntensity:.42});paint(u,u.skin)}b.o.position.copy(u.pos);return u}
const tintM={};function paint(u,m){if(u.mat===m)return;u.mat=m;u.b.mesh.material=m}
// a champion is a bigger enemy with one special trait
const auraG=new THREE.RingGeometry(.62,.8,40),elM={};for(const k in ELITES)elM[k]=toon({emissive:ELITES[k].c,emissiveIntensity:.28});
function champion(u,k){const q=ELITES[k];u.el=k;u.f={...u.f,hp:u.f.hp*q.hp,dmg:u.f.dmg*q.dmg,speed:u.f.speed*q.speed,windup:u.f.windup*q.windup};u.hp=u.f.hp;u.skin=elM[k];u.rad=.18;u.o.scale.multiplyScalar(1.28);u.aura=u.b.aura=flat(auraG,0,q.c,.8);u.aura.position.y=.05;scene.add(u.aura);u.cd=1;later.push({t:.5,f(){if(u.hp>0)pop(u.pos,`${q.name} ${nameOf(u.k)}`)}});return u}
function champStep(u,dt){const q=ELITES[u.el];u.et=(u.et||0)-dt;if(u.et>0)return;u.et=q.heal?1:.7;if(q.fire&&u.moving&&fires.L.length<26)fires.add(u.pos.x,u.pos.z,.8,1.8);
 if(q.heal){let n=0;for(const o of foes)if(o!==u&&!o.boss&&o.hp<o.f.hp&&gap(o,u.pos)<5.5){o.hp=Math.min(o.f.hp,o.hp+o.f.hp*.12);n++;spray(V(o.pos.x,1.4,o.pos.z),2,undefined,1,[0x9dff70,0xd8ffc0])}if(n)shock(u.pos.x,u.pos.z,5,.6,0x9dff70)}}
function spawn(k,x,z,el){if(x===undefined)[x,z]=land.spot(hero.p.x,hero.p.z,area.endless?6:4,area.endless?13:9);const u=makeUnit(k,x,z,false);u.dir=ang(u.pos,hero.p);if(el)champion(u,el);foes.push(u);if(area.endless&&Math.random()<.4||S.boss||el)cry(u,'n');spray(V(u.pos.x,.1,u.pos.z),5,undefined,2,[0x54473b,0x3a322b]);return u}
// everyone in a group notices at once; sleepers only when you come close
function wake(u){for(const o of foes)if(o.idle&&(o===u||o.camp===u.camp&&(o.idle===1||dist(o.pos,u.pos)<4.5))){o.idle=0;o.cd=rnd(.2,1);o.think=0;if(o===u||Math.random()<.3)F.star(o.pos.x,2.2,o.pos.z,1,0xff5a3a,.3)}if(!u.woke){u.woke=1;cry(u,'n')}}
const unwarn=u=>{for(const q of teles)if(q.u===u)q.m.visible=false};

// ---------- damage ----------
function launch(u,a,h,v){if(u.el&&ELITES[u.el].solid){u.kv.set(Math.sin(a)*h*.4,0,Math.cos(a)*h*.4);return}S.air++;if(u.el){h*=.7;v*=.6}if(u.k==='reedback'||u.f.solid){h*=.7;v*=.7}u.go=u.spew=u.rec=0;if(u.spw){u.spw=0;unwarn(u)}u.air=true;u.hop=false;u.y=Math.max(u.y,.05);u.vy=v;u.kv.set(Math.sin(a)*h,0,Math.cos(a)*h);u.st='walk';u.lie=u.up=0;u.spun=rnd(-5,5)}
function strike(u,dmg,src,kind){
 if(u.hp<=0)return false;const B=BLOW[kind],a=ang(src,u.pos),blade=kind==='basic'||kind==='thrust'||kind==='cleave'||kind==='swing',mine=blade||kind==='dash'||kind==='crescent'||kind==='slam'||kind==='cyclone'||kind==='toll';
 if(mine&&!u.ally){if(!blade&&kind!=='dash'&&G.perk.has('skills'))dmg*=1.15;if(Math.random()<G.crit){dmg*=2;pop(u.pos,'Double')}if(blade&&G.perk.has('burn'))u.burn=2.2}
 if(mine&&!u.ally&&u.hp<u.f.hp/3)dmg*=G.exec;if(u.boss)return hitBoss(u,dmg,a,B,kind);
 if(u.idle)wake(u);const blocked=!B.pierce&&u.k==='reedback'&&!u.ally&&u.open<=0&&!u.air&&!(u.lie>0)&&Math.abs(angDiff(ang(u.pos,src),u.dir))<1.05;
 if(kind==='swing'||kind==='cleave'||kind==='cyclone'){u.open=1.5;u.stun=Math.max(u.stun,.6)}if((kind==='dash'||kind==='crescent')&&u.k==='reedback')u.stun=1.4;
 if(B.k&&!u.air)u.kv.set(Math.sin(a)*B.k,0,Math.cos(a)*B.k);if(blade&&G.perk.has('pull')&&!B.up&&!u.air&&gap(u,hero.p)>1.3)u.kv.multiplyScalar(-1.1);
 if(blocked){snd('block',u.pos);spray(V(u.pos.x,1.1,u.pos.z),5,a+Math.PI,4,[0xffd890,0x9a8748]);pop(u.pos,'Blocked');return false}
 if(mine&&!u.ally)show.hit(u,a,!!B.heavy,kind);u.hp-=dmg;u.flash=.07;u.fl=.26;u.nf=true;if(u.st==='windup'&&kind!=='ally'&&(u.k!=='reedback'&&!u.f.solid&&!u.el||B.heavy)){u.st='walk';u.cd=u.spw?.9:.3;if(u.spw){u.spw=0;unwarn(u)}}if(B.heavy){if(u.go>0){u.go=0;u.y=0}u.spew=0}
 if(!u.ally&&kind!=='ally'&&kind!=='toll')S.fury=Math.min(RULES.fury,S.fury+.7*G.fury);
 if(u.hp>0&&(B.up||kind==='thrust'&&G.perk.has('launch'))&&!u.ally)launch(u,a,B.k*rnd(.8,1.1),(B.up||4)*(G.perk.has('launch')&&blade?1.35:1)*rnd(.85,1.1));
 const at=V(u.pos.x,1.1,u.pos.z);spray(at,B.heavy?12:7,a);if(gore)stain(u.pos.x+Math.sin(a)*rnd(1.2),u.pos.z+Math.cos(a)*rnd(1.2),rnd(.2,.45));
 {const W=wsOf();if(kind==='burn')snd('x-burn',u.pos,.35,1,{max:1,gap:.3});else{snd(mine&&W[1]==='blade'?'hit-blade':'hit-blunt',u.pos,mine?1:.55,1,{max:4,gap:.03});if(B.heavy&&mine)snd('hit-big',u.pos,.9,1,{max:2});if(blade&&W[2])snd(W[2],u.pos,.7,W[2]==='x-bell'?rnd(.9,1.1):1,{gap:.09});if(BODY[u.k])snd(BODY[u.k],u.pos,.8,1,{gap:.07});if(u.hp>0)cry(u,'h')}}
 if(u.hp>0){if(gore===2&&!u.missing&&!u.el&&u.k!=='reedback'&&!u.f.solid&&Math.random()<.45){u.missing=1;fling(u,Math.random()<.5?'armL':'armR',src,4)}}else kill(u,src,kind);return true}
// the closest walkable point to a spot, seen from a safe one
function near(x,z,from=hero.p){const p={x,z};land.slide(p,from.x,from.z,.6);return[p.x,p.z]}
function dropSoul(x,z,k,el){const o=new THREE.Group();o.add(F.lit(new THREE.Mesh(soulG,soulM)));F.orbit(x,.1,z,4,.7,{rise:1.4,spin:6,life:.7,size:.13});const h=new THREE.Mesh(haloG,haloM);h.position.y=-.75;o.add(h);o.position.set(x,.8,z);scene.add(o);if(el)o.scale.setScalar(1.5);souls.push({o,k,el,t:0})}
// bosses cannot be thrown or cut apart; enough damage staggers them and shakes two souls loose
const blade_=k=>k==='basic'||k==='thrust'||k==='cleave'||k==='swing';
function hitBoss(u,dmg,a,B,kind){if(u.inv>0||S.down)return false;if(u.stun>0)dmg*=1.35;if(kind==='toll')dmg*=1.2;u.hp-=dmg;u.flash=.05;if(!(u.stun>0))u.poise+=dmg*(B.heavy?1.35:.7);if(kind!=='toll'&&kind!=='ally')S.fury=Math.min(RULES.fury,S.fury+1.1*G.fury);
 const at=V(u.pos.x-Math.sin(a)*u.rad*.7,1.2+rnd(1.2),u.pos.z-Math.cos(a)*u.rad*.7);if(kind!=='ally'&&kind!=='burn')show.hit(u,a,!!B.heavy,kind);spray(at,B.heavy?14:7,a+Math.PI,4.5);if(gore&&Math.random()<.5)stain(u.pos.x-Math.sin(a)*rnd(1.5),u.pos.z-Math.cos(a)*rnd(1.5),rnd(.25,.6));if(kind!=='burn'){const W=wsOf(),m=BODY[Object.keys(BOSSES).find(k=>BOSSES[k]===u.boss)];snd(kind!=='ally'&&W[1]==='blade'?'hit-blade':'hit-blunt',u.pos,kind==='ally'?.5:1,.92,{max:4,gap:.03});if(B.heavy)snd('hit-big',u.pos,.9);if(blade_(kind)&&W[2])snd(W[2],u.pos,.6);if(m)snd(m,u.pos,.7,.85,{gap:.12});if(Math.random()<.16)cry(u,'h',.8)}if(u.hp>0&&u.hp<u.f.hp*.3&&!u.low){u.low=1;bark(u,'low',{force:true})}
 if(u.hp<=0){u.hp=0;fell(u,a);return true}
 if(u.poise>u.f.hp*(.15+.04*(u.stags||0))&&!(u.stun>0)){u.poise=0;u.stags=(u.stags||0)+1;u.stun=2.1;u.mv=null;for(const q of teles)if(q.u===u)q.m.visible=false;pop(V(u.pos.x,0,u.pos.z),'Staggered');F.dome(u.pos.x,u.pos.z,3.4,.5,GOLD);F.wave(u.pos.x,u.pos.z,4.5,.6,GOLD);F.star(u.pos.x,2.4,u.pos.z,5,0xffd070,.35);F.warp(u.pos.x,u.pos.z,4,.4,.02);for(const q of[-1,1])dropSoul(...near(u.pos.x+q*(u.rad+1.6),u.pos.z+1,u.pos),mobOf(area.mob));shake=Math.max(shake,.4);snd('stagger',u.pos);cry(u,'h');later.push({t:.35,f(){bark(u,'stag',{p:.8})}})}return true}
function fell(u,a){S.bosses++;S.shard+=1+tier;foes.splice(foes.indexOf(u),1);scene.remove(u.warn);S.kills++;paint(u,u.skin||skinM);play(u.b,'die',0,.8,.08);u.b.acts.die[0].setLoop(THREE.LoopOnce);corpses.push({b:u.b,u,t:0});stop=.28;shake=.9;shock(u.pos.x,u.pos.z,7,.8);F.pillar(u.pos.x,u.pos.z,1.8,11,1.4,SOUL);F.dome(u.pos.x,u.pos.z,7,.9,SOUL,.1);F.orbit(u.pos.x,.3,u.pos.z,36,2.4,{rise:5,spin:4,close:.6,life:1.7,size:.24,wait:1});F.embers(u.pos.x,1,u.pos.z,26,2,SOUL,{life:2});F.warp(u.pos.x,u.pos.z,8,.8,.045,1.5);F.flash(.6);F.punch(.8);buzz([80,50,60]);glare(u.pos.x,2,u.pos.z,0xffa050,90);spray(V(u.pos.x,1.8,u.pos.z),60,undefined,8);for(let i=0;i<5;i++)stain(u.pos.x+rnd(-1.4,1.4),u.pos.z+rnd(-1.4,1.4),rnd(.6,1.4));snd('fell',u.pos);cry(u,'d');{const mate=foes.find(o=>o.boss);later.push({t:.5,f(){bark(u,'die',{force:true})}});if(mate)later.push({t:3.6,f(){if(mate.hp>0)bark(mate,'alone',{force:true})}})}
 if(area.endless){if(!foes.some(o=>o.boss)){A.music('night');S.boss=null;S.rest=3;quest.slain(u);for(let i=0;i<4;i++)dropSoul(...near(u.pos.x+rnd(-2,2),u.pos.z+rnd(-2,2),u.pos),'drowned')}return}
 if(!foes.some(o=>o.boss)){A.music(area.id);S.down=.01;S.fallen=u;quest.slain(u);S.queue=[];clearHaz();later.push({t:.5,f(){for(const o of[...foes])strike(o,9999,u.pos,'toll')}});for(const s of souls)s.t=Math.min(s.t,2)}}
function kill(u,src,kind){
 scene.remove(u.warn);const at=V(u.pos.x,1,u.pos.z);
 unwarn(u);if(u.ally){spray(at,16,undefined,3,[0xff9a86,0xffc9b8]);putBack(u.b);allies.splice(allies.indexOf(u),1);pop(u.pos,'Ally fell');cry(u,'d');return}
 foes.splice(foes.indexOf(u),1);S.kills++;if(G.perk.has('leech')&&kind!=='ally'&&kind!=='blast')hero.hp=Math.min(maxHp(),hero.hp+1);if(u.f.boom&&BLOW[kind].heavy)blast(u.pos.x,u.pos.z,false);if(u.k==='pallbearer'){const k=area.id==='chapel'?'choir':'drowned',x=u.pos.x,z=u.pos.z;later.push({t:.7,f(){if(mode==='play'&&!S.down&&foes.length<RULES.crowd+4){spawn(k,...near(x+.6,z+.4,{x,z}));pop({x,z},'The coffin opens')}}})}quest.slain(u);unwarn(u);if(kind!=='toll')S.fury=Math.min(RULES.fury,S.fury+3*G.fury);paint(u,skinM);
 const B=BLOW[kind],away=kind==='cyclone'?rnd(TAU):ang(src,u.pos);at.y+=u.y;show.slain(u,!!B.heavy);cry(u,'d');
 if(gore===2){const heavy=!!B.heavy,all=['head','armL','armR','legL','legR','torso'],burst=heavy&&Math.random()<.4;if(burst)snd('gib',u.pos);
  const cut=burst?all:heavy?all.slice(0,5).sort(()=>Math.random()-.5).slice(0,Math.random()*3|0):[['head'],['head','armR'],['armL'],[]][Math.random()*4|0];
  for(const n of cut)fling(u,n,src,heavy?7:4);spray(at,burst?30:18,burst?undefined:away,heavy?6:4.5);stain(u.pos.x,u.pos.z,burst?rnd(1.1,1.6):rnd(.5,.8));
  if(burst)putBack(u.b);else fall(u,away,B)}
 else if(gore===1){spray(at,10,away);fall(u,away,B)}
 else{spray(at,22,undefined,3);putBack(u.b)}
 dropSoul(...(u.wet?near(u.wet[0],u.wet[1]):[u.pos.x,u.pos.z]),u.k,u.el);if(u.el){S.elites++;S.iron+=1+(tier>0);if(Math.random()<.35+tier*.15)S.shard++;pop(at,'Champion slain');shock(u.pos.x,u.pos.z,4,.5,ELITES[u.el].c);snd('gear',at);if(ELITES[u.el].fire)blast(u.pos.x,u.pos.z,false)}
 if(kind!=='ally'){stop=Math.max(stop,B.heavy?.05:.03)}}
const fallen=[];function fall(u,a,B){const f=Math.max(3,(B.k||5)*.75),k=u.k==='reedback'?.75:1;const rd=new Ragdoll(u.b,T[u.m].bind,V(Math.sin(a)*f*k+u.kv.x*.2,(B.up||2.2)*.62*k+Math.max(0,u.vy*.5),Math.cos(a)*f*k+u.kv.z*.2),B.heavy?1.7:1);
 if(u.aura){scene.remove(u.aura);u.b.aura=null}fallen.push({b:u.b,rd,t:0,bled:false});if(fallen.length>14)putBack(fallen.shift().b)}
function hurt(u,dmg){if(hero.dashT>0||mode!=='play'||S.down)return;if(hero.act){if(hero.act.n!=='crescent'&&hero.act.n!=='cyclone')return;if(hero.act.n==='cyclone')dmg*=.5}dmg*=G.armor;if(u.boss===undefined&&!u.fire&&G.perk.has('thorns'))u.burn=2.5;const g=!u.fire&&!u.boss&&allies.find(a=>a.k==='reedback'&&dist(a.pos,hero.p)<2.6);
 if(g){pop(g.pos,'Shielded');strike(g,dmg,u.pos,'ally');return}
 hero.hp-=dmg;hero.flash=.1;hero.flinch=.24;hurtA=.8;shake=Math.max(shake,.25);snd('ouch',null,1,1,{gap:.12});snd('maren-h',null,.9,1,{gap:.45,max:1});if(gore)spray(V(hero.p.x,1.2,hero.p.z),6,ang(u.pos,hero.p));
 if(hero.hp<=0){if(hero.revive){hero.revive=false;hero.hp=Math.min(40,maxHp());pop(hero.p,'The fare is paid');shock(hero.p.x,hero.p.z,5,.6,0x7dffe0);snd('revive');for(const f of[...foes])if(gap(f,hero.p)<5)strike(f,20,hero.p,'slam');return}hero.hp=0;end(false)}}

// ---------- hero actions ----------
function dash(a){if(hero.dashCd>0||hero.dashT>0||mode!=='play')return;hero.root=0;hero.dashA=hero.dir=a;hero.dashT=RULES.dashTime;hero.dashCd=RULES.dashWait*G.dash;hero.dashHit=new Set();hero.to=hero.foe=null;hero.charge=0;S.did.dash=1;show.dash(a)}
function breakNear(c,r,pow=6){for(const p of[...props])if(Math.hypot(p.p.x-c.x,p.p.z-c.z)<r)smash(p,ang(c,p.p),pow);for(const f of fallen){const q=f.rd.at,d=Math.hypot(q.x-c.x,q.z-c.z);if(d<r){const a=Math.atan2(q.x-c.x,q.z-c.z);f.rd.shove(q.x,q.z,1.2,Math.sin(a)*.11,Math.cos(a)*.11,.09)}}}
function swing(){hero.charge=0;hero.spin=.4;show.uncharge();show.swing();shock(hero.p.x,hero.p.z,RULES.swingR);breakNear(hero.p,RULES.swingR);shake=Math.max(shake,.35);S.did.swing=1;snd('bellswing');snd('sw-'+wsOf()[0],null,1,.8);snd('maren-e',null,1);
 for(const u of[...foes])if(gap(u,hero.p)<RULES.swingR+.3)strike(u,RULES.swing*G.dmg/10*power(),hero.p,'swing')}
function skill(i){const k=SKILLS[i];if(mode!=='play'||hero.act||hero.dashT>0)return;if(k.id==='toll'?S.fury<RULES.fury:hero.cds[i]>0)return pop(hero.p,k.id==='toll'?'Fury is not full':'Not ready');
 let t=null,best=-1;for(const u of foes){const d=gap(u,hero.p);if(d>9.5||u.rise>0)continue;const near=foes.reduce((n,o)=>n+(dist(o.pos,u.pos)<2.5?1:0),0),v=k.id==='leap'?near*2-d*.3:20-d;if(v>best){best=v;t=u}}
 if(t&&k.id!=='cyclone')hero.dir=ang(hero.p,t.pos);const a={n:k.id,k,t:0,f:0};hero.act=a;hero.root=0;hero.charge=0;hero.swingT=0;hero.spin=0;if(k.id!=='cyclone')hero.to=hero.foe=null;S.did.skill=1;S.skills++;if(k.id==='toll'){S.fury=0;S.did.toll=1}else hero.cds[i]=k.cd*G.cd*G.skcd[i];
 if(k.id==='leap'){a.x0=hero.p.x;a.z0=hero.p.z;const d=t?Math.min(8.5,dist(t.pos,hero.p)):4.5;for(let q=d;;q-=.4){a.x1=hero.p.x+Math.sin(hero.dir)*q;a.z1=hero.p.z+Math.cos(hero.dir)*q;const g=land.gate;if(q<=0||land.d(a.x1,a.z1)>.5&&!(g&&!g.open&&(hero.p.z-g.z)*(a.z1-g.z)<0))break}show.leapUp(a)}
 if(k.id==='toll'){big(k.name);show.tollStart()}if(k.id==='cyclone'){a.snd=A.play('storm',{v:.9});snd('maren-e',null,.9)}}
// runs the current skill; returns false once it is over
function act(dt){const a=hero.act,k=a.k,p0=a.t,t=a.t+=dt,at=x=>p0<x&&t>=x,h=hero,P=power();
 if(a.n==='crescent'){if(at(.19)){for(const w of save.sk[0]>2?[0,-.38,.38]:[0]){const m=shotM[shotI++%6];m.visible=true;m.userData.tint(tint());shots.push({m,pal:tint(),p:h.p.clone(),a:h.dir+w,t:0,hit:new Set(),far:save.sk[0]>4?1.5:.75})}show.crescent();glare(h.p.x,1,h.p.z,0xffa050,25);shake=Math.max(shake,.18)}if(t>.46)h.act=null}
 if(a.n==='leap'){const q=clamp(t/.52,0,1);h.p.x=a.x0+(a.x1-a.x0)*q;h.p.z=a.z0+(a.z1-a.z0)*q;h.y=Math.sin(q*Math.PI)*2.7;if(q<1)show.leaping(a,dt);if(at(.52)){h.y=0;show.slam(k.r);for(const u of[...foes])if(gap(u,h.p)<k.r)strike(u,k.hit*P*G.sk[1],h.p,'slam');if(save.sk[1]>2)for(let i=0;i<5;i++)fires.add(h.p.x+Math.cos(i*1.26)*2,h.p.z+Math.sin(i*1.26)*2,1.1,3.5,true);if(save.sk[1]>4){const x=h.p.x,z=h.p.z;later.push({t:.45,f(){shock(x,z,k.r+2.6,.6,0xffc46a);F.dome(x,z,k.r+1.6,.5,GOLD);F.erupt(x,z,k.r+.6,F.level?8:5,0,1);F.dust(x,z,12,2.4,5);F.warp(x,z,6.5,.5,.028);buzz(30);shake=Math.max(shake,.4);snd('slam',{x,z},.7,1.15);for(const u of[...foes])if(gap(u,{x,z})<k.r+1.4)strike(u,k.hit*.6*P*G.sk[1],V(x,0,z),'slam')}})}breakNear(h.p,k.r,8);glare(h.p.x,.6,h.p.z,0xff7a2a,50);spray(V(h.p.x,.2,h.p.z),18,undefined,7,[0x54473b,0x7a6a55,0xffa050]);shake=Math.max(shake,.6);stop=.07;snd('slam')}if(t>.92)h.act=null}
 if(a.n==='cyclone'){let v=keyDir(),n=null,d=9;if(input.down&&input.kind==='drag'){const g=toGround(input.x,input.y);if(g&&dist(g,h.p)>.3)v=V(g.x-h.p.x,0,g.z-h.p.z).normalize()}if(!v){for(const u of foes){const e=gap(u,h.p);if(e<d&&u.rise<=0){d=e;n=u}}if(n&&d>.9)v=V(n.pos.x-h.p.x,0,n.pos.z-h.p.z).normalize()}
  if(v){h.p.x+=v.x*4.6*dt;h.p.z+=v.z*4.6*dt}for(const u of foes){const e=gap(u,h.p);if(e<5&&e>1.1&&!u.air&&!u.boss){u.pos.x+=(h.p.x-u.pos.x)/e*3.2*dt;u.pos.z+=(h.p.z-u.pos.z)/e*3.2*dt}}
  const T2=k.time+(save.sk[2]>2?.8:0);if(save.sk[2]>4)for(const s of souls){const e=dist(s.o.position,h.p);if(e<7&&e>.3){s.o.position.x+=(h.p.x-s.o.position.x)/e*9*dt;s.o.position.z+=(h.p.z-s.o.position.z)/e*9*dt}}a.f-=dt;if(a.f<=0&&t<T2){a.f=.21;let any=0;for(const u of[...foes])if(gap(u,h.p)<k.r&&strike(u,k.hit*P*G.sk[2],h.p,'cyclone'))any=1;if(any)ring();breakNear(h.p,2.2,7)}if(t<T2)show.storm(dt,t,T2);
  if(at(T2)){for(const u of[...foes])if(gap(u,h.p)<k.r+.4)strike(u,15*P,h.p,'swing');show.burst(k.r);a.snd?.stop?.(.2);snd('stormend');shake=Math.max(shake,.35);h.act=null}}
 if(a.n==='toll'){if(at(.05))glare(h.p.x,3,h.p.z,0xff8a3a,30);if(t<.8)show.tollRise(dt,t);if(at(.92)){for(const u of[...foes])if(gap(u,h.p)<k.r)strike(u,k.hit*P*G.sk[3],h.p,'toll');if(save.sk[3]>2)h.hp=Math.min(maxHp(),h.hp+30);if(save.sk[3]>4)S.fury=35;breakNear(h.p,k.r*.8,9);show.toll(k.r);glare(h.p.x,2,h.p.z,0xffa050,160);spray(V(h.p.x,.3,h.p.z),40,undefined,11,[0xff7a2a,0xffc46a,0xffe9b0]);shake=.95;stop=.12;snd('toll',null,1.1);snd('maren-e',null,1,.9)}if(t>1.5)h.act=null}
 return!!h.act}
function shotsStep(dt){for(const q of[...shots]){q.t+=dt;q.p.x+=Math.sin(q.a)*17*dt;q.p.z+=Math.cos(q.a)*17*dt;for(const u of[...foes])if(!q.hit.has(u)&&u.rise<=0){const dx=u.pos.x-q.p.x,dz=u.pos.z-q.p.z,f=dx*Math.sin(q.a)+dz*Math.cos(q.a),w=Math.abs(dx*Math.cos(q.a)-dz*Math.sin(q.a));if(Math.abs(f)<1+(u.rad||0)&&w<2.1+(u.rad||0)){q.hit.add(u);if(strike(u,SKILLS[0].hit*G.sk[0]*power(),V(q.p.x-Math.sin(q.a)*2,0,q.p.z-Math.cos(q.a)*2),'crescent'))ring()}}
  for(const p of[...props])if(Math.hypot(p.p.x-q.p.x,p.p.z-q.p.z)<1.7)smash(p,q.a,7);show.flying(q,dt);
  if(q.t>q.far){q.m.visible=false;shots.splice(shots.indexOf(q),1)}}}
function nearSoul(){let b=null,d=7;for(const s of souls){const e=dist(s.o.position,hero.p);if(e<d){d=e;b=s}}return b}
function raise(){if(mode!=='play')return;const s=nearSoul();if(!s)return pop(hero.p,'No soul nearby');if(allies.length>=G.max)return pop(hero.p,'No more allies can follow');if(hero.grave>=100)return pop(hero.p,'Grave is full');
 scene.remove(s.o);souls.splice(souls.indexOf(s),1);const u=makeUnit(s.k,s.o.position.x,s.o.position.z,true);u.dir=hero.dir;if(s.el){u.hp*=1.9;u.f={...u.f,dmg:u.f.dmg*1.5};u.o.scale.multiplyScalar(1.18)}allies.push(u);S.crowd=Math.max(S.crowd,allies.length);hero.ringT=.5;hero.grave=Math.min(100,hero.grave+G.grave);u.debt=G.grave;hero.hp=Math.min(hero.hp,maxHp());S.raised++;S.did.raise=1;snd('raise');later.push({t:.5,f(){if(u.hp>0)cry(u,'n',1.4)}});{const x=u.pos.x,z=u.pos.z;F.sigil(x,z,1.5,1.3,SOUL);F.pillar(x,z,.7,4.5,.7,SOUL);F.orbit(x,.1,z,14,1.1,{rise:3,spin:7,close:.4,life:.9,size:.17,wait:.25});F.home(hero.p.x,1.2,hero.p.z,x,.8,z,6,SOUL);F.wave(hero.p.x,hero.p.z,2,.45,SOUL);F.wave(x,z,2.2,.5,SOUL,.1);buzz(14)}}
function rest(){if(mode!=='play'||!allies.length)return;const n=allies.reduce((t,a)=>t+a.debt,0);for(const a of allies){F.pillar(a.pos.x,a.pos.z,.6,5.5,.8,SOUL);F.orbit(a.pos.x,.3,a.pos.z,9,.7,{rise:4,spin:4,close:.4,life:1.2,size:.18});F.wave(a.pos.x,a.pos.z,1.8,.5,SOUL);scene.remove(a.warn);putBack(a.b)}allies=[];hero.grave=Math.max(0,hero.grave-n);S.did.rest=1;pop(hero.p,`Grave −${n}`);snd('rest')}

// supplies on the belt: up to three of each in one raid
function use(i){const k=save.belt[i];if(mode!=='play'||!k||S.down)return;const n=Math.min(save.sup[k],CARRY-(S.used[k]||0));if(n<=0)return pop(hero.p,save.sup[k]?'Three per raid':'None left');
 if(k==='tonic'){if(hero.hp>=maxHp())return pop(hero.p,'Already healthy');hero.hp=Math.min(maxHp(),hero.hp+45);spray(V(hero.p.x,1.2,hero.p.z),14,undefined,2,[0x9dff70,0xd8ffc0]);snd('drink')}
 if(k==='brandy'){if(S.fury>=RULES.fury)return pop(hero.p,'Fury is full');S.fury=Math.min(RULES.fury,S.fury+50);glare(hero.p.x,1.4,hero.p.z,0xff7a2a,40);snd('brandy')}
 if(k==='salt'){if(!hero.grave)return pop(hero.p,'No Grave to lower');hero.grave=Math.max(0,hero.grave-40);for(const a of allies)a.debt=0;spray(V(hero.p.x,1.2,hero.p.z),16,undefined,3,[0xffffff,0xd8e4ec]);snd('salt')}
 if(k==='jar'){let t=null,b=-1;for(const u of foes){const d=gap(u,hero.p);if(d>10)continue;const v=foes.reduce((n,o)=>n+(dist(o.pos,u.pos)<2.4?1:0),0)+(u.boss?6:0);if(v>b){b=v;t=u}}const x=t?t.pos.x:hero.p.x+Math.sin(hero.dir)*4,z=t?t.pos.z:hero.p.z+Math.cos(hero.dir)*4;const m=jarM.clone();scene.add(m);lobs.push({m,u:hero,x0:hero.p.x,z0:hero.p.z,x,z,t:0,d:.5,dmg:40*G.dmg/10,mine:true});snd('throw')}
 save.sup[k]--;S.used[k]=(S.used[k]||0)+1;keep();hudT=0}
const belt=[$('b0'),$('b1')];belt.forEach((b,i)=>{b.addEventListener('pointerdown',e=>{e.preventDefault();use(i)});b.addEventListener('contextmenu',e=>e.preventDefault())});

// ---------- input ----------
const ray=new THREE.Raycaster(),ground=new THREE.Plane(V(0,1,0),0);
function toGround(x,y){ray.setFromCamera(new THREE.Vector2(x/view.W*2-1,1-y/view.H*2),cam);const v=V();return ray.ray.intersectPlane(ground,v)?v:null}
const cv=$('c');
cv.addEventListener('pointerdown',e=>{if(input.down||mode!=='play'||e.button>0)return;try{cv.setPointerCapture(e.pointerId)}catch{}const [x,y]=view.at(e.clientX,e.clientY);Object.assign(input,{down:true,id:e.pointerId,sx:x,sy:y,x,y,t:performance.now(),kind:''})});
cv.addEventListener('pointermove',e=>{if(e.pointerId===input.id)[input.x,input.y]=view.at(e.clientX,e.clientY)});
cv.addEventListener('pointerup',e=>{if(e.pointerId!==input.id||!input.down)return;input.down=false;const [ex,ey]=view.at(e.clientX,e.clientY),dx=ex-input.sx,dy=ey-input.sy,L=Math.hypot(dx,dy),T=performance.now()-input.t;
 if(input.kind==='drag'){hero.to=null;return}
 if(input.kind==='hold'){hero.charge>=RULES.charge?swing():hero.charge=0;return}
 if(L>34){dash(Math.atan2(dx,dy));return}
 const g=toGround(ex,ey);if(!g)return;let f=null,b=1.5;for(const u of foes){const d=gap(u,g);if(d<b){b=d;f=u}}hero.foe=f;hero.to=g;mark.position.set(g.x,.05,g.z)});
cv.addEventListener('pointercancel',e=>{if(e.pointerId===input.id){input.down=false;hero.charge=0;hero.to=null}});
cv.addEventListener('contextmenu',e=>e.preventDefault());
addEventListener('keydown',e=>{if(e.repeat||mode!=='play')return;const k=e.key.toLowerCase();if(k==='escape')return pause();if(e.target.closest?.('button')&&k===' ')e.target.blur();keys[k]=1;if(k===' '){e.preventDefault();const v=keyDir();dash(v?Math.atan2(v.x,v.z):hero.dir)}if(k==='e')raise();if(k==='q')rest();if('1234'.includes(k))skill(+k-1);if(k==='5'||k==='6')use(+k-5)});
addEventListener('keyup',e=>{const k=e.key.toLowerCase();if(k==='j'&&keys.j&&mode==='play')hero.charge>=RULES.charge?swing():hero.charge=0;delete keys[k]});
function keyDir(){const x=(keys.d||keys.arrowright?1:0)-(keys.a||keys.arrowleft?1:0),z=(keys.s||keys.arrowdown?1:0)-(keys.w||keys.arrowup?1:0);return x||z?V(x,0,z).normalize():null}
let bellT=0,bellHeld=false;const bell=$('bell');
bell.addEventListener('pointerdown',e=>{e.preventDefault();bellHeld=false;clearTimeout(bellT);bellT=setTimeout(()=>{bellHeld=true;rest()},500)});
bell.addEventListener('pointerup',()=>{clearTimeout(bellT);if(!bellHeld)raise();bellHeld=true});
for(const n of['pointerleave','pointercancel'])bell.addEventListener(n,()=>{clearTimeout(bellT);bellHeld=true});
bell.addEventListener('contextmenu',e=>e.preventDefault());
const skB=[...document.querySelectorAll('.sk')];skB.forEach((b,i)=>{b.addEventListener('pointerdown',e=>{e.preventDefault();skill(i)});b.addEventListener('contextmenu',e=>e.preventDefault())});

// ---------- update ----------
// walk around walls: when the way is not clear, head for the farthest corner of the route that Maren can see
function steer(t,dt){if(land.sight(hero.p.x,hero.p.z,t.x,t.z,.4)){hero.way=null;return t}hero.rt=(hero.rt||0)-dt;if(hero.rt<=0||!hero.way){hero.rt=.18;hero.way=null;const p=land.path(t.x,t.z);if(p)for(const q of p)if(land.sight(hero.p.x,hero.p.z,q[0],q[1],.4)&&Math.hypot(q[0]-hero.p.x,q[1]-hero.p.z)>.5){hero.way={x:q[0],z:q[1]};break}if(p&&!hero.way){const q=p[Math.max(0,p.length-3)];hero.way={x:q[0],z:q[1]}}}return hero.way||t}
function moveHero(dt){const ox=hero.p.x,oz=hero.p.z;if(hero.root>0){hero.root-=dt}netM.visible=hero.root>0;netM.position.set(ox,.2,oz);if(hero.pull){const p=hero.pull;p.t-=dt;const d=gap(p.u,hero.p);if(p.t<=0||d<1.3||hero.dashT>0)hero.pull=null;else{const a=ang(hero.p,p.u.pos);hero.p.x+=Math.sin(a)*19*dt;hero.p.z+=Math.cos(a)*19*dt}}
 hero.dashCd=Math.max(0,hero.dashCd-dt);hero.atk-=dt;hero.swingT=Math.max(0,hero.swingT-dt);hero.spin=Math.max(0,hero.spin-dt);hero.moving=false;hero.since+=dt;hero.flinch-=dt;hero.ringT-=dt;for(let i=0;i<4;i++)hero.cds[i]=Math.max(0,hero.cds[i]-dt);S.comboT-=dt;if(S.comboT<=0)S.combo=0;
 if(input.down){const L=Math.hypot(input.x-input.sx,input.y-input.sy),T=performance.now()-input.t;
  if(!input.kind&&T>230){input.kind=L>14?'drag':'hold'}
  if(input.kind==='hold'&&L>30&&hero.charge<RULES.charge)input.kind='drag';
  if(input.kind==='drag'){hero.charge=0;hero.foe=null;hero.to=toGround(input.x,input.y);S.did.move=1}}
 if(hero.act)act(dt);const busy=!!hero.act;
 const charging=!busy&&((input.down&&input.kind==='hold')||keys.j);
 if(!charging&&hero.sig)show.uncharge();if(!charging&&hero.csnd){hero.csnd.stop?.(.1);hero.csnd=null}if(charging){const was=hero.charge;if(!hero.csnd&&was<RULES.charge)hero.csnd=A.play('charge',{r:1/RULES.charge,j:0})||null;show.charging(was<RULES.charge&&was+dt>=RULES.charge);hero.charge=Math.min(RULES.charge,hero.charge+dt);hero.to=hero.foe=null;if(was<RULES.charge&&hero.charge>=RULES.charge)snd('ready')}
 if(busy);else if(hero.dashT>0){hero.dashT-=dt;for(const p of[...props])if(Math.hypot(p.p.x-hero.p.x,p.p.z-hero.p.z)<1.1)smash(p,hero.dashA,8);hero.p.x+=Math.sin(hero.dashA)*RULES.dashSpeed*dt;hero.p.z+=Math.cos(hero.dashA)*RULES.dashSpeed*dt;
  for(const u of[...foes])if(!hero.dashHit.has(u)&&gap(u,hero.p)<1.35){hero.dashHit.add(u);const from=V(hero.p.x-Math.sin(hero.dashA)*2,0,hero.p.z-Math.cos(hero.dashA)*2);if(strike(u,RULES.dash*power(),from,'dash'))ring()}
  show.dashing(dt);if(G.perk.has('trail')&&(hero.trail=(hero.trail||0)+dt)>.045){hero.trail=0;fires.add(hero.p.x,hero.p.z,.9,2.4,true)}}
 else if(!charging){let v=keyDir();if(v){hero.to=hero.foe=null;S.did.move=1}
  if(hero.foe&&hero.foe.hp<=0)hero.foe=null;
  if(!v&&hero.foe){if(gap(hero.foe,hero.p)>1.7+G.reach*.6){const q=steer(hero.foe.pos,dt);v=V(q.x-hero.p.x,0,q.z-hero.p.z).normalize()};hero.to=null;S.did.move=1}
  else if(!v&&hero.to){if(dist(hero.to,hero.p)>.25){const q=steer(hero.to,dt);v=V(q.x-hero.p.x,0,q.z-hero.p.z).normalize()}else if(!input.down)hero.to=null;S.did.move=1}
  if(v&&hero.root>0){hero.dir+=angDiff(Math.atan2(v.x,v.z),hero.dir)*Math.min(1,dt*10);v=null}
  if(v){hero.moving=true;hero.p.x+=v.x*RULES.speed*G.speed*dt;hero.p.z+=v.z*RULES.speed*G.speed*dt;if(hero.swingT<=0)hero.dir+=angDiff(Math.atan2(v.x,v.z),hero.dir)*Math.min(1,dt*16)}
  if(hero.atk<=0){let n=null,d=RULES.reach+G.reach;for(const u of foes){const e=gap(u,hero.p);if(e<d&&u.rise<=.2&&u.see!==false){d=e;n=u}}
   if(hero.foe&&gap(hero.foe,hero.p)<RULES.reach+G.reach)n=hero.foe;const jar=!n&&props.find(p=>(p.urn?hero.to&&dist(hero.to,p.p)<1&&Math.hypot(p.p.x-hero.p.x,p.p.z-hero.p.z)<1.5:p.kind!=='grave'&&Math.hypot(p.p.x-hero.p.x,p.p.z-hero.p.z)<1.15&&(v||hero.to)));
   if(n||jar){hero.step=hero.since<1.1?(hero.step+1)%4:0;hero.since=0;const c0=COMBO[hero.step],c={...c0,r:c0.r+G.reach};hero.dir=ang(hero.p,n?n.pos:jar.p);hero.atk=c.cd/G.rate;hero.swingT=c.t/G.rate;hero.side=hero.step%2?1:-1;hero.newSwing=true;show.combo(c);let any=false;
    for(const u of[...foes])if(gap(u,hero.p)<c.r&&Math.abs(angDiff(ang(hero.p,u.pos),hero.dir))<c.arc)any=strike(u,G.dmg*c.m*power(),hero.p,c.k)||any;
    for(const p of[...props])if((p.kind!=='grave'||c.k==='cleave')&&Math.hypot(p.p.x-hero.p.x,p.p.z-hero.p.z)<c.r-.3&&Math.abs(angDiff(ang(hero.p,p.p),hero.dir))<c.arc){smash(p,hero.dir,6);any=true}
    if(c.k==='cleave'&&G.perk.has('quake')){shock(hero.p.x,hero.p.z,3.8,.45);crack(hero.p.x,hero.p.z,.8);breakNear(hero.p,3.2);snd('slam',null,.55,1.2);for(const u of[...foes])if(gap(u,hero.p)<3.6)strike(u,G.dmg*.8*power(),hero.p,'slam')}
    if(c.k==='cleave'){shake=Math.max(shake,.26);spray(V(hero.p.x+Math.sin(hero.dir)*1.7,.1,hero.p.z+Math.cos(hero.dir)*1.7),6,undefined,3,[0x54473b,0x7a6a55])}any?ring():0;snd('sw-'+wsOf()[0],null,any?.75:1,c.k==='cleave'?.82:c.k==='thrust'?1.18:1);if(c.k==='cleave'&&Math.random()<.45)snd('maren-e',null,.55)}}}
 for(const p of props){const dx=hero.p.x-p.p.x,dz=hero.p.z-p.p.z,d=Math.hypot(dx,dz)||.01,m=p.r+.32;if(d<m&&hero.y<.6){hero.p.x+=dx/d*(m-d);hero.p.z+=dz/d*(m-d)}}
 if(hero.act?.n!=='leap'||hero.act.t>.56)land.slide(hero.p,ox,oz,.36);const mv=Math.hypot(hero.p.x-ox,hero.p.z-oz);if(mv>.02&&hero.y<.5)for(const f of fallen)if(f.t>.35)f.rd.shove(hero.p.x,hero.p.z,.5,(hero.p.x-ox)*.35,(hero.p.z-oz)*.35,.01)}
function ring(){S.combo++;S.best=Math.max(S.best,S.combo);S.comboT=1.4;snd('note',null,.55,Math.pow(2,(PENT[Math.min(S.combo-1,PENT.length-1)]-5)/12),{j:0,gap:.02});shake=Math.max(shake,.08);stop=Math.max(stop,.018)}
function units(dt){const winding=foes.filter(u=>u.st==='windup'&&u.target===hero).length;let tokens=winding;const all=[...foes,...allies];
 for(const u of all){if(u.hp<=0)continue;if(u.burn>0){u.burn-=dt;u.bt=(u.bt||0)-dt;if(u.bt<=0){u.bt=.4;spray(V(u.pos.x,1.2,u.pos.z),2,undefined,1.4,[0xff7a2a,0xffc46a]);strike(u,2.4*(G.perk.has('burn')?1.5:1),u.pos,'burn');if(u.hp<=0)continue}}
  u.px=u.pos.x;u.pz=u.pos.z;if(u.boss){bossStep(u,dt);continue}if(u.el&&!u.idle)champStep(u,dt);
  u.flash-=dt;u.stun-=dt;u.open-=dt;u.cd-=dt;u.think-=dt;u.fl-=dt;u.pos.addScaledVector(u.kv,dt);u.kv.multiplyScalar(Math.exp(-(u.air?.6:7)*dt));
  if(u.air){u.vy-=RULES.gravity*dt;u.y+=u.vy*dt;u.dir+=(u.spun||0)*dt*.4;const sp=Math.hypot(u.kv.x,u.kv.z);
   if(sp>3&&u.y<1.5){for(const o of[...foes])if(o!==u&&!o.air&&o.hp>0&&o.rise<=0&&dist(o.pos,u.pos)<.95){u.kv.multiplyScalar(.55);if(strike(o,8,u.pos,'body')&&o.hp>0){o.stun=Math.max(o.stun,.5);if(sp>5.5)launch(o,ang(u.pos,o.pos),sp*.5,3)}pop(o.pos,'Crash')}
    for(const p of[...props])if(Math.hypot(p.p.x-u.pos.x,p.p.z-u.pos.z)<p.r+.45&&u.y<p.h){smash(p,Math.atan2(u.kv.x,u.kv.z),5);u.kv.multiplyScalar(.4);if(!p.urn)strike(u,10,p.p,'body')}}
   if(u.hp>0&&u.y<=0&&u.vy<0){u.y=0;spray(V(u.pos.x,.05,u.pos.z),5,undefined,2.5,[0x54473b,0x7a6a55]);snd('body',u.pos);if(!u.hop&&u.vy<-4){u.hop=true;u.vy*=-.32;u.kv.multiplyScalar(.6)}else{u.air=false;u.vy=0;u.lie=rnd(.5,.9)}}
   u.moving=false;continue}
  if(u.lie>0){u.lie-=dt;u.moving=false;if(u.lie<=0)u.up=.62;continue}if(u.up>0){u.up-=dt;u.moving=false;continue}
  if(u.rise>0){u.rise-=dt;continue}
  if(u.idle){u.moving=false;if((u.wk=(u.wk||0)-dt)<=0){u.wk=.2;const h=dist(hero.p,u.pos);if(h<(u.idle===2?4.4:8.8)&&land.sight(u.pos.x,u.pos.z,hero.p.x,hero.p.z,.15)||h<14&&allies.some(a=>dist(a.pos,u.pos)<3))wake(u)}if(u.idle)continue}
  if(u.think<=0||!u.target||u.target.hp<=0){u.think=rnd(.3,.6);let best=null,bd=1e9;const list=u.ally?foes:[hero,...allies];
   for(const t of list){if(t.hp<=0)continue;const p=t===hero?hero.p:t.pos;let d=dist(p,u.pos);if(u.ally?t.idle===2||d>10||dist(p,hero.p)>13||!land.sight(u.pos.x,u.pos.z,p.x,p.z,.2):t!==hero&&(d>8||!land.sight(u.pos.x,u.pos.z,p.x,p.z,.2)))continue;if(t!==hero&&t.ally&&t.k==='drowned')d*=.6;if(d<bd){bd=d;best=t}}u.target=best;const p=best&&best!==hero?best.pos:hero.p;u.see=land.sight(u.pos.x,u.pos.z,p.x,p.z,.25)}
  if(u.ally&&dist(u.pos,hero.p)>15&&hero.y<.1){const[x,z]=land.spot(hero.p.x,hero.p.z,1.2,3,.5);u.pos.set(x,0,z);F.pillar(x,z,.5,4,.5,SOUL);u.think=0;continue}
  const guard=u.ally&&u.k==='reedback',tp=u.target?(u.target===hero?hero.p:u.target.pos):null;
  let goal=tp,range=1.45;if(u.ally&&(!tp||(guard&&gap(u,hero.p)>2.4&&!(tp&&dist(tp,u.pos)<1.5)))){goal=hero.p;range=1.7}
  if(!goal||u.stun>0){if(u.stun>0){if(u.st==='windup')u.st='walk';if(u.spw){u.spw=0;unwarn(u)}u.go=u.spew=0}u.moving=false;continue}
  let want=ang(u.pos,goal);if(!u.see){const t=land.toward(u.pos.x,u.pos.z);if(t)want=Math.atan2(t[0],t[1])}const d=u.see?dist(goal,u.pos)-(goal===tp&&u.target?.rad||0):9,df=angDiff(want,u.dir),turn=(u.ally?7:u.see?u.f.turn:Math.max(5,u.f.turn))*dt,held=u.spw||u.go>0||u.rec>0||u.spew>0;if(!held)u.dir+=clamp(df,-turn,turn);u.moving=false;if(!u.see&&goal===tp)range=.1;
  if(u.f.sp&&special(u,dt,tp,d,df,winding))continue;
  if(u.k==='wick'){ // keeps its distance and throws burning oil
   if(u.st==='windup'){u.t-=dt;if(u.t<=0){u.st='walk';u.cd=rnd(2.2,3.6);u.lunge=.42;snd('throw',u.pos);if(tp)lob(u,tp.x+rnd(-.5,.5),tp.z+rnd(-.5,.5),u.ally?u.f.dmg*1.6:u.f.dmg,.95,u.ally)}}
   else if(goal===tp&&d<8.5&&d>2.6&&u.cd<=0&&Math.abs(df)<.5){u.st='windup';cry(u,'a');u.alt=false;u.t=u.wt=u.ally?.5:u.f.windup}
   else{const go=d>7.5||goal!==tp&&d>range?1:d<4.2&&goal===tp?-.8:0;if(go){const s=u.f.speed*dt*go*(u.ally?1.5:1);u.pos.x+=Math.sin(u.dir)*s;u.pos.z+=Math.cos(u.dir)*s;u.moving=true}}continue}
  if(u.st==='windup'){u.t-=dt;if(u.t<=0){u.st='walk';u.cd=u.f.quick?rnd(.3,.8):rnd(.9,1.5);u.lunge=.42;if(tp&&dist(tp,u.pos)-(u.target?.rad||0)<2&&Math.abs(angDiff(ang(u.pos,tp),u.dir))<1.1)u.target===hero?hurt(u,u.f.dmg):strike(u.target,u.ally?u.f.dmg*RULES.allyHit*G.ally:u.f.dmg,u.pos,'ally')}}
  else if(d<range+.1&&goal===tp){if(u.cd<=0&&Math.abs(df)<.6&&(u.ally||u.target!==hero||tokens<RULES.attackers)){u.st='windup';if(Math.random()<.75)cry(u,'a');u.alt=Math.random()<.4;u.t=u.wt=u.ally?.3:u.f.windup;if(u.target===hero)tokens++}}
  else if(d>range){const s=(u.ally?3.4:u.f.speed)*dt;u.pos.x+=Math.sin(u.dir)*s;u.pos.z+=Math.cos(u.dir)*s;u.moving=true}}
 for(let i=0;i<all.length;i++){const a=all[i];if(a.hp<=0)continue;if(a.boss){for(const p of[...props])if(gap(a,p.p)<p.r+.1)smash(p,a.dir,5)}else if(!a.air)for(const p of props){const dx=a.pos.x-p.p.x,dz=a.pos.z-p.p.z,d=Math.hypot(dx,dz)||.01,m=p.r+.34;if(d<m){const k=(m-d)/d,s=(dz*Math.sin(a.dir)-dx*Math.cos(a.dir))>0?1:-1;a.pos.x+=dx*k-s*dz/d*dt*1.2;a.pos.z+=dz*k+s*dx/d*dt*1.2}}
  for(let j=i+1;j<all.length;j++){const b=all[j];if(a.air||b.air)continue;const dx=b.pos.x-a.pos.x,dz=b.pos.z-a.pos.z,d=Math.hypot(dx,dz)||.01,m=(a.rad||.475)+(b.rad||.475);if(d<m){const k=(m-d)/d,wa=a.boss&&!b.boss?0:b.boss&&!a.boss?1:.5;a.pos.x-=dx*k*wa;a.pos.z-=dz*k*wa;b.pos.x+=dx*k*(1-wa);b.pos.z+=dz*k*(1-wa)}}
  if(hero.dashT<=0&&!a.air&&hero.y<.6){const dx=a.pos.x-hero.p.x,dz=a.pos.z-hero.p.z,d=Math.hypot(dx,dz)||.01;const m=.475+(a.rad||.475);if(d<m){const k=(m-d)/d;if(a.boss){hero.p.x-=dx*k;hero.p.z-=dz*k}else{a.pos.x+=dx*k;a.pos.z+=dz*k}}}
  if(a.idle&&!a.kv.lengthSq())continue;
  // thrown off the edge: water and fire keep what they catch
  if(a.air&&!a.boss&&!a.ally&&wet()&&land.solid(a.pos.x,a.pos.z)<.5){if(land.solid(a.pos.x,a.pos.z)<-.7){const x=a.pos.x,z=a.pos.z,w=arena.name==='works';a.wet=[a.px,a.pz];pop(a.pos,w?'Burned up':'Overboard');spray(V(x,.2,z),18,undefined,6,w?[0xff7a2a,0xffc46a]:[0xbfe6f4,0x7fb0c8]);F.wave(x,z,2.4,.5,w?MOLTEN:[0xffffff,0x9fd8f0,0x3a7a9a]);snd(w?'sizzle':'splash',{x,z});S.over=(S.over||0)+1;strike(a,9999,hero.p,'body')}continue}
  a.wall=land.slide(a.pos,a.px,a.pz,a.boss?a.rad*.8:.4)}}
// ----- special attacks: each kind of enemy has its own -----
function reach(u,test,dmg){let hit=false;if(u.ally){for(const o of[...foes])if(o.rise<=0&&test(o.pos)){strike(o,dmg*RULES.allyHit*G.ally*.8,u.pos,'ally');hit=true}}else{if(hero.y<1&&test(hero.p)){hurt(u,dmg);hit=true}for(const a of[...allies])if(test(a.pos)){strike(a,dmg,u.pos,'ally');hit=true}}return hit}
function special(u,dt,tp,d,df,winding){const q=u.f.sp,p=u.pos,fx=Math.sin(u.dir),fz=Math.cos(u.dir);
 if(u.rec>0){u.rec-=dt;return true}
 if(u.go>0){u.go-=dt;const v=(q.L-1.3)/q.dash*dt;p.x+=fx*v;p.z+=fz*v;if(q.hop)u.y=Math.max(0,Math.sin((1-u.go/q.dash)*Math.PI)*q.hop);if(Math.random()<.5)F.dust(p.x,p.z,1.2,.3,1);
  if(!u.did&&reach(u,o=>Math.hypot(o.x-p.x,o.z-p.z)<1,u.f.dmg)){u.did=true;if(q.push&&!u.ally&&hero.dashT<=0&&dist(hero.p,p)<1.6){hero.p.x+=fx*1.4;hero.p.z+=fz*1.4}}
  for(const o of[...props])if(q.push&&Math.hypot(o.p.x-p.x,o.p.z-p.z)<1.2)smash(o,u.dir,7);
  if(q.push&&u.wall&&u.go<q.dash*.8){u.go=0;u.stun=2;pop(p,'Dazed');shake=Math.max(shake,.3);snd('stone',p);F.dust(p.x+fx,p.z+fz,8,.5,3);u.cd=1}else if(u.go<=0){u.y=0;u.rec=q.rec}return true}
 if(u.spew>0){u.spew-=dt;const a=u.dir+rnd(-q.half,q.half)*.8,r=rnd(.9,q.r);F.embers(p.x+Math.sin(a)*r*.6,.8,p.z+Math.cos(a)*r*.6,2.2,.4,MOLTEN,{up:1,sp:3,life:.5,size:.3});F.sparks(p.x+fx*.7,1.1,p.z+fz*.7,3,u.dir,q.half,11,MOLTEN,{g:1,up:.6,size:.13});if((u.sk=(u.sk||0)-dt)<=0){u.sk=.24;reach(u,o=>inArc(u,o,q.r,q.half+.1),u.f.dmg*.4)}if(u.spew<=0)u.rec=q.rec;return true}
 if(u.spw){u.t-=dt;if(u.t<=0){u.st='walk';u.spw=0;u.cd=rnd(...q.cd);u.lunge=.42;fire1(u,q,tp,fx,fz)}return true}
 if(u.st==='windup')return false;
 if(tp&&u.see&&u.cd<=0&&d<q.at&&d>(q.min||0)&&Math.abs(df)<.4&&(u.ally||u.target!==hero||winding<RULES.attackers)){u.st='windup';u.spw=1;u.alt=!!q.alt;u.t=u.wt=q.w*(u.ally?.6:u.el?ELITES[u.el].windup:1);u.aim=[tp.x,tp.z];
  if(!u.ally){if(q.shape===2)warnAt(u,2,p.x+fx*q.L/2,p.z+fz*q.L/2,u.dir,q.W,q.L/2,u.t,q.L/2/q.W);if(q.shape===1)warnAt(u,1,p.x,p.z,u.dir,q.r,q.r,u.t,q.half);if(q.shape===0)warnAt(u,0,p.x+fx*(q.off||0),p.z+fz*(q.off||0),0,q.r,q.r,u.t)}if(q.act==='boom')snd('fuse',p);if(q.act!=='net'&&q.act!=='dash')cry(u,'a');else if(q.push)snd('hoof',p);return true}
 if(q.keep&&tp&&u.see){const go=d>q.keep[1]?1:d<q.keep[0]?-.8:0;if(go){const s=u.f.speed*dt*go*(u.ally?1.5:1);p.x+=fx*s;p.z+=fz*s;u.moving=true}return true}
 return false}
function fire1(u,q,tp,fx,fz){const p=u.pos,dmg=u.f.dmg;
 if(q.act==='dash'){u.go=q.dash;u.did=false;cry(u,'a');if(!q.push)snd('arcsw',p,.6,1.4)}
 if(q.act==='arc'){reach(u,o=>inArc(u,o,q.r,q.half),dmg);F.slash(p.x,1.1,p.z,u.dir,{r:q.r+.3,d:.4,pal:u.ally?SOUL:[0xffffff,0x9fc8d0,0x35606a],tilt:.1});F.dust(p.x+fx*1.6,p.z+fz*1.6,5,1);snd('arcsw',p);snd('chainl',p,.7)}
 if(q.act==='slam'){const x=p.x+fx*q.off,z=p.z+fz*q.off;reach(u,o=>Math.hypot(o.x-x,o.z-z)<q.r,dmg);shock(x,z,q.r+.6,.4,0xb89aff);crack(x,z,.6);F.dust(x,z,8,.8,3);spray(V(x,.2,z),10,undefined,5,[0x54473b,0x7a6a55]);shake=Math.max(shake,.28);snd('rock',{x,z},1,.85);breakNear(V(x,0,z),q.r)}
 if(q.act==='flame'){u.spew=1.1;u.sk=0;snd('flame',p)}
 if(q.act==='boom'){const x=p.x,z=p.z;if(u.ally){strike(u,9999,p,'ally');blast(x,z,false)}else{if(Math.hypot(hero.p.x-x,hero.p.z-z)<q.r&&hero.y<1)hurt(u,dmg*1.3);for(const a of[...allies])if(dist(a.pos,p)<q.r)strike(a,dmg*2,p,'ally');strike(u,9999,p,'blast')}}
 if(q.act==='net'||q.act==='rock'){if(tp)u.aim=[u.aim[0]*.4+tp.x*.6,u.aim[1]*.4+tp.z*.6];const[x,z]=near(u.aim[0]+rnd(-.3,.3),u.aim[1]+rnd(-.3,.3),p);lob(u,x,z,dmg*(u.ally?1.6:1),q.act==='net'?.75:.95,u.ally,q.act);snd('throw',p,1,q.act==='net'?1.1:.8);if(q.act==='net')cry(u,'a')}
 if(q.act==='dirge'){let s=null,b=8;if(!u.ally)for(const o of souls){const e=dist(o.o.position,p);if(e<b&&o.k!=='mourner'){b=e;s=o}}if(s&&foes.length<RULES.crowd){const x=s.o.position.x,z=s.o.position.z,P=[0xffffff,0xb48aff,0x5a2ac0];scene.remove(s.o);souls.splice(souls.indexOf(s),1);const n=spawn(s.k,x,z);n.hp*=.6;n.think=0;F.home(p.x,1.4,p.z,x,.8,z,6,P);F.pillar(x,z,.7,4.5,.7,P);F.sigil(x,z,1.5,1.1,P);pop({x,z},'Raised again');snd('raise',{x,z},.7,.8,{key:false})}else if(tp){const[x,z]=near(tp.x,tp.z,p);lob(u,x,z,dmg*(u.ally?1.6:1),1,u.ally,'orb')}}}
function soulsStep(dt){for(const s of[...souls]){s.t+=dt;s.o.position.y=.8+Math.sin(s.t*3)*.12;s.o.children[0].rotation.y+=dt*2;const left=G.life-s.t;s.o.visible=left>1.5||Math.sin(s.t*22)>-.3;
  if(s.t>.6&&dist(s.o.position,hero.p)<.95){hero.hp=Math.min(maxHp(),hero.hp+G.soul);S.absorbed++;S.did.absorb=1;snd('absorb');pop(hero.p,'+'+G.soul);F.home(s.o.position.x,s.o.position.y,s.o.position.z,hero.p.x,1.3,hero.p.z,5,SOUL,{life:.32,bow:.7});F.orbit(hero.p.x,.3,hero.p.z,5,.8,{rise:2.2,spin:8,life:.5,size:.12});s.t=99}
  if(s.t>=G.life){scene.remove(s.o);souls.splice(souls.indexOf(s),1)}}}
// ---------- bosses ----------
const VA={thatch:'stilt',ferryman:'causeway',hask:'crag',wickmother:'works',tithe:'reeds',crail:'chapel'};
function callBoss(){const D=BOSSES[area.boss],l=area.endless?.5+S.wave*.075:TIERS[tier].k;S.boss=D;S.units=[];const bx=land.lair[0],bz=land.lair[1]-(area.endless?6.5:4.5);for(let i=0;i<(D.pair?2:1);i++){const k=D.glb||D.k,u=makeUnit(k,bx+(D.pair?(i?2.4:-2.4):0),bz,false,{hp:D.hp*l,dmg:D.dmg*(area.endless?.75+S.wave*.04:1+(TIERS[tier].k-1)*.7),speed:D.speed,size:D.size,walk:D.glb?1.1:.8,windup:1,turn:3});u.o.scale.setScalar(D.size);u.boss=D;u.rad=D.rad;u.poise=0;u.phase=0;u.mv=null;u.cd=1+i*.9;u.n=i;u.inv=.6;u.rise=0;u.dir=ang(u.pos,hero.p);u.stun=0;if(D.tint){const m=toon({emissive:D.tint,emissiveIntensity:.55});u.skin=m}paint(u,u.skin||skinM);foes.push(u);S.units.push(u)}
 for(const p of[...props])if(Math.hypot(p.p.x-bx,p.p.z-bz)<3)smash(p);shock(bx,bz,6,.7);shake=.6;snd('phase',{x:bx,z:bz},.8,.9);A.music(area.boss==='crail'?'crail':'boss');A.voices(VA[area.boss])}
function inArc(u,p,r,half){const d=Math.hypot(p.x-u.pos.x,p.z-u.pos.z);return d<r&&(d<u.rad+.3||Math.abs(angDiff(ang(u.pos,p),u.dir))<half)}
function inLine(u,p,L,w){const dx=p.x-u.pos.x,dz=p.z-u.pos.z,f=dx*Math.sin(u.dir)+dz*Math.cos(u.dir),q=Math.abs(dx*Math.cos(u.dir)-dz*Math.sin(u.dir));return f>-.5&&f<L&&q<w+.35}
function bossHits(u,test,m=1){if(test(hero.p)&&hero.y<1)hurt(u,u.f.dmg*m);for(const a of[...allies])if(test(a.pos))strike(a,u.f.dmg*2*m,u.pos,'ally')}
const pal=u=>u.boss.pal||[0xff7a2a,0xffc46a,0xffe9b0];
function bossStep(u,dt){const D=u.boss;u.flash-=dt;u.inv-=dt;u.cd-=dt;u.moving=false;if(S.down)return;u.poise=Math.max(0,u.poise-dt*u.f.hp*.006);if(u.stun>0){u.stun-=dt;return}
 if(D.phases){const ph=u.hp<u.f.hp*.34?2:u.hp<u.f.hp*.68?1:0;if(ph>u.phase){u.phase=ph;u.mv={n:'roar',t:0,w:0,rec:1.9,a:0};u.inv=1.9;for(const q of teles)if(q.u===u)q.m.visible=false;hoop(u,u.pos.x,u.pos.z,8,.5,9);shake=.7;snd('phase',u.pos);if(ph===2||S.mid||!STORY[area.id]?.mid)later.push({t:.7,f(){bark(u,'phase',{force:true})}});if(ph===1&&STORY[area.id].mid&&!S.mid){S.mid=true;later.push({t:.9,f(){if(mode==='play')scene2(STORY[area.id].mid,u,()=>{mode='play'})}});return}}}
 const q=1-.14*u.phase,s=D.size/1.55;let m=u.mv;
 if(!m){const d=gap(u,hero.p),df=angDiff(ang(u.pos,hero.p),u.dir);u.dir+=clamp(df,-u.f.turn*dt,u.f.turn*dt);
  if(u.cd<=0&&Math.abs(df)<.5){for(let i=0;i<D.moves.length;i++){const n=D.moves[u.n++%D.moves.length],k=MOVES[n];if(d<3||k.far){if((n==='call'||n==='graves')&&foes.length>9)continue;m=u.mv={n,...k,t:0,w:k.w*q,x:hero.p.x,z:hero.p.z,done:false};break}}
   if(m){const x=u.pos.x,z=u.pos.z,fx=Math.sin(u.dir),fz=Math.cos(u.dir);m.d=u.dir;
    if(m.n==='slam'){const o=u.rad+1.5*s;m.cx=x+fx*o;m.cz=z+fz*o;warnAt(u,0,m.cx,m.cz,0,2.5*s,2.5*s,m.w)}
    if(m.n==='sweep')warnAt(u,1,x,z,u.dir,4.4*s,4.4*s,m.w,1.55);
    if(m.n==='charge'||m.n==='hook'){m.L=m.n==='hook'?9.5:Math.min(9,d+3.5);m.W=m.n==='hook'?.75:.8+u.rad*.4;warnAt(u,2,x+fx*m.L/2,z+fz*m.L/2,u.dir,m.W,m.L/2,m.w,m.L/2/m.W)}
    if(m.n==='graves'){m.at=[];for(let i=0;i<4+u.phase*2;i++){const a=rnd(TAU),r=i?rnd(2,5):0,p=V(hero.p.x+Math.cos(a)*r,0,hero.p.z+Math.sin(a)*r);if(land.d(p.x,p.z)<.7)[p.x,p.z]=near(p.x,p.z);m.at.push(p);warnAt(u,0,p.x,p.z,0,1.4,1.4,m.w)}}
    if(m.n==='rings'||m.n==='toll'||m.n==='firering')warnAt(u,0,x,z,0,u.rad+1.2,u.rad+1.2,m.w);snd('b-warn',u.pos,1,.7/Math.max(.35,m.w));if(!bark(u,m.n,{p:.6})&&!bark(u,'any',{p:.4}))cry(u,'a')}}
  if(!m){if(d>1.5){const v=u.f.speed*(1+.15*u.phase)*(d>7?1.5:1)*dt;u.pos.x+=Math.sin(u.dir)*v;u.pos.z+=Math.cos(u.dir)*v;u.moving=true}return}}
 const p0=m.t;m.t+=dt;if(m.n==='roar'){if(m.t>m.rec){u.mv=null;u.cd=.3}return}
 if(m.n==='charge'&&m.t>m.w&&m.t<m.w+.36){const v=(m.L-2)/.36*dt;u.pos.x+=Math.sin(m.d)*v;u.pos.z+=Math.cos(m.d)*v;if(!m.hit&&gap(u,hero.p)<.9){m.hit=true;hurt(u,u.f.dmg)}for(const a of[...allies])if(gap(a,u.pos)<u.rad+.8)strike(a,u.f.dmg*2,u.pos,'ally')}
 if(!m.done&&m.t>=m.w){m.done=true;const x=u.pos.x,z=u.pos.z;shake=Math.max(shake,.4);
  if(m.n==='slam'){bossHits(u,p=>Math.hypot(p.x-m.cx,p.z-m.cz)<2.5*s+.2);shock(m.cx,m.cz,2.9*s,.45,pal(u)[0]);crack(m.cx,m.cz,.8*s);spray(V(m.cx,.2,m.cz),18,undefined,6,[0x54473b,0x7a6a55,pal(u)[1]]);breakNear(V(m.cx,0,m.cz),2.4*s,7);snd('b-slam',{x:m.cx,z:m.cz});if(D.glb==='wickmother')for(let i=0;i<3;i++)fires.add(m.cx+rnd(-1.4,1.4),m.cz+rnd(-1.4,1.4),1.2,4);if(u.phase===2)hoop(u,m.cx,m.cz,u.f.dmg*.6,.1)}
  if(m.n==='sweep'){bossHits(u,p=>inArc(u,p,4.4*s,1.55));snd('b-sweep',u.pos);breakNear(V(x+Math.sin(u.dir)*2,0,z+Math.cos(u.dir)*2),2.2,7);F.slash(x,1.5,z,u.dir,{r:4.7*s,d:.42,pal:palOf(pal(u)[0]),tilt:.12});F.dust(x+Math.sin(u.dir)*2,z+Math.cos(u.dir)*2,6,1.4)}
  if(m.n==='hook'){snd('b-hook',u.pos);if(inLine(u,hero.p,m.L,m.W)&&hero.dashT<=0){hurt(u,u.f.dmg*.6);hero.act=null;hero.y=0;hero.to=hero.foe=null;hero.pull={u,t:.6};pop(hero.p,'Hooked');u.next='sweep'}for(const a of[...allies])if(inLine(u,a.pos,m.L,m.W))strike(a,u.f.dmg*2,u.pos,'ally')}
  if(m.n==='charge')snd('b-charge',u.pos);
  if(m.n==='rings'||m.n==='toll'){const n=m.n==='toll'?3+u.phase:3;for(let i=0;i<n;i++)hoop(u,x,z,u.f.dmg*.75,i*.62*q,7.5,pal(u)[0]);for(let i=0;i<n;i++)later.push({t:i*.62*q,f(){snd('b-ring',{x,z},1,1-i*.06);shake=Math.max(shake,.35);glare(x,2,z,pal(u)[0],50)}});if(m.n==='toll'){ghost.visible=true;S.bell={x,z,t:0}}}
  if(m.n==='lob')snd('b-lob',u.pos);if(m.n==='lob')for(let i=0;i<6;i++){const a=rnd(TAU),r=i?rnd(1.5,5):0;lob(u,...near(hero.p.x+Math.cos(a)*r,hero.p.z+Math.sin(a)*r),u.f.dmg*.7,.95+i*.1,false,D.lob||'')}
  if(m.n==='firering'){for(let i=0;i<12;i++){const a=i/12*TAU;fires.add(x+Math.cos(a)*4.6,z+Math.sin(a)*4.6,1.25,4.5)}hoop(u,x,z,u.f.dmg*.7);shock(x,z,6,.6,0xff7a2a);snd('b-fire',u.pos)}
  if(m.n==='graves')snd('b-graves',u.pos);if(m.n==='graves')for(const p of m.at){if(Math.hypot(hero.p.x-p.x,hero.p.z-p.z)<1.5)hurt(u,u.f.dmg*.7);spray(V(p.x,.2,p.z),12,undefined,5,[0x54473b,0x3a322b,0x7a6a55]);crack(p.x,p.z,.45);if(foes.length<14)spawn(area.endless?'drowned':mobOf(area.mob),p.x,p.z)}
  if(m.n==='call'){snd('b-call',u.pos);for(let i=0;i<4;i++)spawn(area.endless?'drowned':i?mobOf(area.mob):area.sp[0])}}
 if(m.t>m.w+m.rec){u.mv=null;u.cd=rnd(.45,1)*q;if(u.next){const i=D.moves.indexOf(u.next);if(i>=0)u.n=i;u.next=null;u.cd=0}}}
function poseBoss(u,dt){const g=!!u.boss.glb,m=u.mv,b=u.b,an=(k,i)=>g?k+i:(k==='wind'?'windup':'hit')+(i===2||i===4?'2':'');
 if(u.stun>0)play(b,'stagger',0,g?1:.6,.1);else if(m?.n==='roar')play(b,g?'roar':'rise',0,1.1,.1);else if(m){if(m.t<m.w)play(b,an('wind',m.a),0,(g?1:.8)/m.w,.1);else play(b,an('hit',m.a),0,g?1:.6,.04)}else if(u.moving)play(b,'walk',0,u.f.walk,.2);else play(b,'idle',0,1,.2);b.mx.update(dt)}


// bring a scene of dialogue on screen, with the camera on one character
let focus=null;function scene2(lines,who,done){mode='scene';input.down=false;hero.charge=0;for(const k in keys)delete keys[k];focus=who||hero;$('hud').hidden=true;UI.talk(lines,()=>{focus=null;$('hud').hidden=false;done()})}
const greet=()=>{const[a,b]=S.units,w=S;S.hail=1;later.push({t:1.5,f(){if(a.hp>0)bark(a,'enter',{force:true});S.hail=0}});if(b)later.push({t:3.5,f(){if(b.hp>0&&S===w)bark(b,'enter',{force:true})}})};
function meetBoss(){callBoss();if(area.endless){greet();return big(S.boss.name)}hero.hp=Math.min(maxHp(),hero.hp+20);hero.to=hero.foe=null;const go=()=>{mode='play';greet();big(S.boss.name)},k=area.id+'boss';if(save.seen[k])go();else{save.seen[k]=1;keep();scene2(STORY[area.id].boss,S.units[0],go)}}
function waves(dt){
 if(S.down){S.down+=dt;if(S.down>3.4){const u=S.fallen;S.down=99;if(mode==='play'){const l=STORY[area.id].post,seen=save.seen[area.id+'post'];if(seen)end(true);else{save.seen[area.id+'post']=1;keep();scene2(l,hero,()=>end(true))}}}return}
 if(S.queue.length){S.next-=dt;if(S.next<=0&&foes.length<RULES.crowd){const el=S.champ?.length&&S.queue.length<14?S.champ.pop():0;spawn(S.queue.pop(),undefined,undefined,el);S.next=S.wave>=3?.16:.28}return}
 if(!area.endless)return;if(foes.length)return;S.rest-=dt;if(S.rest>0)return;
 if(area.endless?S.wave&&S.wave%5===0&&S.did5!==S.wave:false){if(S.boss)return;S.did5=S.wave;hero.hp=Math.min(maxHp(),hero.hp+20);if(area.endless){const L=['thatch','ferryman','tithe','wickmother','crail'].filter(b=>!BOSSES[b].glb||T[BOSSES[b].glb]);area.boss=L[(S.wave/5-1)%L.length]}meetBoss();return}
 const w=S.wave++,W=[Math.min(26,7+w*2),Math.min(10,w>>1),w>2?Math.min(8,w-2):0],q=omen?.count||1;const mob=NIGHT.kinds||[],any=k=>mob.length&&Math.random()<.6?mob[Math.random()*mob.length|0]:k;let L=[...Array(Math.round(W[0]*q)).fill('drowned').map(any),...Array(Math.round(W[1]*q)).fill('reedback').map(any),...Array(Math.round(W[2]*q)).fill('wick').map(any)].sort(()=>Math.random()-.5);if(omen?.wick)L=L.map(k=>k==='drowned'&&Math.random()<omen.wick?'wick':k);S.queue=L;
 // champions arrive from the second wave on
 S.champ=[];if(area.endless?w>1&&w%2===0:w>0){const n=1+(w>>3);for(let i=0;i<n;i++)S.champ.push(Object.keys(ELITES)[Math.random()*4|0])}
 if(w&&G.breath){hero.hp=Math.min(maxHp(),hero.hp+G.breath)}if(w&&area.endless)hero.hp=Math.min(maxHp(),hero.hp+8);S.next=0;S.rest=2.2;if(S.wave>1)setProps(false);big('Wave '+S.wave);snd('wave')}
const debrisStep=dt=>{
 for(const d of[...debris]){d.l-=dt;const fl=floorAt(d.m.position.x,d.m.position.z)+.1;if(hero&&mode==='play'&&d.b>1&&d.m.position.y<.3&&dist(d.m.position,hero.p)<.55&&hero.moving){const a=ang(hero.p,d.m.position);d.v.set(Math.sin(a)*3,1.8,Math.cos(a)*3);d.b=1;d.r.set(rnd(-8,8),0,rnd(-8,8))}
  if(d.m.position.y>fl||d.v.y>0){d.v.y-=14*dt;d.m.position.addScaledVector(d.v,dt);d.m.rotation.x+=d.r.x*dt;d.m.rotation.z+=d.r.z*dt;if(!d.dry&&Math.random()<dt*22)spray(d.m.position,1,undefined,1);if(d.m.position.y<=fl){d.m.position.y=fl;if(!d.dry)stain(d.m.position.x,d.m.position.z,rnd(.25,.5));if(d.b++<3&&d.v.y<-1.2){d.v.y*=-.42;d.v.x*=.66;d.v.z*=.66;d.r.multiplyScalar(.6)}else d.v.set(0,0,0)}}
  if(d.l<.8)d.m.position.y-=dt*.6;if(d.l<=0){scene.remove(d.m);debris.splice(debris.indexOf(d),1)}}
 for(const f of[...fallen]){f.t+=dt;f.rd.update(dt,floorAt,props);if(gore&&!f.bled&&f.rd.hitGround){f.bled=true;stain(f.rd.at.x,f.rd.at.z,rnd(.7,1.1))}if(gore===2&&f.t<1.3&&Math.random()<dt*26)spray(f.rd.neck,1,undefined,1.4);if(f.t>5)f.b.o.position.y=-(f.t-5)*.5;if(f.t>6.2){putBack(f.b);fallen.splice(fallen.indexOf(f),1)}}
 bit.forEach((b,i)=>{if(b.l<=0){if(b.s){b.s=0;M.makeScale(0,0,0);bits.setMatrixAt(i,M)}return}b.l-=dt;b.v.y-=13*dt;b.p.addScaledVector(b.v,dt);if(b.p.y<.03){if(b.stain&&b.v.y<-3&&Math.random()<.18)stain(b.p.x,b.p.z,rnd(.1,.24));b.p.y=.03;b.v.set(0,0,0)}
  M.compose(b.p,Q.setFromEuler(E.set(b.l*9,b.l*5,0)),V(b.s,b.s,b.s));bits.setMatrixAt(i,M)});bits.instanceMatrix.needsUpdate=true;fx(dt)};

// ---------- draw ----------
let windV=0;function pose(dt,time){
 const h=hero;hb.o.position.set(h.p.x,h.y,h.p.z);hb.o.rotation.set(0,h.dir,0);inkW.value=mode==='title'?.0035:view.W<view.H?.012:.01;
 if(mode==='dead'){play(hb,'die',0);play(hb,'die',1)}else if(mode==='title'){play(hb,'pose',0);play(hb,'pose',1)}else if(mode==='armory'||mode==='scene'){play(hb,'idle',0,1,.2);play(hb,'idle',1,1,.2)}else if(mode==='over'){play(hb,'win',0,1,.3);play(hb,'win',1,1,.3)}
 else{const full=h.act?{crescent:'cast',leap:'leap',cyclone:'cyclone',toll:'ult'}[h.act.n]:h.dashT>0?'dash':h.spin>0?'spin':h.charge>0?'charge':null;
  if(full)for(const l of[0,1])play(hb,full,l,full==='spin'?1.25:1,.05,!!h.act&&!h.act.shown);
  else{const sl=h.swingT>0?COMBO[h.step].a:null,ground=h.moving?'run':sl||'idle';play(hb,ground,0,ground==='run'?1.15:1.3,.08,!!(sl&&!h.moving&&h.newSwing));play(hb,sl||(h.flinch>0?'flinch':h.ringT>0?'ring':h.moving?'run':'idle'),1,sl?1.35*G.rate:h.moving?1.15:1,sl?.03:.1,!!(sl&&h.newSwing));h.newSwing=false}if(h.act)h.act.shown=1}
 hb.mx.update(dt);cloth.update(dt,h.p,V(-Math.sin(h.dir),0,-Math.cos(h.dir)));h.flash-=dt;hb.mesh.material=h.flash>0?flashMat:skinM;
 let i=0;const sh=(x,z,s)=>{if(i<64){M.compose(V(x,.03,z),Q.identity(),V(s,1,s));shadows.setMatrixAt(i++,M)}};sh(h.p.x,h.p.z,1.5);
 for(const c of corpses){c.t+=dt;c.b.mx.update(dt);c.b.o.position.y=c.t>6?-(c.t-6)*.4:0;sh(c.u.pos.x,c.u.pos.z,2.6)}
 for(const u of[...foes,...allies]){{const v=mode!=='play'||Math.abs(u.pos.x-look.x)<18&&u.pos.z>look.z-21&&u.pos.z<look.z+9;u.o.visible=v;if(!v){u.warn.visible=false;if(u.aura)u.aura.visible=false;continue}if(u.aura)u.aura.visible=true}if(u.boss){u.o.position.set(u.pos.x,0,u.pos.z);u.o.rotation.set(0,u.dir,0);poseBoss(u,dt);paint(u,u.flash>0?flashMat:u.stun>0?openMat:u.skin||skinM);sh(u.pos.x,u.pos.z,2+u.rad*1.2);continue}
  const up=u.st==='windup';u.lunge=Math.max(0,(u.lunge||0)-dt);
  u.o.position.set(u.pos.x,u.rise>0?-.7*Math.max(0,u.rise-.35):u.y,u.pos.z);u.o.rotation.set(0,u.dir,0);
  if(u.air)play(u.b,'air',0,1,.05);else if(u.lie>0)play(u.b,'down',0,1,.06);else if(u.up>0)play(u.b,'getup',0,1.3,.05);else if(u.rise>0)play(u.b,'rise',0,1.15,0);else if(u.stun>0||(u.open>0&&!u.ally))play(u.b,'stagger',0,.8,.06);else if(u.idle===2)play(u.b,u.b.acts.dormant?'dormant':'idle',0,1,.1);else if(up)play(u.b,u.alt?'windup2':'windup',0,.8/(u.wt||.8),.08);else if(u.go>0)play(u.b,'hit',0,.42/u.f.sp.dash,.03);else if(u.spew>0)play(u.b,'hit',0,.4,.05);else if(u.rec>.35)play(u.b,'stagger',0,.8,.1);else if(u.lunge>0)play(u.b,u.alt?'hit2':'hit',0,1.1,.03);else if(u.fl>0){play(u.b,'flinch',0,1.1,.03,u.nf);u.nf=false}else if(u.moving)play(u.b,'walk',0,u.f.walk*(u.ally?1.8:1),.15);else play(u.b,'idle',0,1,.15);u.b.mx.update(dt);
  paint(u,u.flash>0?flashMat:u.ally?soulMat:u.k==='reedback'&&(u.open>0||u.stun>0)?openMat:u.skin||skinM);if(u.aura){u.aura.position.set(u.pos.x,.05,u.pos.z);u.aura.scale.setScalar(1.15+Math.sin(time*5)*.08)}
  const wm=u.warn;wm.visible=up&&!u.ally&&!u.air&&!u.spw&&u.k!=='wick';if(wm.visible){const f=1-u.t/u.f.windup;wm.position.set(u.pos.x+Math.sin(u.dir)*.9,.04,u.pos.z+Math.cos(u.dir)*.9);wm.scale.setScalar(.5+f*.6);wm.material.opacity=.2+f*.45}
  sh(u.pos.x,u.pos.z,1.25/(1+u.y*.35))}
 for(const f of fallen)if(f.t<5)sh(f.rd.at.x,f.rd.at.z,1.1);
 shadows.count=i;shadows.instanceMatrix.needsUpdate=true;
 F.trailStep(dt>0&&mode==='play'&&(h.swingT>0&&h.step!==2||h.spin>0||h.dashT>0||h.charge>0||!!h.act),h.act?.n==='leap'?MOLTEN:h.act?.n==='toll'?GOLD:h.act?.n==='cyclone'?SOUL:tint(),h.act?.n==='cyclone'?.12:.17);
 windV+=((h.act?.n==='cyclone'&&mode==='play'?1:0)-windV)*Math.min(1,dt*(h.act?.n==='cyclone'?9:7));if(mode!=='play'&&windV<.05||windV<.02)windV=0;F.wind(windV,h.p.x,h.p.z);
 for(const q of shots){q.m.position.set(q.p.x-Math.sin(q.a)*1.7,1,q.p.z-Math.cos(q.a)*1.7);q.m.rotation.set(-Math.PI/2,0,q.a-Math.PI/2-1.45);q.m.scale.setScalar(2.7+Math.min(.7,q.t*5));q.m.userData.set(Math.min(1,(q.far-q.t)*6,q.t*14+.3),q.t)}
 const to=h.act?.n==='toll'?h.act.t:9;ghost.visible=to<1.5;ghostM.uniforms.t.value=time;ghostM.uniforms.x.value=0;ghost.rotation.set(0,0,0);if(!ghost.visible&&S.bell&&S.bell.t<1.6){ghost.visible=true;ghost.position.set(S.bell.x,.2,S.bell.z);ghost.scale.setScalar(1.7+S.bell.t*.5);ghostM.uniforms.o.value=Math.max(0,1-S.bell.t*.65)}else if(ghost.visible){const f=clamp((to-.66)/.26,0,1),e=Math.max(0,to-.92),up=clamp(to/.66,0,1);ghost.position.set(h.p.x,(2.9+1.5*up*up)*(1-f*f)-.05,h.p.z);ghost.scale.setScalar(1.6+e*.5);ghost.rotation.set(Math.sin(e*26)*.09*Math.exp(-e*3),0,Math.sin(e*31)*.12*Math.exp(-e*3));ghostM.uniforms.o.value=1;ghostM.uniforms.x.value=e>.1?(e-.1)*2.1:Math.max(0,.9-to*2.4)}
 dimTo=h.act?.n==='toll'&&mode==='play'?(to<.92?.72:.25):0;dim+=(dimTo-dim)*Math.min(1,dt*(dimTo?7:4));const fl=arena.flash;if(dim>.004||fl||hemi.intensity!==base0[0]){if(dim<=.004)dim=0;hemi.intensity=base0[0]*(1-dim)+fl*4;sun.intensity=base0[1]*(1-dim*.85)+fl*5;fire.intensity=base0[2]*(1-dim*.4)}
 chargeR.material.opacity=h.charge>0?(h.charge>=RULES.charge?.95:.5):0;chargeR.position.set(h.p.x,.06,h.p.z);chargeR.scale.setScalar(.01+RULES.swingR*h.charge/RULES.charge);
 mark.visible=!!h.to&&!input.down&&mode==='play'}
let leadX=0,leadZ=0,zoom=1,camS=false,spinA=0;const tmpA=V(),tmpB=V(),lookAt=V();function camera(dt){const port=false,k=port?1.3:1;const bu=foes.find(u=>u.boss),bx=bu?clamp((bu.pos.x-hero.p.x)*.28,-2.2,2.2):0,bz=bu?clamp((bu.pos.z-hero.p.z)*.34-.6,-3.2,.6):0;{const ld=hero.moving&&!bu?1.3:0,e=Math.min(1,dt*(bu?6:4.2)),ex=Math.sin(hero.dir)*ld*1.3,ez=Math.cos(hero.dir)*ld*.7;leadX+=(ex-leadX)*Math.min(1,dt*2.2);leadZ+=(ez-leadZ)*Math.min(1,dt*2.2);look.x+=(hero.p.x+leadX+bx-look.x)*Math.min(1,e*1.6);look.z+=(hero.p.z+leadZ+bz-look.z)*Math.min(1,e*1.6)}shake=Math.max(0,shake-dt*1.2);const s=calm||!quake?0:shake*shake*3;
 zoom+=((hero.act?.n==='toll'?1.24:hero.act?.n==='leap'?.9:foes.some(u=>u.boss)?1.2:1.06)-zoom)*Math.min(1,dt*7);if(mode==='scene'&&focus||mode==='armory'||S.down>.35&&S.fallen&&mode==='play'){const u=mode==='armory'?hero:mode==='scene'?focus:S.fallen,p=u.pos||u.p,sz=u.boss?u.boss.size:1.06,arm=mode==='armory',a=arm?spinA:u.dir+(u===hero?.35:.25),d=arm?4.9:sz*(port?4.6:3.3)+(u.boss?1:1.2),hy=sz*(arm?1.05:1.35);const tx=p.x+Math.sin(a)*d,tz=p.z+Math.cos(a)*d,e=arm?1:Math.min(1,dt*3.2);if(!camS){camS=true}cam.position.lerp(tmpA.set(tx,arm?1.35:sz*1.15,tz),e);const side=arm?.72:0;lookAt.lerp(tmpB.set(p.x+Math.cos(a)*side,arm&&port?.35:hy,p.z-Math.sin(a)*side),arm?1:Math.min(1,dt*4));cam.lookAt(lookAt);return}camS=false;const t=mode==='title';if(t){cam.position.set(port?-.3:-.75,1.15,port?8.4:6.1);cam.lookAt(port?-.3:-1.25,port?.7:1.22,2)}else{cam.position.set(look.x+rnd(-s,s),(9.8*k)*zoom+rnd(-s,s),look.z+8.6*k*zoom);cam.lookAt(look.x,.5,look.z-.4);lookAt.set(look.x,.5,look.z-.4)}}
let hudT=0;function hud(dt){hurtA=Math.max(0,hurtA-dt*2);$('hurt').style.opacity=hero.hp<G.hp*.25&&mode==='play'?Math.max(.45,hurtA):hurtA;hudT-=dt;if(hudT>0)return;hudT=.08;const m=maxHp();
 $('hp').style.transform=`scaleX(${hero.hp/G.hp})`;$('lost').style.transform=`scaleX(${1-m/G.hp})`;$('grave').style.transform=`scaleX(${hero.grave/100})`;$('hpT').textContent=`${Math.ceil(hero.hp)} / ${Math.round(m)}`;$('grT').textContent=hero.grave?`Grave ${Math.round(hero.grave)}, +${hero.grave*.4|0}% damage`:'Grave';
 const bs=S.boss&&!S.down;const qt=quest.text;$('wave').textContent=bs?'':area.endless?S.wave?`Wave ${S.wave}`:area.name:qt[0];$('left').textContent=bs||S.down?'':area.endless?S.wave?`${foes.length+S.queue.length} undead left`:'':qt[1];$('boss').hidden=!bs;$('hud').classList.toggle('cut',S.down>.35);if(bs){$('bossN').textContent=S.boss.name;$('bossH').style.transform=`scaleX(${S.units.reduce((a,u)=>a+u.hp,0)/S.units.reduce((a,u)=>a+u.f.hp,0)})`}
 const s=nearSoul(),can=s&&allies.length<G.max&&hero.grave<100;bell.classList.toggle('on',!!can);$('bellT').textContent=can?'Raise':allies.length?`${allies.length} ${allies.length>1?'allies':'ally'}`:'No soul';
 skB.forEach((b,i)=>{const k=SKILLS[i],p=k.id==='toll'?S.fury/RULES.fury:1-hero.cds[i]/(k.cd*G.cd*G.skcd[i]);b.style.setProperty('--p',p.toFixed(3));b.classList.toggle('ready',p>=1);b.lastElementChild.textContent=p>=1?'':k.id==='toll'?Math.floor(p*100)+'%':Math.ceil(hero.cds[i])});
 belt.forEach((b,i)=>{const k=save.belt[i],n=k?Math.max(0,Math.min(save.sup[k],CARRY-(S.used[k]||0))):0;b.hidden=!k;if(k){if(b.dataset.k!==k){b.dataset.k=k;b.firstElementChild.src=icons[k];b.setAttribute('aria-label',SUPPLY[k].name)}b.lastElementChild.textContent=n;b.classList.toggle('no',!n)}});
 $('combo').textContent=S.combo>2?`${S.combo} hits`:'';
 const d=S.did,reed=foes.some(u=>u.k==='reedback');
 $('tip').textContent=!d.move?'Tap or drag to move. Maren strikes anything close.':!d.raise&&s?'A soul. Tap the bell to raise it as an ally.':!d.dash?'Swipe to dash through enemies.':!d.swing?'Hold still until the ring fills, then release.':!d.skill?'Tap a skill button, or press 1 to 3.':S.fury>=RULES.fury&&!d.toll?'Fury is full. Tap the big skill button for Last Toll.':!d.absorb&&souls.length?'Run through a soul to heal.':!area.endless&&!d.bell&&S.time>9&&S.time<60&&foes.every(u=>u.idle)?'Follow the gold arrow to a bell. Defeat its guards, then stand beside it.':quest.Q?.chests.some(c=>c.state===0&&c.k!=='curse'&&dist(c,hero.p)<7)&&!d.chest?'A chest. Walk up to it to open it.':foes.some(u=>u.k==='cragram'&&!u.idle)&&!d.ram?'Rams charge in a line. Let them hit a wall and they are dazed.':foes.some(u=>u.k==='mourner'&&!u.idle)&&!d.mour?'Mourners raise the souls you leave behind. Take the souls or kill them first.':S.boss&&!d.boss&&S.units.some(u=>u.mv)?'Red ground is about to be hit. Move out, or dash through it.':foes.some(u=>u.k==='wick')&&!d.wick?'Wickthrowers explode. Kill them with a heavy hit near their friends.':reed&&area.id==='stilt'?'Reedbacks block from the front. Dash through, then strike the back.':d.raise&&!d.rest&&allies.length>1?'Hold the bell to lay your allies to rest and lower Grave.':'';
 mood()}
// which music plays, and how hard
let heatT=0,beatT=0;function mood(){const now=performance.now()/1000;if(foes.some(u=>!u.idle&&dist(u.pos,hero.p)<17))heatT=now+(area.endless?6:3.2);A.mood(now<heatT||S.boss&&!S.down?1:0,Math.min(1,hero.grave/100));if(mode==='play'&&!S.down&&hero.hp<G.hp*.25&&now>beatT){beatT=now+.95;snd('heart')}if(hero.moving&&!hero.act&&hero.dashT<=0&&hero.y<.1&&now>stepT){stepT=now+.29/G.speed;snd('step')}}let stepT=0;

let last=0,slow=0,ema=16;
function frame(now){requestAnimationFrame(frame);const raw=Math.min(.25,(now-last)/1000||.016);last=now;let dt=Math.min(.05,raw);const time=now/1000;
 if(mode==='pause'||mode==='map'||mode==='chart')return;
 if(mode==='play'){S.frames++;S.real=(S.real||0)+raw;const n=foes.length;S.peak=Math.max(S.peak,n);ema+=(raw*1000-ema)*.05;if(raw>1/28)S.low++;
  if(ema>23){slow+=raw;if(slow>2){slow=0;const L=F.level;if(fxSet===3&&(L>1||L&&ratio<=1)){F.level=L-1;store.set('fxauto',L-1)}else if(ratio>1){ratio=Math.max(1,ratio-.5);R.setPixelRatio(ratio);size()}}}else slow=0;
  if(stop>0){stop-=raw;dt=0}else step(dt)}
 else{F.step(dt);debrisStep(dt)}
 pose(dt,time);airX.live=mode==='play'&&!S.down;arena.air(raw,time,airX);camera(raw);{const far=mode==='title'||mode==='armory'||mode==='scene'||S.down>.35&&mode==='play';arena.see(look.x,look.z,far);fade.value=far?0:1;cam.updateMatrixWorld();hv.value.set(hero.p.x,1.1+hero.y,hero.p.z).applyMatrix4(cam.matrixWorldInverse)}if(mode!=='title'&&mode!=='armory'&&mode!=='scene')hud(raw);R.render(scene,cam);if(mode!=='title'&&mode!=='armory')F.render(raw)}
function step(dt){hitN=0;A.listen(hero.p);S.time+=dt;F.step(dt);if(mode==='play')hazards(dt);if(S.bell){S.bell.t+=dt}for(const q of[...later])if((q.t-=dt)<=0){later.splice(later.indexOf(q),1);q.f()}moveHero(dt);const w=hero.act?.n==='toll'&&hero.act.t<.92?dt*.25:dt;if(mode==='play'){units(w);shotsStep(dt);soulsStep(w);waves(w);if(mode==='play')quest.step(w)}debrisStep(w)}
// what the weather may do to a fight: it only ever hurts the dead
const airX={c:look,live:false,F,calm,pal:{storm:[0xffffff,0x9ff6ff,0x1a8a9a],fire:[0xfff0b8,0xff8a2c,0xb32606],deep:[0xffffff,0x9ad0ff,0x5a3ac0]},
 target(safe){const L=foes.filter(u=>!u.boss&&!u.idle&&u.rise<=0&&dist(u.pos,hero.p)>1&&dist(u.pos,hero.p)<13);if(L.length){const u=L[Math.random()*L.length|0];return[u.pos.x,u.pos.z]}return land.spot(hero.p.x,hero.p.z,safe*.7,safe*1.8,.6)},
 boulder(x,z){const m=lobM.rock.clone();m.scale.setScalar(.95);scene.add(m);lobs.push({m,u:hero,x0:x+3,z0:z-2.5,x,z,t:0,d:.62,dmg:42,ally:true,kind:'rock',y0:11})},
 hit(x,z,r,d,burn){for(const u of[...foes])if(gap(u,{x,z})<r){if(burn)u.burn=2.5;strike(u,d*(area.endless?1+S.wave*.05:aLv()),V(x,0,z),'blast')}},
 crack(){shake=Math.max(shake,.4);buzz(25);snd('thunder')},roar(){snd('roar')},gust(){snd('gust')},bubble(){snd('bubble')},toll(){snd('fartoll')},rumble(){snd('rumble')}};
function size(){R.setSize(view.W*view.s,view.H*view.s,false);cam.aspect=view.W/view.H;cam.updateProjectionMatrix()}view.on(size);size();

// ---------- menus ----------
function menu(t,p,go){$('menu').hidden=false;$('menu').dataset.m=mode;$('mT').textContent=t;$('mP').textContent=p;$('go').textContent=go;$('go').disabled=false;$('again').hidden=mode!=='pause'&&mode!=='over';$('again').textContent=mode==='over'?'Raid again':'Restart';$('leave').hidden=mode==='title';$('leave').textContent=mode==='pause'?'Leave for the map':'Back to the map';$('go').hidden=mode==='over';$('leave').classList.toggle('go',mode==='over');$('opts').hidden=mode==='over'||mode==='dead';$('stats').hidden=mode!=='over'&&mode!=='dead';$('loot').hidden=mode!=='over';$('gain').hidden=$('news').hidden=$('stats').hidden;$('keys').hidden=mode==='over'||mode==='dead'}
function pause(){if(mode!=='play')return;mode='pause';input.down=false;hero.charge=0;for(const k in keys)delete keys[k];A.hold(true);$('hud').hidden=true;menu('Paused','The dead can wait a moment.','Resume')}
// what a raid gives, and what it adds to levels, stars, bounties and the profile
function reward(won){const id=area.id,T=TIERS[tier],o=omen||{},got=[],give=k=>{if(!save.own.includes(k)){save.own.push(k);got.push(k)}},lv=area.endless?1:area.lv;
 let gold=S.gold+S.kills*(won?1.4:.8)*lv,xp=S.kills*(area.endless?1.3:won?2:1),iron=S.iron,shard=S.shard,stars=[],first=!save.clear[id];
 if(area.endless){gold=S.gold+S.kills*1.6+S.wave*10;iron+=S.wave>>1;save.night=Math.max(save.night,S.wave)}
 if(won){gold+=60*lv;xp+=60*lv;iron+=2+tier;if(first)area.first.forEach(give);const pool=[...area.pool,...(tier?area.hard||[]:[])].filter(k=>!save.own.includes(k));if(pool.length)give(pool[Math.random()*pool.length|0]);else gold+=40;
  const was=save.stars[id]||0,now=was|1|(S.time<=PAR[id]?2:0)|(hero.hp>=G.hp/2?4:0);for(let i=0;i<3;i++)if(now>>i&1&&!(was>>i&1)){stars.push(i);gold+=40;shard++}save.stars[id]=now;save.clear[id]=1;save.tier[id]=Math.max(save.tier[id]||0,tier+1);if(!save.best[id]||S.time<save.best[id])save.best[id]=S.time;
  if(o.supply)for(let i=0;i<o.supply;i++){const k=Object.keys(SUPPLY)[Math.random()*4|0];save.sup[k]=Math.min(9,save.sup[k]+1)}else if(Math.random()<.5){const k=Object.keys(SUPPLY)[Math.random()*4|0];save.sup[k]=Math.min(9,save.sup[k]+1);S.found=k}}
 gold=Math.round(gold*T.gold*(o.gold||1)*(G.gold||1));xp=Math.round(xp*T.xp*(o.xp||1));iron=Math.round(iron*(won&&o.mat||1));shard=Math.round(shard*(won&&o.mat||1));
 save.bronze+=gold;save.iron+=iron;save.shard+=shard;const up=gain(save,xp),t=save.tot;t.raids++;if(won)t.wins++;else if(!area.endless)t.falls++;for(const k of['kills','raised','absorbed','bosses','elites'])t[k]+=S[k];t.best=Math.max(t.best,S.best);t.time+=S.time;
 S.wins=won?1:0;S.alone=won&&!S.raised?1:0;S.hardWins=won&&tier?1:0;let done=0;for(const b of save.bounty){const q=BOUNTY.find(x=>x.id===b.id),v=S[q.s]||0,w=b.p;b.p=Math.min(q.n,q.max?Math.max(b.p,v):b.p+v);if(b.p>=q.n&&w<q.n)done++}
 save.omen=null;save.at=id;keep();stats();return{got,gold,xp,iron,shard,up,stars,done}}
function end(won){if(won)quest.sweep();mode=won?'over':'dead';input.down=false;hero.charge=0;if(!won){for(let i=0;i<4;i++)stain(hero.p.x+rnd(-.6,.6),hero.p.z+rnd(-.6,.6),rnd(.6,1.1))}{const b=S.units?.find(u=>u.hp>0&&S.boss);A.music(won?'win':'lose');A.place(null);if(!won){mute();snd('maren-d');if(b)setTimeout(()=>{if(mode==='dead')bark(b,'win',{force:true})},900)}}
 const rec=area.endless&&S.wave>save.night,g=reward(won),row=[['hourglass','Time',`${S.time/60|0} min ${S.time%60|0} s`],['skull','Defeated',S.kills],['combo','Best combo',`${S.best} ${S.best===1?'hit':'hits'}`],['chest','Chests opened',S.opened],['crown','Champions',S.elites],['air','Experience',`+${g.xp}`]];
 $('stats').innerHTML=row.map(([i,a,b])=>`<dt><i class="i i-${i}"></i>${a}</dt><dd>${b}</dd>`).join('');
 $('gain').innerHTML=[['bronze',g.gold],['iron',g.iron],['shard',g.shard],...(S.found?[[S.found,1]]:[])].filter(q=>q[1]).map(([k,n])=>`<span><img src="${icons[k]}" alt="${k==='iron'?'Bog iron':k==='shard'?'Bell shards':SUPPLY[k]?.name||'Bronze'}">+${n}</span>`).join('');
 $('news').innerHTML=[g.up?`<b>Level ${save.level}.</b> You have a talent point to spend.`:'',g.done?`<b>${g.done} ${g.done>1?'bounties':'bounty'} finished.</b> Collect the reward on the map.`:'',won&&!area.endless?`<span class="st" role="img" aria-label="${[0,1,2].filter(i=>save.stars[area.id]>>i&1).length} of 3 stars">${[0,1,2].map(i=>`<i class="i i-star${save.stars[area.id]>>i&1?'':' off'}"></i>`).join('')}</span>`:''].filter(Boolean).map(q=>`<div>${q}</div>`).join('');
 {const L=[...g.got,...S.loot.filter(k=>ITEMS[k]).sort((a,b)=>ITEMS[b].rar-ITEMS[a].rar)],n=L.length>2;$('loot').className=n?'many':'';$('loot').innerHTML=L.slice(0,8).map(k=>{const i=ITEMS[k],q=i.drop?RAR[i.rar]:null;return`<li><span class="slot on"${q?` style="--q:${q.c}"`:''}><img src="${icons[base(k)]}" alt="${n?i.name:''}"></span>${n?'':`<span><b${q?` style="color:${q.c}"`:''}>${i.name}</b>${q?affText(i)[0]||i.text:i.text}</span>`}</li>`}).join('')}
 const m=mode;setTimeout(()=>{if(mode===m)$('hud').hidden=true,menu(area.endless?`You held ${S.wave} ${S.wave===1?'wave':'waves'}`:won?area.name+' is quiet':'Maren has fallen',area.endless?rec?'That is your best night so far.':`Your best night is ${save.night} waves.`:won?(g.got.length||S.loot.length?`You found ${g.got.length+S.loot.length} ${g.got.length+S.loot.length>1?'pieces':'piece'} of gear. Equip it in the armory.`:'The marsh pays you in bronze.'):S.boss?S.boss.name+' still stands. You keep what you earned.':'The dead keep walking. You keep what you earned.','Try again')},won?500:1300)}
const AMB={tower:'crag'};function begin(){$('face').firstElementChild.src=UI.face||'';$('face').lastElementChild.textContent=save.level;stats();mute();reset();quest.start();mode='play';A.music(area.endless?'night':area.id);A.place(AMB[area.id]||area.theme);$('menu').hidden=true;$('hud').hidden=false;$('boss').hidden=true;look.set(0,0,0);leadX=leadZ=0;document.activeElement?.blur()}
const loading={},bossFile=g=>T[g]?null:loading[g]??=import(`./boss-${g}.js`).then(m=>loadChar(g,m.default,true)).catch(e=>{delete loading[g];throw e}),foeFile=k=>{const m=modelOf(k);return T[m]?null:loading[m]??=import(`./foe-${m}.js`).then(q=>loadChar(m,q.default)).catch(e=>{delete loading[m];throw e})};
async function raid(id,t=0){const n=id==='tower',a=n?NIGHT:AREAS.find(a=>a.id===id);if(n){const L=[...new Set(AREAS.filter(q=>save.clear[q.id]).flatMap(q=>[...Object.keys(q.mob),...q.sp]))].filter(k=>k!=='drowned').sort(()=>Math.random()-.5);NIGHT.kinds=[...L.filter(k=>T[modelOf(k)]),...L.filter(k=>!T[modelOf(k)])].slice(0,6)}const kinds=n?NIGHT.kinds:[...Object.keys(a.mob),...a.sp,...(save.omen?.area===id&&save.omen.id==='oil'?['wick']:[]),...(BOSSES[a.boss].k?[BOSSES[a.boss].k]:[])];await Promise.all([loadPlace(a.theme),...kinds.map(foeFile),...(n?AREAS.filter(a=>save.clear[a.id]&&BOSSES[a.boss].glb).map(a=>bossFile(BOSSES[a.boss].glb)):BOSSES[a.boss].glb?[bossFile(BOSSES[a.boss].glb)]:[]),A.ready(...(n?[A.load('m-night',32000)]:[A.voices(id),A.load('m-'+id,32000)]))]);
 area=a;tier=t;omen=save.omen?.area===id?OMENS[save.omen.id]:null;save.at=id;keep();setArena(area.theme,true,!n&&Math.random()<.5);A.music(n?'night':id);A.place(AMB[id]||a.theme);const k=id+'pre',go=()=>{begin();big(area.name);snd('raid',null,.8)};if(n||save.seen[k])go();else{save.seen[k]=1;keep();stats();reset();$('menu').hidden=true;look.set(0,0,0);scene2(STORY[id].pre,hero,go)}}
function toMap(){A.hold(false);mute();A.music('title');A.place(null);$('chart').hidden=true;if(mode==='pause'&&area.endless&&S.wave){mode='play';$('menu').hidden=true;hero.hp=0;return end(false)}mode='map';omen=null;tier=0;$('menu').hidden=$('hud').hidden=true;reset();UI.map()}
function armory(){mode='armory';if(arena.name!=='tower')loadPlace('tower').then(()=>{if(mode==='armory'&&arena.name!=='tower'){setArena('tower');for(const p of props)p.m.visible=false}}).catch(()=>{});reset();for(const p of[...props])if(Math.hypot(p.p.x,p.p.z-2)<6){scene.remove(p.m);props.splice(props.indexOf(p),1)}hero.dir=0;spinA=.35}
// a small picture of Maren in the current gear
function portrait(){const c=new THREE.PerspectiveCamera(26,1,.1,60),x=hero.p.x,z=hero.p.z;hb.o.position.set(x,0,z);hb.o.rotation.set(0,0,0);play(hb,'idle',0,1,0);play(hb,'idle',1,1,0);hb.mx.update(.02);const vis=scene.children.filter(o=>o!==hb.o&&!o.isLight&&o.visible);for(const o of vis)o.visible=false;const w=inkW.value,lk=[hemi,sun,fire],lc=lk.map(l=>[l.color.getHex(),l.intensity]);[[0xbcd0f0,2.7],[0xffffff,4],[0xff8240,3]].forEach(([k,n],i)=>{lk[i].color.set(k);lk[i].intensity=n});const bg=scene.background,fg=scene.fog;scene.background=new THREE.Color(0x1c2836);scene.fog=null;inkW.value=.008;c.position.set(x+.75,1.78,z+1.9);c.lookAt(x,1.62,z);R.setPixelRatio(1);R.setSize(160,160,false);R.render(scene,c);const cx=Object.assign(document.createElement('canvas'),{width:160,height:160}).getContext('2d');cx.drawImage(R.domElement,0,0,160,160);for(const o of vis)o.visible=true;inkW.value=w;scene.background=bg;scene.fog=fg;lk.forEach((l,i)=>{l.color.set(lc[i][0]);l.intensity=lc[i][1]});R.setPixelRatio(ratio);size();return cx.canvas.toDataURL()}
let drag=null;cv.addEventListener('pointerdown',e=>{if(mode==='armory')drag=view.at(e.clientX,e.clientY)[0]});addEventListener('pointermove',e=>{if(drag!==null&&mode==='armory'){const x=view.at(e.clientX,e.clientY)[0];spinA-=(x-drag)*.01;drag=x}});addEventListener('pointerup',()=>drag=null);
const vol=(k,v)=>{A.set(k,v);sound=A.S.on;opts()};
const set={get gore(){return gore},set gore(v){gore=v;store.set('gore',v);if(v<2)clearFx();opts()},get sound(){return sound},set sound(v){sound=v;A.set('on',v);opts()},get music(){return A.S.music},set music(v){vol('music',v)},get sfx(){return A.S.sfx},set sfx(v){vol('sfx',v)},get voice(){return A.S.voice},set voice(v){vol('voice',v)},get quake(){return quake},set quake(v){quake=v;store.set('quake',v?'1':'0');F.shakeOn=v},get fx(){return fxSet},set fx(v){fxSet=v;store.set('fx',v);if(v===3)store.set('fxauto',2);F.level=v<3?v:2;slow=0}};
const quest=makeQuest({$,scene,F,icons,snd,big,pop,buzz,spawn,save,keep,get S(){return S},get hero(){return hero},get foes(){return foes},get allies(){return allies},get arena(){return arena},get area(){return area},get tier(){return tier},get omen(){return omen},get G(){return G},
 shake(v){shake=Math.max(shake,v)},heal(n){hero.hp=Math.min(maxHp(),hero.hp+n)},after(t,f){later.push({t,f})},boss:meetBoss,hitAll(c,r,d){for(const u of[...foes])if(gap(u,c)<r)strike(u,d,V(c.x,0,c.z),'slam')},
 vanish(u){scene.remove(u.warn);unwarn(u);putBack(u.b);foes.splice(foes.indexOf(u),1)},bring(u){const[x,z]=land.spot(hero.p.x,hero.p.z,1,2.6,.5);u.pos.set(x,0,z);F.pillar(x,z,.5,4,.5,SOUL)},
 // what may drop here: gear of this place, and of every place already cleared
 pool(){const L=['glaive','tollmask','ringplate','crimson','eelbone','bogiron','eeltooth'];for(const a of AREAS)if(a.id===area.id||save.clear[a.id])L.push(...a.first,...a.pool);return[...new Set(L)].filter(k=>k!=='coin')}});
$('mmB').onclick=()=>{if(mode!=='play')return;mode='chart';input.down=false;hero.charge=0;$('chartN').textContent=area.name;$('chart').hidden=false;quest.chart();snd('open')};$('chart').onclick=()=>{if(mode==='chart'){mode='play';$('chart').hidden=true}};
const UI=makeScreens({$,save,keep,icons,dress,raid,toMap,room:armory,portrait,refill,stats:()=>stats(),snd,speak:t=>A.speak(t),mute,set,title(){location.reload()},erase(){try{localStorage.removeItem('gravetoll-save')}catch{}location.reload()},load(j){store.set('save',j);location.reload()}});
$('go').onclick=()=>{if(mode==='title'&&view.coarse)wide();A.hold(false);A.start();snd('tap');if(mode==='pause'){mode='play';$('menu').hidden=true;$('hud').hidden=false;document.activeElement?.blur()}else if(mode==='title'){$('menu').hidden=true;if(save.seen.prologue)toMap();else UI.prologue(()=>{save.seen.prologue=1;keep();toMap()})}else begin()};
$('again').onclick=()=>{A.hold(false);begin()};$('leave').onclick=toMap;$('menuB').onclick=pause;
const opts=()=>{for(const b of $('gore').querySelectorAll('button'))b.setAttribute('aria-pressed',+b.dataset.v===gore);$('snd').textContent=sound?'On':'Off';$('snd').setAttribute('aria-pressed',sound)};
$('gore').onclick=e=>{const b=e.target.closest('button');if(!b)return;set.gore=+b.dataset.v};
$('snd').onclick=()=>set.sound=!sound;
document.addEventListener('visibilitychange',()=>{if(document.hidden){if(mode==='chart'){mode='play';$('chart').hidden=true}pause()}});
if(!view.coarse)$('keys').textContent+=' Keyboard: WASD to move, Space to dash, hold J to swing, 1 to 4 for skills, 5 and 6 for supplies, E to raise, Q to lay to rest.';
opts();dress();reset();
{hero.dir=.12;[['drowned',1.3,-.3],['reedback',2.3,-2],['drowned',-.4,-1.9],['drowned',-1.9,-1.2],['drowned',3.4,-.9]].forEach(([k,x,z])=>{const u=makeUnit(k,x,z,false);u.dir=ang(u.pos,hero.p);foes.push(u)});look.set(1,0,1);stain(1,.8,1);stain(2.4,-.3,.8)}
menu('Gravetoll',$('mP').textContent,save.seen.prologue?'Continue':'Start');
window.gravetoll={F,quest,A,bark,get land(){return land},get arena(){return arena},cam,scene,R,T,ITEMS,FOES,foeFile,setArena,loadPlace,meetBoss,win:()=>end(true),lose:()=>end(false),get s(){return{mode,S,hero,foes,allies,souls,debris,area}},save,dress,raid,armory,toMap,UI,callBoss,use,champion,spawn,portrait,get G(){return G},get fires(){return fires.L},get hoops(){return hoops},get lobs(){return lobs},get teles(){return teles},step,RULES,SKILLS,raise,rest,dash,swing,skill,get props(){return props},get fallen(){return fallen}};
requestAnimationFrame(frame);
