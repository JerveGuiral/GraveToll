// Everything you hear: music that changes with the fight, about 220 sound effects and the spoken lines.
// The files are in audio/. sounds.js says where each sound sits inside them.
import{SFX,VOX,BARK,KEYS,LEN}from'./sounds.js';
const LV=[0,.4,.72,1],PADS=.25;
export function makeSound(store,on0){
 const S={on:on0,music:+store.get('v-music','2'),sfx:+store.get('v-sfx','3'),voice:+store.get('v-voice','3')};
 let C=null,out,mus,dark,duck,fxB,fxD,voB,held=false,ear=null,root=62,live=0,busy=0,lineT=0,saying=null,want='title',cur=null,amb=null,wantA=null;
 const files={},groups={},last={},count={};
 for(const k in SFX){const g=k.replace(/(?<=[a-z])\d$/,'');(groups[g]??=[]).push(k);if(g!==k)(groups[k]??=[]).push(k)}
 // ----- loading -----
 const decode=async(name,rate)=>{const b=await(await fetch(new URL(`./audio/${name}.mp3`,import.meta.url))).arrayBuffer();try{if(rate){const o=new(window.OfflineAudioContext||window.webkitOfflineAudioContext)(1,1,rate);return await o.decodeAudioData(b.slice(0))}}catch{}return await new Promise((a,r)=>{const p=C.decodeAudioData(b,a,r);p?.catch?.(()=>{})})};
 // a click at a known time near the start tells how far the decoder shifted the file
 const shift=b=>{const a=b.getChannelData(0),n=Math.floor(.3*b.sampleRate);let m=0,at=0;for(let i=0;i<n;i++)if(Math.abs(a[i])>m){m=Math.abs(a[i]);at=i}return m>.2?at/b.sampleRate-.1:0};
 const load=(name,rate,sprite)=>{if(!C)return Promise.resolve(null);const f=files[name];if(f)return f.p;const q=files[name]={b:null,off:0,n:name.slice(2)};return q.p=decode(name,rate).then(b=>{q.b=b;if(sprite)q.off=shift(b);return q}).catch(()=>{delete files[name];return null})};
 const drop=keep=>{for(const k in files)if(files[k].b&&!keep.includes(k)&&/^(m-|amb-|voice-)/.test(k))delete files[k]};
 // ----- start: browsers allow sound only after a touch -----
 function start(){if(C){if(!held&&C.state!=='running')C.resume();return}const K=window.AudioContext||window.webkitAudioContext;if(!K)return;C=new K();
  const G=()=>C.createGain(),lim=C.createDynamicsCompressor();lim.threshold.value=-9;lim.knee.value=6;lim.ratio.value=9;lim.attack.value=.002;lim.release.value=.16;out=G();out.connect(lim).connect(C.destination);
  mus=G();dark=C.createBiquadFilter();dark.type='lowpass';dark.frequency.value=16000;dark.Q.value=.3;duck=G();mus.connect(dark).connect(duck).connect(out);fxB=G();fxD=G();fxB.connect(fxD).connect(out);voB=G();voB.connect(out);levels();load('sfx',32000,true);if(want)music(want)}
 function levels(){if(!C)return;const t=C.currentTime,s=(g,v)=>g.gain.setTargetAtTime(v,t,.03);s(out,S.on?.78:0);s(mus,LV[S.music]*.95);s(fxB,LV[S.sfx]*.85);s(voB,LV[S.voice]*1.25)}
 const set=(k,v)=>{S[k]=v;if(k==='on')store.set('sound',v?'1':'0');else{store.set('v-'+k,v);if(v&&!S.on)set('on',true)}levels()};
 // ----- one sound. o: x,z where it is, v how loud, r how fast, key true tunes it to the music -----
 function play(name,o={}){if(!C||!S.on||!S.sfx||C.state!=='running')return;const g=groups[name],f=files.sfx;if(!g||!f?.b)return;const t=C.currentTime,q=name;if(t-(last[q]||-9)<(o.gap??.045)||live>30||(count[q]||0)>=(o.max??3))return;last[q]=t;
  let v=o.v??1,p=0;if(o.x!==undefined&&ear){const dx=o.x-ear.x,d=Math.hypot(dx,o.z-ear.z);if(d>24)return;v*=1/(1+Math.max(0,d-3)*.13);p=Math.max(-.75,Math.min(.75,dx/11))}
  const n=g[g.length>1?(count['#'+q]=((count['#'+q]||0)+1+(Math.random()*(g.length-1)|0))%g.length):0],[s,d]=SFX[n],src=C.createBufferSource(),a=C.createGain();src.buffer=f.b;let r=(o.r??1)*(1+(Math.random()-.5)*(o.j??.08));if(KEYS[name]!==undefined&&o.key!==false){const k=((root-KEYS[name])%12+18)%12-6;r=(o.r??1)*2**(k/12)}src.playbackRate.value=r;
  a.gain.value=v;src.connect(a);if(p&&C.createStereoPanner){const P=C.createStereoPanner();P.pan.value=p;a.connect(P).connect(fxB)}else a.connect(fxB);const w=t+(o.wait||0);src.start(w,Math.max(0,s+f.off),d+.02);live++;count[q]=(count[q]||0)+1;src.onended=()=>{live--;count[q]--};return{stop(k=.08){const n=C.currentTime;a.gain.cancelScheduledValues(n);a.gain.setValueAtTime(a.gain.value,n);a.gain.linearRampToValueAtTime(0,n+k);try{src.stop(n+k)}catch{}}}}
 // ----- music: a calm track and a battle track run together, and the fight decides which one you hear -----
 const ROOT={title:62,stilt:62,causeway:60,crag:64,works:65,reeds:69,chapel:67,night:71,boss:62,crail:67,pale:62,moth:66,red:60,harrow:60},PAIR=new Set(['stilt','causeway','crag','works','reeds','chapel','night','pale','moth','red']),ONCE=new Set(['win','lose']);
 async function music(name){want=name;if(ROOT[name])root=ROOT[name];if(!C)return;if(cur?.name===name)return;const L=PAIR.has(name)?['m-'+name,'m-'+name+'-b']:['m-'+name],F=await Promise.all(L.map(n=>load(n,32000)));if(want!==name||cur?.name===name)return;fadeOut(name==='boss'||name==='crail'||name==='harrow'?.5:1.2);if(F.some(f=>!f))return;
  const t=C.currentTime+.06,once=ONCE.has(name),T=F.map((f,i)=>{const s=C.createBufferSource(),g=C.createGain();s.buffer=f.b;if(!once){s.loop=true;s.loopStart=PADS;s.loopEnd=PADS+LEN[F[i].n]}g.gain.value=0;s.connect(g).connect(mus);s.start(t,once?0:PADS);g.gain.setTargetAtTime(L.length>1&&i?0:1,t,once?.01:.35);return{s,g}});cur={name,T,heat:0};if(once)T[0].s.onended=()=>{if(cur?.name===name)cur=null};drop([...L,'m-title','voice-'+vArea,...(wantA?['amb-'+wantA]:[])])}
 function fadeOut(k=1){if(!cur)return;const t=C.currentTime;for(const q of cur.T){q.g.gain.cancelScheduledValues(t);q.g.gain.setTargetAtTime(0,t,k/3);try{q.s.stop(t+k*1.6)}catch{}}cur=null}
 // heat 0 to 1: how much of a fight is on. grave 0 to 1: the music sinks as the Grave rises
 let hot=0,gr=0;function mood(heat,grave){if(!C||!cur)return;const t=C.currentTime;if(cur.T.length>1&&heat!==hot||cur.heat!==heat){cur.heat=heat;if(cur.T.length>1){cur.T[0].g.gain.setTargetAtTime(heat?.0001:1,t,heat?.35:1.3);cur.T[1].g.gain.setTargetAtTime(heat?1:.0001,t,heat?.22:1.5)}}hot=heat;if(Math.abs(grave-gr)>.04){gr=grave;dark.frequency.setTargetAtTime(16000*Math.pow(.11,grave),t,.6);for(const q of cur.T)q.s.detune?.setTargetAtTime(-28*grave,t,.6)}}
 async function place(name){wantA=name;if(!C)return;if(amb){const a=amb,t=C.currentTime;amb=null;a.g.gain.setTargetAtTime(0,t,.4);a.s.stop(t+2)}if(!name)return;const f=await load('amb-'+name,32000);if(!f||wantA!==name||amb)return;const s=C.createBufferSource(),g=C.createGain();s.buffer=f.b;s.loop=true;s.loopStart=PADS;s.loopEnd=PADS+12;g.gain.value=0;g.gain.setTargetAtTime(.55,C.currentTime,1);s.connect(g).connect(fxB);s.start(0,PADS);amb={s,g}}
 // ----- spoken lines -----
 let vArea='',vo=null;const where=t=>VOX[vArea]?.[t]?vArea:Object.keys(VOX).find(a=>VOX[a][t]);
 const voices=a=>{vArea=a;return load('voice-'+a,32000,true)};
 function hush(){saying=null;if(vo){const t=C.currentTime;vo.g.gain.setTargetAtTime(0,t,.03);try{vo.s.stop(t+.15)}catch{}vo=null;duck.gain.setTargetAtTime(1,t,.3);fxD.gain.setTargetAtTime(1,t,.2)}}
 async function speak(t,x){const a=where(t);if(C)hush();if(!a||!C||!S.on||!S.voice)return;const id=saying={},t0=performance.now(),f=await load('voice-'+a,32000,true);if(!f||saying!==id||performance.now()-t0>2500||C.state!=='running')return;const[s,d]=VOX[a][t],n=C.currentTime,q=C.createBufferSource(),g=C.createGain();q.buffer=f.b;q.connect(g);if(x!==undefined&&ear&&C.createStereoPanner){const P=C.createStereoPanner();P.pan.value=Math.max(-.4,Math.min(.4,(x-ear.x)/18));g.connect(P).connect(voB)}else g.connect(voB);q.start(n,Math.max(0,s+f.off),d+.03);duck.gain.setTargetAtTime(.42,n,.06);fxD.gain.setTargetAtTime(.72,n,.06);vo={s:q,g};const me=vo;q.onended=()=>{if(vo===me){vo=null;duck.gain.setTargetAtTime(1,C.currentTime,.35);fxD.gain.setTargetAtTime(1,C.currentTime,.2)}}}
 // a boss shouts in the middle of a fight. returns the words so that they can also be read
 function bark(who,when,{p=1,force=false,x}={}){const L=BARK[who]?.[when],n=performance.now()/1000;if(!L||!force&&(n<busy||Math.random()>p))return null;const i=(lineT++)%L.length,t=L[i],d=VOX[where(t)]?.[t]?.[1]||1.5+t.length*.05;busy=n+d+(force?1.2:3.2);speak(t,x);return{t,d}}
 document.addEventListener('visibilitychange',()=>{if(!C)return;if(document.hidden)C.suspend();else if(!held)C.resume()});
 addEventListener('pointerdown',()=>{if(!document.hidden)start()},true);addEventListener('keydown',()=>start(),true);
 return{S,set,start,play,music,mood,place,voices,speak,hush,bark,load,ready:(...n)=>Promise.race([Promise.all([load('sfx',32000,true),...n]),new Promise(r=>setTimeout(r,6000))]),listen:p=>{ear=p},hold(v){held=v;if(!C)return;if(v)C.suspend();else C.resume()},get C(){return C},get out(){return out},get now(){return{want,cur:cur?.name,heat:hot,live,files:Object.keys(files),speaking:!!vo,amb:!!amb}}}}
