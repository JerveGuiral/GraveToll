"""Records every spoken line: scenes from world.js and the fight lines. Kokoro preset voices, shaped per character"""
import json,subprocess,sys,re
exec(open('/tmp/au/fx.py').read().split('\nB={}')[0])
def _x(): pass
from lines import BARK
import soundfile as sf
STORY=json.loads(subprocess.run(['node','--input-type=module','-e',"import{STORY}from'/tmp/tb/world.js';console.log(JSON.stringify(STORY))"],capture_output=True,text=True,check=True).stdout)
def stretch(x,r):
    """change length and keep pitch (overlap-add with a small search)"""
    W=1764; H=W//2; w=np.hanning(W); out=np.zeros(int(len(x)*r)+W*2); o=0; pos=0; prev=None; xx=np.pad(x,(W,W*3))
    while pos<len(x)+W:
        s=int(pos); best=0
        if prev is not None:
            c=xx[s:s+H+600]; k=np.correlate(c,prev[:H],'valid')if len(c)>=H else np.zeros(1); best=int(np.argmax(k)); 
        g=xx[s+best:s+best+W]; 
        if len(g)<W: break
        out[o:o+W]+=g*w; prev=xx[s+best+H:s+best+H+W]; o+=H; pos+=H/r
        if o+W>len(out): break
    return out[:o+H][int(W*r*.5):]
def deep(x,semi): # lower or raise pitch, keep most of the pace; the throat grows with it
    y=pit(x,semi); return stretch(y,(len(x)/len(y))**.65)
def sub(x): # an octave below, from the voice itself
    y=stretch(pit(x,-12),.5); n_=len(x); y=np.pad(y,(0,max(0,n_-len(y))))[:n_]; return lp(y,900)
def tail(x,sec,g,dark,seed=9): return rvb(np.pad(x,(0,int(.5*sec*SR))),sec,g,dark,seed)
def shape(who,t,bark):
    lang='en-gb'
    if who=='maren': return hp(say(t,'bf_emma:.6+bf_isabella:.4',1.0),110)
    if who=='wren':
        x=deep(say(t,'bf_lily:.7+bf_emma:.3',.98),2.6); x=hp(x,220); b=pk(reson(x,1046,60)+reson(x,1568,70)*.7+reson(x,2637,80)*.5); return tail(mix((x,0,1),(b,0,.3)),1.1,.3,6000)
    if who=='narr': return hp(say(t,'bm_fable',.92),90)
    if who=='thatch':
        x=deep(say(t.replace('...',','),'am_onyx:.6+bm_lewis:.4',.74),-3.4); r=bp(ns(len(x)/SR+.01)[:len(x)],1500,8000)*np.convolve(np.abs(x),np.ones(1500)/1500,'same'); m=.8+.2*np.sin(2*np.pi*27*np.arange(len(x))/SR); return tail(mix((drv(x*m,1.7),0,1),(sub(x),0,.4),(pk(r),0,.16)),.8,.16,3600)
    if who=='ferryman':
        x=deep(say(t,'bm_george:.75+am_onyx:.25',.92),-2.6); n2=len(x); d=(.012+.004*np.sin(2*np.pi*.9*np.arange(n2)/SR))*SR; c=np.interp(np.arange(n2)-d,np.arange(n2),x); return tail(mix((drv(x,1.4),0,1),(c,0,.45),(sub(x),0,.25)),1.7,.34,3000)
    if who=='hask':
        x=deep(say(t,'am_fenrir:.6+bm_lewis:.4',.95),-4.2); return tail(mix((drv(x,3),0,1),(sub(x),0,.55),(pk(reson(x,310,18)),0,.25)),.9,.22,3500)
    if who=='wickmother':
        x=deep(say(t,'bf_isabella:.6+bf_emma:.4',.8),-1.6); w=pk(sosfilt(butter(2,[1500,7000],'bp',fs=SR,output='sos'),ns(len(x)/SR+.01)[:len(x)])*np.convolve(np.abs(x),np.ones(500)/500,'same')); return tail(mix((x,0,1),(w,.03,.3),(deep(x,-5)[:len(x)],.02,.28)),1.6,.32,4200)
    if who=='elder': return tail(mix((drv(deep(say(t,'bm_daniel:.7+bm_george:.3',.95),-2.4),1.6),0,1)),1.,.22,3500)
    if who=='younger': return tail(mix((drv(deep(say(t,'am_puck:.5+bm_fable:.5',1.08),1.2),1.8),0,1)),1.,.22,3800)
    if who=='crail':
        x=deep(say(t,'bm_george:.45+am_onyx:.55',.9),-3.8); b=pk(reson(x,196,30)+reson(x,294,34)*.8+reson(x,466,40)*.6+reson(x,740,40)*.4); return tail(mix((drv(x,2.),0,1),(sub(x),0,.45),(b,0,.32)),2.2,.36,3000)
    if who=='vael':
        x=deep(say(t,'bm_daniel:.6+bm_fable:.4',.84),-2.2); r=bp(ns(len(x)/SR+.01)[:len(x)],3000,9500)*np.convolve(np.abs(x),np.ones(1200)/1200,'same'); return tail(mix((drv(x,1.3),0,1),(pk(r),0,.2),(pk(reson(x,1240,40)+reson(x,1870,50)*.7),0,.16)),1.9,.3,4600)
    if who=='ysmay':
        x=deep(say(t,'bf_emma:.45+bf_isabella:.55',.82),1.1); n2=len(x); q=np.arange(n2)/SR; fl=1-.35*(.5+.5*np.sin(2*np.pi*(17+3*np.sin(2*np.pi*.7*q))*q))**2; return tail(mix((x,0,.85),(pk(hp(x,900)*fl),0,.38),(deep(x,7)[:n2],.035,.2),(deep(x,-5)[:n2],.02,.16)),1.8,.34,5200)
    if who=='harrow':
        x=deep(say(t,'bm_lewis:.5+am_fenrir:.5',.96),-5.4); w=wet(len(x)/SR,int(len(x)/SR*16),200,1100); w=w[:len(x)]; w=np.pad(w,(0,len(x)-len(w)))*np.convolve(np.abs(x)/np.abs(x).max(),np.ones(2500)/2500,'same'); return tail(mix((drv(x,2.4),0,1),(sub(x),0,.6),(pk(w),0,.2)),1.3,.26,3400)
