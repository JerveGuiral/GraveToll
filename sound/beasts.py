"""Creature voices: human vowels from the speech model, dropped in pitch, roughened and breathed on. Many takes are made and the sound recognizer keeps the ones that read as living throats"""
import sys,json,pickle
from fx import *
from ear import tag
import itertools
def deepx(x,semi,keep=.5):
    y=pit(x,semi); r=(len(x)/len(y))**keep
    if abs(r-1)<.03: return y
    W=1764;H=W//2;w=np.hanning(W);out=np.zeros(int(len(y)*r)+W*3);o=0;pos=0;prev=None;xx=np.pad(y,(W,W*3))
    while pos<len(y)+W and o+W<len(out):
        s=int(pos);b=0
        if prev is not None: c=xx[s:s+H+600]; b=int(np.argmax(np.correlate(c,prev[:H],'valid'))) if len(c)>H else 0
        g=xx[s+b:s+b+W]
        if len(g)<W: break
        out[o:o+W]+=g*w; prev=xx[s+b+H:s+b+H+W]; o+=H; pos+=H/r
    return out[:o+H][int(W*r*.5):]
def grow(x,rough,rate,breath,drive,seed):
    r=np.random.RandomState(seed); n_=len(x); t=np.arange(n_)/SR; m=int(t[-1]*30)+4; ph=np.cumsum(rate*(1+.35*np.interp(t,np.linspace(0,t[-1],m),r.randn(m))))/SR
    am=1-rough*(.5+.5*np.sin(2*np.pi*ph))**2; e_=np.convolve(np.abs(x),np.ones(900)/900,'same'); nz=bp(r.randn(n_),350,5500); y=pk(x)*am+breath*pk(nz*e_)*(1-.4*rough*(ph%1>.5)); return drv(y,drive)
def trim(x,th=.05): i=np.nonzero(np.convolve(np.abs(x),np.ones(400)/400,'same')>th*np.abs(x).max())[0]; return x[i[0]:i[-1]+1]
P={'n':['ɡɹˈʌːːː','ˈʌːːɹ','mˈʌːː','ˈɔːːɹ','ˈɑːːːɹ','hˈɔːːː'],'a':['ˈɑːːɹ','hɹˈɑː','ɡɹˈɑː','jˈɑːː','ˈɛːɹɡ','ɹˈɑːː'],'h':['ˈʌɡ','ˈɑː','ˈʊh','ˈɜːh','ˈʌh'],'d':['ˈɑːːːʌːː','ˈʌːːːɹ','ˈɑːːʊːː','ˈɔːːːh','nˈoːːː']}
LEN={'n':(.6,1.3),'a':(.3,.75),'h':(.16,.34),'d':(.6,1.3)}
GOOD={'Groan':1.,'Grunt':1.,'Growling':1.2,'Roar':1.2,'Wail, moan':1.,'Screaming':.8,'Yell':.8,'Shout':.6,'Whimper':.7,'Snarl':1.2,'Breathing':.3,'Gasp':.6,'Sigh':.4,'Scream':.8,'Pant':.3,'Battle cry':.8,'Hiss':.4,'Whimper (dog)':.8,'Bark':1.2,'Dog':.8,'Howl':1.,'Canidae, dogs, wolves':1.,'Crying, sobbing':.8,'Bleat':1.,'Goat':1.,'Sheep':1.,'Pig':.3,'Snort':.4,'Roaring cats (lions, tigers)':1.2,'Cattle, bovinae':.5,'Moo':.4,'Monster':1,'Choir':.8,'Baby cry, infant cry':.2,'Animal':.4,'Wild animals':.6}
BAD={'Fart':1.5,'Buzz':1.,'Chainsaw':1.,'Vehicle':.7,'Accelerating, revving, vroom':.8,'Engine':.7,'Car':.5,'Music':.5,'Synthesizer':1.,'Speech':.55,'Speech synthesizer':.8,'Quack':1.,'Duck':.8,'Snoring':.6,'Oink':.6,'Burping, eructation':1.,'Male speech, man speaking':.7,'Female speech, woman speaking':.7,'Electronic music':1.,'Boing':1,'Toilet flush':1,'Throat clearing':.4,'Cough':.3,'Hiccup':.8}
import sherpa_onnx as so; C='asr/sherpa-onnx-ced-small-audio-tagging-2024-04-19/'
tg=so.AudioTagging(so.AudioTaggingConfig(model=so.AudioTaggingModelConfig(ced=C+'model.onnx',num_threads=1),labels=C+'class_labels_indices.csv',top_k=60))
def score(y,fav={}):
    z=np.pad(y,(0,12000)); z=np.tile(z,max(1,int(2.2*SR/len(z)))); s=tg.create_stream(); s.accept_waveform(16000,resample_poly(pk(z)*.7,160,441).astype(np.float32)); q=0; top=[]
    for e_ in tg.compute(s): q+=GOOD.get(e_.name,0)*e_.prob*(2.5 if e_.name in fav else 1)-BAD.get(e_.name,0)*e_.prob; top.append((e_.name,round(e_.prob,2)))
    return q,top[:3]
