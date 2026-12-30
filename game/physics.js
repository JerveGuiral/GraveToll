// Small physics kit: ragdolls for the fallen and springs for cloth and hair.
import * as THREE from 'three';
const v3=()=>new THREE.Vector3(),A=v3(),B=v3(),X=v3(),U=v3(),F=v3(),q1=new THREE.Quaternion(),q2=new THREE.Quaternion(),qa=new THREE.Quaternion(),m1=new THREE.Matrix4(),Y=new THREE.Vector3(0,1,0);
const JOINT={pelvis:'hips',top:'neck',shL:'uarmL',shR:'uarmR',elL:'farmL',elR:'farmR',haL:'handL',haR:'handR',hiL:'thighL',hiR:'thighR',knL:'shinL',knR:'shinR',ftL:'footL',ftR:'footR'};
const TIP={skull:['head',.24],tiL:['handL',.14],tiR:['handR',.14],toL:['footL',.16],toR:['footR',.16]};
const NAMES=[...Object.keys(JOINT),...Object.keys(TIP)],ID=Object.fromEntries(NAMES.map((n,i)=>[n,i]));
const STICKS=['pelvis top','pelvis shL','pelvis shR','top shL','top shR','shL shR','hiL hiR','pelvis hiL','pelvis hiR','hiL top','hiR top','hiL shR','hiR shL','hiL shL','hiR shR','top skull','shL elL','shR elR','elL haL','elR haR','haL tiL','haR tiR','hiL knL','hiR knR','knL ftL','knR ftR','ftL toL','ftR toR','knL toL','knR toR'].map(s=>s.split(' ').map(n=>ID[n]));
// joints may bend, but never fold flat
const APART=[['shL','haL',.45],['shR','haR',.45],['hiL','ftL',.5],['hiR','ftR',.5],['skull','pelvis',.8],['skull','shL',.8],['skull','shR',.8],['knL','knR',.7],['elL','pelvis',.5],['elR','pelvis',.5]].map(([a,b,k])=>[ID[a],ID[b],k]);
const LIMB=[['head','chest','top','skull'],['uarmL','chest','shL','elL'],['farmL','uarmL','elL','haL'],['handL','farmL','haL','tiL'],['uarmR','chest','shR','elR'],['farmR','uarmR','elR','haR'],['handR','farmR','haR','tiR'],['thighL','hips','hiL','knL'],['shinL','thighL','knL','ftL'],['footL','shinL','ftL','toL'],['thighR','hips','hiR','knR'],['shinR','thighR','knR','ftR'],['footR','shinR','ftR','toR']];
export function bindInfo(mesh){ // rest pose of every bone, read once per kind of character
 const o={};mesh.skeleton.bones.forEach((b,i)=>{const p=v3(),q=new THREE.Quaternion(),s=v3();m1.copy(mesh.skeleton.boneInverses[i]).invert().decompose(p,q,s);o[b.name]={p,q,d:v3().copy(Y).applyQuaternion(q)}});
 const P=NAMES.map(n=>JOINT[n]?o[JOINT[n]].p.clone():o[TIP[n][0]].p.clone().addScaledVector(o[TIP[n][0]].d,TIP[n][1]));
 o.sticks=STICKS.map(([a,b])=>P[a].distanceTo(P[b]));o.apart=APART.map(([a,b,k])=>P[a].distanceTo(P[b])*k);o.basis=new THREE.Quaternion();basis(P,o.basis);o.basis.invert();return o}