WHO={'Wren':'wren','The Assayer':'vael','Mother Ysmay':'ysmay','Lord Harrow':'harrow','Maren':'maren','Handbell':'wren','The Ferryman':'ferryman','Hask':'hask','The Wickmother':'wickmother','Elder Brother':'elder','Younger Brother':'younger','Sexton Crail':'crail','':'narr'}
BOSS={'stilt':['thatch'],'causeway':['ferryman'],'crag':['hask'],'works':['wickmother'],'reeds':['elder','younger'],'chapel':['crail'],'pale':['vael'],'moth':['ysmay'],'red':['harrow']}
only=sys.argv[1:]; tab=json.load(open('/tmp/au/out/voice.json')) if only else {}
for area,st in STORY.items():
    if only and area not in only: continue
    L=[(f'{sec}{i}',WHO[w],t.replace('’',"'")) for sec,ls in st.items() for i,(w,t) in enumerate(ls) if t.strip('.')]
    for b in BOSS[area]: L+=[(f'{b}-{k}{i}',b,t) for k,ts in BARK[b].items() for i,t in enumerate(ts)]
    pos=.4; parts=[np.zeros(int(.4*SR))]; parts[0][int(.1*SR)]=.95; parts[0][int(.1*SR)+1]=-.95; T_={}
    for key,w,t in L:
        x=shape(w,t,'-' in key); x=hp(x,60); q=np.sqrt(np.convolve(x**2,np.ones(4410)/4410,'same')); act=q>q.max()*.12; a=.105 if '-' in key else .09
        x=x/np.sqrt((x[act]**2).mean())*a*1.35; x=np.tanh(x/.92)*.92; i=np.nonzero(q>q.max()*.01)[0]; x=fade(x[max(0,i[0]-600):i[-1]+1],.004,.08); T_[key]=[round(pos,3),round(len(x)/SR,3)]; x=np.pad(x,(0,int(.08*SR))); parts.append(x); pos+=len(x)/SR
    z=np.concatenate(parts); sf.write(f'/tmp/au/out/voice-{area}.wav',z,SR,subtype='PCM_16'); subprocess.run(['ffmpeg','-y','-v','error','-i',f'/tmp/au/out/voice-{area}.wav','-ac','1','-c:a','libmp3lame','-b:a','72k',f'/tmp/au/out/voice-{area}.mp3'],check=True); tab[area]=T_; print(area,len(T_),'lines',round(pos,1),'s')
json.dump(tab,open('/tmp/au/out/voice.json','w'),separators=(',',':'))
