// Everything that lasts between raids: levels, talents, skill upgrades, supplies, bounties, difficulty and omens.
import {AREAS} from './world.js';
import {CLASSES,fresh} from './arts.js';
export const TIERS=[{name:'Normal',k:1,gold:1,xp:1,elite:1,text:'The marsh as it is.'},{name:'Restless',k:1.85,gold:1.8,xp:1.6,elite:2,text:'Tougher enemies, more bronze, and better finds.'},{name:'Dreadful',k:2.9,gold:3,xp:2.5,elite:4,text:'The dead at their worst. Bring your best gear.'}];
export const MATS={bronze:{name:'Bronze',text:'Broken bells, melted down. Pays for nearly everything.'},iron:{name:'Bog iron',text:'Tempers weapons and armor. Champions and every raid drop some.'},shard:{name:'Bell shard',text:'A piece of a great bell. Bosses drop them, and they make skills stronger.'}};
// ----- levels -----
export const need=l=>90+55*(l-1),MAXL=30;
export const RANKS=[[1,'Late apprentice'],[3,'Rope-hand'],[6,'Ringer'],[10,'Bellwright'],[15,'Gravewarden'],[21,'Keeper of the Toll'],[28,'Voice of the Bell']];
export const rank=l=>RANKS.filter(r=>r[0]<=l).at(-1)[1];
// ----- talents: one point for each level -----
export const TALENTS=[
 {id:'blade',name:'Blade',text:'Hit harder and move faster.',L:[
  {id:'edge',name:'Edge',max:5,d:n=>`+${n*4}% damage`},{id:'quick',name:'Quick step',max:3,d:n=>`Dash returns ${n*7}% sooner`},{id:'keen',name:'Keen eye',max:3,d:n=>`${n*3}% chance of a double hit`},{id:'exec',name:'Last rites',max:2,d:n=>`+${n*12}% to foes under a third of health`}]},
 {id:'bell',name:'Bell',text:'Raise more and better allies.',L:[
  {id:'loud',name:'Loud call',max:5,d:n=>`Allies are ${n*12}% stronger`},{id:'echo',name:'Long echo',max:3,d:n=>`Souls stay ${n*1.5} seconds longer`},{id:'light',name:'Light grave',max:3,d:n=>`Each raise costs ${n} less Grave`},{id:'rope',name:'Sixth rope',max:2,d:n=>`Lead ${n} more ${n>1?'allies':'ally'}`}]},
 {id:'body',name:'Body',text:'Stay standing for longer.',L:[
  {id:'blood',name:'Thick blood',max:5,d:n=>`+${n*8} health`},{id:'skin',name:'Bog leather',max:3,d:n=>`Take ${n*4}% less damage`},{id:'warm',name:'Warm hands',max:3,d:n=>`Souls heal ${n} more`},{id:'breath',name:'Catch your breath',max:3,d:n=>`Heal ${n*6} more at each bell`}]}];
// ----- skills: levels 1 to 5 (the trees are in arts.js) -----
export const skillCost=l=>({bronze:90*l,shard:l}),temperCost=l=>({bronze:60*(l+1),iron:l+1}),MAXT=8;
// ----- supplies -----
export const SUPPLY={
 tonic:{name:'Marsh tonic',text:'Heals 45 health.',cost:40},
 jar:{name:'Fire jar',text:'Throw burning oil at the nearest group.',cost:35},
 brandy:{name:"Ringer's brandy",text:'Fills half of the Fury meter.',cost:55},
 salt:{name:'Burial salt',text:'Lowers Grave by 40 and keeps your allies.',cost:50}};
export const CARRY=3;
// ----- keepsakes: one from each boss, always active -----
export const KEEP={stilt:{name:"Weaver's knot",text:'+6 health',hp:6,lore:'The last thing Old Thatch tied.'},causeway:{name:"Noll's lantern",text:'Dash returns 6% sooner',dash:.94,lore:'It still points to the nearest shore.'},works:{name:'Odile’s wick',text:'Fury fills 8% faster',fury:1.08,lore:'She kept it lit for two people.'},crag:{name:'Hask’s tongs',text:'+8 health',hp:8,lore:'Still too hot to hold for long.'},reeds:{name:'The tithe purse',text:'+10% bronze from raids',gold:1.1,lore:'Lighter than it looks. They spent it all on scales.'},chapel:{name:'Crail’s glove',text:'+6% damage',dmg:1.06,lore:'Worn through at the palm.'},pale:{name:'The level pan',text:'+10 health',hp:10,lore:'Empty, and finally honest.'},moth:{name:'The first cocoon',text:'Dash returns 6% sooner',dash:.94,lore:'It opened by itself, at night. Whatever was in it left through the window.'},red:{name:'Harrow’s spoon',text:'+7% damage',dmg:1.07,lore:'Licked clean.'}};
// ----- omens: one marked area, new after every raid -----
export const OMENS={
 blood:{name:'Blood moon',text:'Two more champions walk here. Double bronze.',elite:2,gold:2,c:'#ff5a4a'},
 fast:{name:'Cold wind',text:'Enemies move 30% faster. Double bog iron and bell shards.',speed:1.3,mat:2,c:'#8fe6ff'},
 tide:{name:'Grave tide',text:'Half again as many enemies. Double experience.',count:1.5,xp:2,c:'#b6a0ff'},
 oil:{name:'Lamplighters’ night',text:'Many Wickthrowers. You will find three supplies.',wick:.4,supply:3,c:'#ffb050'}};
