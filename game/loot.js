// Gear that drops in raids: a kind of item, a quality, and random extra powers.
import {ITEMS,SLOTS} from './world.js';
export const RAR=[{name:'Worn',c:'#a9b4bb',h:0xa9b4bb,n:0,k:.92,gold:12,iron:1},{name:'Fine',c:'#7ddc7a',h:0x6fe06a,n:1,k:1.04,gold:30,iron:2},{name:'Rare',c:'#6db8ff',h:0x58a8ff,n:2,k:1.18,gold:75,iron:4},{name:'Relic',c:'#ffb53d',h:0xffa82a,n:3,k:1.34,gold:180,iron:8,shard:1}];
const p=v=>Math.round(v*100);
// k: which number it changes, lo to hi for the four qualities, how it reads
export const AFF={
 dmg:{n:'Fury',name:['Keen','Cruel'],lo:.05,hi:.18,t:v=>`+${p(v)}% damage`,mul:'dmg'},
 hp:{name:['Stout','Oaken'],lo:8,hi:34,int:1,t:v=>`+${v} health`},
 armor:{name:['Hard','Iron'],lo:.03,hi:.1,t:v=>`${p(v)}% less damage taken`},
 crit:{name:['Sharp','Wicked'],lo:.03,hi:.11,t:v=>`${p(v)}% chance to hit twice as hard`},
 speed:{name:['Quick','Restless'],lo:.02,hi:.07,t:v=>`Move ${p(v)}% faster`},
 dash:{name:['Light','Darting'],lo:.06,hi:.2,t:v=>`Dash returns ${p(v)}% sooner`},
 cd:{name:['Clever','Ringing'],lo:.04,hi:.13,t:v=>`Skills return ${p(v)}% sooner`},
 fury:{name:['Angry','Raging'],lo:.07,hi:.24,t:v=>`Fury fills ${p(v)}% faster`},
 soul:{name:['Warm','Hungry'],lo:1,hi:4,int:1,t:v=>`Souls heal ${v} more`},
 gold:{name:['Lucky','Greedy'],lo:.05,hi:.2,t:v=>`+${p(v)}% bronze`},
 ally:{name:['Loud','Commanding'],lo:.06,hi:.22,t:v=>`Allies are ${p(v)}% stronger`}};
const FIT={weapon:['dmg','crit','cd','fury','speed','ally'],mask:['crit','cd','fury','soul','hp','ally'],plate:['hp','armor','soul','speed','ally'],mantle:['speed','dash','hp','gold','armor'],charm:['crit','soul','gold','fury','cd','dmg']};
export const MAXG=40;
export const base=k=>ITEMS[k]?.base||k;
// make an item out of what the save remembers: {b: kind, r: quality, a: [[power, amount]], lv}
export function register(id,g){const b=ITEMS[g.b],q=RAR[g.r];if(!b)return false;const it={...b,base:g.b,id,rar:g.r,drop:true,aff:g.a,lvl:g.lv,name:(g.a[0]?AFF[g.a[0][0]].name[g.r>1?1:0]+' ':g.r?'':'Worn ')+b.name};
 const k=q.k*(1+.07*(g.lv-1));if(b.dmg)it.dmg=+(b.dmg*k).toFixed(1);if(b.hp)it.hp=Math.round(b.hp*k);ITEMS[id]=it;return true}
export function roll(pool,r,lv,rng=Math.random){const b=pool[rng()*pool.length|0],s=ITEMS[b].slot,L=[...FIT[s]].sort(()=>rng()-.5).slice(0,RAR[r].n),a=L.map(k=>{const f=AFF[k],v=f.lo+(f.hi-f.lo)*Math.min(1,(.25+r*.2+rng()*.3)*(.85+.05*lv));return[k,f.int?Math.max(1,Math.round(v)):+v.toFixed(3)]});return{b,r,a,lv}}
// chance of each quality; luck pushes it up
export function quality(luck=0,min=0,rng=Math.random){const w=[52-luck*14,32,13+luck*7,3+luck*4].map((v,i)=>i<min?0:Math.max(0,v));let n=rng()*w.reduce((x,y)=>x+y);for(let i=0;i<4;i++)if((n-=w[i])<=0)return i;return 1}
export const kinds=Object.keys(AFF);
// one number to compare two items of the same slot
export function worth(i){if(!i)return 0;let v=i.slot==='weapon'?i.dmg*i.rate*(1+i.reach*.15)*4:10+(i.hp||0)*.8;for(const[k,n]of i.aff||[]){const f=AFF[k];v+=n/f.hi*14}if(i.perk)v+=8;if(!i.drop)v+=6;return Math.round(v)}
export const affText=i=>(i.aff||[]).map(([k,v])=>AFF[k].t(v));