function basis(P,out){U.copy(P[ID.top]).sub(P[ID.pelvis]).normalize();X.copy(P[ID.shL]).sub(P[ID.shR]);X.addScaledVector(U,-X.dot(U)).normalize();F.crossVectors(X,U);return out.setFromRotationMatrix(m1.makeBasis(X,U,F))}
export class Ragdoll{
 constructor(b,info,vel,kick=1){this.b=b;this.i=info;this.s=b.o.scale.x;this.acc=0;this.still=0;this.t=0;this.hitGround=false;b.o.updateMatrixWorld(true);const h=1/60;
  this.P=NAMES.map(n=>{if(JOINT[n])return b.bones[JOINT[n]].getWorldPosition(v3());const [k,l]=TIP[n],bn=b.bones[k];return bn.getWorldPosition(v3()).addScaledVector(A.copy(Y).applyQuaternion(bn.getWorldQuaternion(q1)),l*this.s)});
  const base=this.P[ID.pelvis].y;this.O=this.P.map(p=>{const up=1+(p.y-base)*.45,r=()=>(Math.random()-.5)*1.6*kick;return p.clone().sub(A.set(vel.x*up+r(),vel.y*up+r(),vel.z*up+r()).multiplyScalar(h))});
  b.o.position.set(0,0,0);b.o.rotation.set(0,0,0);this.pose()}
 // push every point near (x,z), for example when someone runs through the body
 shove(x,z,r,vx,vz,up=0){for(let i=0;i<this.P.length;i++){const p=this.P[i];if((p.x-x)**2+(p.z-z)**2<r*r&&p.y<1.3){this.O[i].x-=vx;this.O[i].z-=vz;this.O[i].y-=up;this.still=0}}}
 update(dt,floor,solids){if(this.still>.6)return false;this.t+=dt;this.acc=Math.min(.05,this.acc+dt);let moved=0;const h=1/60,{P,O,s}=this;
  while(this.acc>=h){this.acc-=h;
   for(let i=0;i<P.length;i++){const p=P[i],o=O[i];let vx=(p.x-o.x)*.988,vy=(p.y-o.y)*.99,vz=(p.z-o.z)*.988;const sp=Math.hypot(vx,vy,vz);if(sp>.45){vx*=.45/sp;vy*=.45/sp;vz*=.45/sp}o.copy(p);p.x+=vx;p.y+=vy-15*h*h;p.z+=vz}
   for(let k=0;k<6;k++){
    for(let j=0;j<STICKS.length;j++){const a=P[STICKS[j][0]],b=P[STICKS[j][1]],L=this.i.sticks[j]*s;A.subVectors(b,a);const d=A.length()||1e-4;A.multiplyScalar((d-L)/d*.5);a.add(A);b.sub(A)}
    for(let j=0;j<APART.length;j++){const a=P[APART[j][0]],b=P[APART[j][1]],L=this.i.apart[j]*s;A.subVectors(b,a);const d=A.length()||1e-4;if(d<L){A.multiplyScalar((d-L)/d*.5);a.add(A);b.sub(A)}}
    for(let i=0;i<P.length;i++){const p=P[i],o=O[i],g=floor(p.x,p.z)+(i<2?.11:.06)*s;if(p.y<g){if(k===0&&o.y-p.y>.05)this.hitGround=true;p.y=g;if(k===5){o.x+=(p.x-o.x)*.35;o.z+=(p.z-o.z)*.35;o.y=p.y+(o.y-p.y)*-.0}}}}
   for(const c of solids){if(c.gone)continue;for(const p of P){const dx=p.x-c.p.x,dz=p.z-c.p.z,d=Math.hypot(dx,dz);if(d<c.r&&p.y<c.h){const e=(c.r-d)/(d||1);p.x+=dx*e;p.z+=dz*e}}}
   for(let i=0;i<P.length;i++)moved=Math.max(moved,P[i].distanceToSquared(O[i]))}
  if(moved&&moved<1.2e-5)this.still+=dt;else if(moved)this.still=0;if(this.t>3.5)this.still=1;this.pose();return true}
 pose(){const {P,b,i}=this,D={};b.o.updateMatrixWorld(true);const Rt=basis(P,new THREE.Quaternion()).multiply(i.basis),hips=b.bones.hips,pr=hips.parent;
  hips.position.copy(pr.worldToLocal(A.copy(P[ID.pelvis])));hips.quaternion.copy(pr.getWorldQuaternion(q1).invert()).multiply(q2.copy(Rt).multiply(i.hips.q));
  for(const [n,p] of[['spine','hips'],['chest','spine'],['neck','chest']])b.bones[n].quaternion.copy(q1.copy(i[p].q).invert()).multiply(i[n].q);
  D.hips=D.chest=Rt;
  for(const [n,p,a,c] of LIMB){const Dp=D[p];A.copy(i[n].d).applyQuaternion(Dp);B.subVectors(P[ID[c]],P[ID[a]]).normalize();const d=D[n]=new THREE.Quaternion().setFromUnitVectors(A,B).multiply(Dp),par=n==='head'?'neck':p;
   b.bones[n].quaternion.copy(q1.copy(Dp).multiply(i[par].q).invert()).multiply(q2.copy(d).multiply(i[n].q))}}
 get at(){return this.P[ID.pelvis]}get neck(){return this.P[ID.top]}}
// Cloth and hair: every listed bone trails behind its animated pose like a weight on a spring
export class Springs{
 constructor(b,list){this.b=b;this.L=list.map(o=>({drag:.12,stiff:26,grav:7,...o,p:v3(),o:v3(),on:false}))}
 reset(){for(const l of this.L)l.on=false}
 update(dt,body,back){const b=this.b;b.o.updateMatrixWorld(true);const s=b.o.scale.x,h=Math.min(dt,.033);
  for(const l of this.L){const bn=b.bones[l.n],head=bn.getWorldPosition(A),rest=bn.getWorldQuaternion(q1),dir=X.copy(Y).applyQuaternion(rest),len=l.len*s;
   if(!l.on||l.p.distanceTo(head)>len*4){l.p.copy(head).addScaledVector(dir,len);l.o.copy(l.p);l.on=true}
   if(h>0){const k=1-l.drag;U.subVectors(l.p,l.o).multiplyScalar(k);l.o.copy(l.p);l.p.add(U).addScaledVector(dir,l.stiff*len*h*h*8);l.p.y-=l.grav*h*h;
    F.subVectors(l.p,head).normalize();l.p.copy(head).addScaledVector(F,len);
    const side=(l.p.x-body.x)*back.x+(l.p.z-body.z)*back.z,min=l.min??-9;if(side<min){l.p.x+=back.x*(min-side);l.p.z+=back.z*(min-side)}if(l.p.y<.08)l.p.y=.08}
   F.subVectors(l.p,head).normalize();qa.setFromUnitVectors(dir,F).multiply(rest);bn.quaternion.copy(bn.parent.getWorldQuaternion(q2).invert()).multiply(qa);bn.updateMatrixWorld(true)}}}