// ----- champions -----
export const ELITES={
 swift:{name:'Swift',speed:1.65,windup:.7,hp:2.4,dmg:1.2,c:0x58d8ff},
 iron:{name:'Ironbound',speed:.9,windup:1,hp:4.2,dmg:1.4,c:0xb8c4d4,solid:true},
 burning:{name:'Burning',speed:1.1,windup:1,hp:2.8,dmg:1.2,c:0xff7a20,fire:true},
 mender:{name:'Mending',speed:1,windup:1,hp:3,dmg:1,c:0x9dff70,heal:true}};
// ----- bounties: s = which count, n = goal -----
export const BOUNTY=[
 {id:'k60',s:'kills',n:60,t:'Defeat 60 undead',g:80},{id:'k150',s:'kills',n:150,t:'Defeat 150 undead',g:160,shard:1},
 {id:'raise',s:'raised',n:12,t:'Raise 12 allies',g:80},{id:'absorb',s:'absorbed',n:25,t:'Absorb 25 souls',g:80},
 {id:'skill',s:'skills',n:30,t:'Use 30 skills',g:80,iron:2},{id:'champ',s:'elites',n:4,t:'Defeat 4 champions',g:100,shard:2},
 {id:'boss',s:'bosses',n:3,t:'Defeat 3 bosses',g:120,shard:2},{id:'smash',s:'smash',n:20,t:'Break 20 crates, graves or oil jars',g:60,iron:3},
 {id:'combo',s:'best',max:true,n:40,t:'Land a 40-hit combo',g:90},{id:'air',s:'air',n:40,t:'Throw 40 enemies into the air',g:80},
 {id:'alone',s:'alone',n:1,t:'Win a raid without raising anyone',g:130,shard:1},{id:'chest',s:'opened',n:8,t:'Open 8 chests',g:90,iron:2},{id:'three',s:'wins',n:3,t:'Win 3 raids',g:120,iron:3},
 {id:'hard',s:'hardWins',n:1,t:'Win a Restless or Dreadful raid',g:160,shard:2},{id:'crowd',s:'crowd',max:true,n:5,t:'Lead 5 allies at once',g:90}];
export const PAR={stilt:240,causeway:270,crag:290,works:290,reeds:300,chapel:320,pale:320,moth:320,red:340};
export const STARS=[a=>'Clear the area',a=>`Finish within ${Math.floor(PAR[a.id]/60)} min ${PAR[a.id]%60?PAR[a.id]%60+' s':''}`,a=>'Finish with half your health or more'];
export const EXTRA={v:4,xp:0,level:1,tal:{},art:{},iron:0,shard:0,sup:{tonic:2,jar:2,brandy:0,salt:0},belt:['tonic','jar'],stars:{},tier:{},best:{},bounty:[],omen:null,name:'Maren Toll',tot:{raids:0,wins:0,kills:0,raised:0,absorbed:0,bosses:0,elites:0,best:0,time:0,falls:0},night:0,at:'tower'};
// bring an older save up to date: give credit for areas already cleared
export function upgrade(s){const old=!(s.v>=2),q={...structuredClone(EXTRA),...s,v:4};if(!(s.v>=3)){q.best={};q.gear??={};q.gid??=1}
 for(const c in CLASSES)q.art[c]??=fresh(c);
 if(s.sk){['crescent','leap','cyclone','toll'].forEach((k,i)=>q.art.pole.l[k]=s.sk[i]||1);delete q.sk}
 // the plain weapon of every type is there from the start
 if(s.v&&s.v<4){const N=['verger','fenscythe','nails','reedbow','wickwand'].filter(k=>!q.own.includes(k));q.own.push(...N);q.fresh=[...(q.fresh||[]),...N];q.told=1}
q.tot={...EXTRA.tot,...q.tot};q.sup={...EXTRA.sup,...q.sup};
 if(old)for(const a of AREAS)if(q.clear[a.id]){q.stars[a.id]=1;q.tier[a.id]=q.hard?.[a.id]?2:1;gain(q,130);q.iron+=2;q.shard+=1}
 refill(q);return q}
export function gain(q,xp){q.xp+=xp;let up=0;while(q.level<MAXL&&q.xp>=need(q.level)){q.xp-=need(q.level);q.level++;up++}return up}
export const spent=q=>Object.values(q.tal).reduce((a,b)=>a+b,0),points=q=>q.level-1-spent(q);
export function refill(q){while(q.bounty.length<3){const L=BOUNTY.filter(b=>!q.bounty.some(c=>c.id===b.id)&&b.id!==q.lastB),b=L[Math.random()*L.length|0];q.bounty.push({id:b.id,p:0})}}
export const starCount=q=>Object.values(q.stars).reduce((a,b)=>a+(b&1)+(b>>1&1)+(b>>2&1),0);
