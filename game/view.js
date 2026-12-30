// The game is always laid out in landscape. This fits that layout to any screen, and turns it when the phone is held upright.
const app=document.getElementById('app'),coarse=matchMedia('(pointer:coarse)').matches||navigator.maxTouchPoints>0&&!matchMedia('(pointer:fine)').matches,L=[];
export const view={W:865,H:400,s:1,rot:false,y:0,coarse,at(x,y){return this.rot?[y/this.s,(this.iw-x)/this.s]:[x/this.s,(y-this.y)/this.s]},on(f){L.push(f)}};
export function layout(){const iw=innerWidth,ih=innerHeight,rot=ih>iw*1.02&&coarse;let w=rot?ih:iw,h=rot?iw:ih,y=0;if(w/h<1.3){const k=w/1.5;y=(h-k)/2;h=k}
 const s=Math.min(h/(h<480?400:400+(h-480)*.45),w/720);Object.assign(view,{iw,rot,s,y,W:w/s,H:h/s});app.classList.toggle('rot',rot);app.style.width=view.W+'px';app.style.height=view.H+'px';app.style.transform=rot?`translate(${iw-y}px,0) rotate(90deg) scale(${s})`:`translate(0,${y}px) scale(${s})`;if(rot)view.iw=iw-y;for(const f of L)f()}
addEventListener('resize',layout);layout();
// full screen and a landscape lock, where the phone and the app around the game allow it
export async function wide(){try{if(!document.fullscreenElement)await document.documentElement.requestFullscreen({navigationUI:'hide'})}catch{return false}try{await screen.orientation.lock('landscape')}catch{}return true}
export const canWide=!!document.fullscreenEnabled;