# voice, pitch drop, roughness, growl rate, breath, drive, favourite labels
K={'drowned':(['am_michael','am_adam'],(-3,-6),(.35,.6),(28,46),(.25,.6),(1.6,2.6),{'Groan'}),
'reedback':(['am_onyx','bm_lewis'],(-6,-9),(.35,.6),(24,38),(.2,.5),(2,3),{'Growling','Grunt'}),
'wick':(['bm_fable','am_puck'],(0,-3),(.3,.55),(34,55),(.4,.9),(1.6,2.6),{'Wail, moan','Screaming'}),
'netter':(['am_echo','bm_daniel'],(-2,-5),(.35,.6),(28,46),(.25,.6),(1.6,2.6),{'Grunt'}),
'tidedead':(['am_liam','bm_george'],(-4,-7),(.3,.5),(22,34),(.6,1.2),(1.6,2.4),{'Groan','Gasp'}),
'moorman':(['am_onyx','am_fenrir'],(-8,-12),(.35,.6),(20,34),(.25,.5),(2,3.2),{'Growling','Roar'}),
'crawler':(['bf_lily','am_santa'],(3,8),(.4,.7),(40,70),(.7,1.4),(2,3.2),{'Hiss','Screaming'}),
'frozen':(['bm_george','bf_emma'],(-3,-6),(.2,.4),(26,40),(.8,1.5),(1.4,2.2),{'Wail, moan','Groan','Gasp'}),
'cragram':(['am_santa','zm_yunjian'],(-3,-7),(.5,.8),(22,32),(.2,.5),(2,3.2),{'Bleat','Goat','Sheep','Growling'}),
'quarrier':(['am_onyx','am_santa'],(-10,-14),(.3,.55),(18,30),(.25,.5),(2.2,3.4),{'Roar','Growling'}),
'stoker':(['bm_lewis','am_fenrir'],(-7,-11),(.4,.65),(22,36),(.4,.8),(2.4,3.6),{'Roar','Growling'}),
'cinder':(['bf_lily','am_puck'],(4,8),(.3,.5),(40,60),(.4,.8),(1.8,2.8),{'Screaming','Yell'}),
'strawman':(['bm_fable','bm_daniel'],(-2,-4),(.2,.4),(30,50),(1.4,2.6),(1.3,2),{'Hiss','Sigh','Breathing','Gasp'}),
'fenhound':(['am_fenrir','am_onyx'],(-2,-7),(.5,.8),(26,44),(.3,.7),(2.4,3.6),{'Growling','Bark','Dog','Canidae, dogs, wolves','Howl'}),
'mourner':(['bf_isabella','bf_lily'],(0,3),(.0,.25),(30,50),(.3,.7),(1.2,1.9),{'Wail, moan','Crying, sobbing','Whimper'}),
'choir':(['bf_emma','bm_george'],(-2,-5),(.0,.2),(26,40),(.4,.8),(1.2,1.8),{'Choir','Wail, moan'}),
'pallbearer':(['am_onyx','bm_lewis'],(-9,-13),(.3,.55),(18,30),(.3,.6),(2,3),{'Groan','Growling'}),
'boss':(['am_onyx','am_fenrir'],(-9,-13),(.4,.65),(20,34),(.3,.6),(2.6,3.6),{'Roar','Growling'})}
if __name__=='__main__':
    TRY=int(sys.argv[1]) if len(sys.argv)>1 else 70; best={}; r=np.random.RandomState(3)
    for k,(vs,ps,ro,ra,br,dr,fav) in K.items():
        for s in 'nahd':
            if k=='choir' : pass
            c=[]
            for i in range(TRY):
                ph=P[s][r.randint(len(P[s]))]; v=vs[r.randint(2)]; x=trim(say(ph,v,[.6,.75,.9,1.1][r.randint(4)],True)); a,b=LEN[s]; y=deepx(x,r.uniform(*sorted(ps)),r.uniform(0,.7)); 
                L=int(r.uniform(a,b)*SR); 
                if len(y)>L: st=0 if s!='n' else r.randint(max(1,min(len(y)-L,2500))); y=y[st:st+L]
                bend=r.uniform(-4,2) if s=='d' else r.uniform(-1.5,2.5); rr=2**(np.linspace(0,1,len(y))**1.5*bend/12); y=np.interp(np.minimum(np.cumsum(rr)-1,len(y)-1),np.arange(len(y)),y); y=trim(y,.02)
                y=fade(grow(y,r.uniform(*ro),r.uniform(*ra),r.uniform(*br),r.uniform(*dr),i),.012,.35*len(y)/SR); y=hp(y,75); q,top=score(y,fav); c.append((q,i,y,top))
            c.sort(key=lambda z:-z[0]); best[f'{k}-{s}']=[z[2] for z in c[:3]]; print(k,s,round(c[0][0],2),c[0][3],'|',round(c[1][0],2),c[1][3],flush=True)
    pickle.dump(best,open('/tmp/au/beasts.pkl','wb'))
