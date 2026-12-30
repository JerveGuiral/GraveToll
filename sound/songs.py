"""The Gravetoll score: every tune here was written for the game. usage: songs.py [name ...]"""
import sys
from kit import *
CH={'':(0,4,7),'m':(0,3,7),'s':(0,5,7)}
def chd(c):
    m=re.match(r'([A-G][#b]?)(m|s)?$',c); return n(m[1]+'0')%12,CH[m[2] or '']
def near(pc,lo): return lo+(pc-lo)%12
def bars(txt,b): return [(c,i*b) for i,c in enumerate(txt.replace('|',' ').split())]
def pad(cs,b,lo,vel=62,voices=3,leg=1.02):
    o=[];merge=[]
    for c,t in cs:
        if merge and merge[-1][0]==c and (t/b)%4: merge[-1][2]+=b
        else: merge.append([c,t,b])
    for c,t,d in merge:
        r,iv=chd(c); ks=sorted(near((r+i)%12,lo) for i in iv)
        if voices>3: ks.append(ks[0]+12)
        o+=[(t,d*leg,k,vel) for k in ks[:voices]]
    return o
def arp(cs,b,lo,pat,step,vel=66,leg=1.6,acc=()):
    o=[]
    for c,t in cs:
        r,iv=chd(c); ks=sorted(near((r+i)%12,lo) for i in iv); ks=ks+[k+12 for k in ks]+[k+24 for k in ks]
        for i,p in enumerate(pat):
            if p is not None and i*step<b: o.append((t+i*step,step*leg,ks[p],vel+(12 if i in acc else 0)))
    return o
def bass(cs,b,lo,pat,vel=84):
    """pat: (beat, len, step) step 0 root, 5 fifth, 12 octave"""
    o=[]
    for c,t in cs:
        r=near(chd(c)[0],lo); o+=[(t+a,d,r+{0:0,5:7,12:12,1:1,3:3,-5:-5,10:10}[s],vel+(10 if a==0 else 0)) for a,d,s in pat]
    return o
def rep(pat,b,nb,skip=()): return [((p[0] if isinstance(p,tuple) else p)+i*b,(p[1] if isinstance(p,tuple) else 1)) for i in range(nb) if i not in skip for p in pat]
def cut(ev,a,z): return [e for e in ev if a<=e[0]<z]
class Mix:
    def __init__(s,bpm,beats,ir): s.b,s.n,s.ir=bpm,beats,ir; N=int(round(beats*60/bpm*SR)); s.dry=np.zeros((N,2)); s.wet=np.zeros((N,2))
    def add(s,ev,prog,db,p=0,send=.3,lo=None,hi=None,bank=0,hum=.012,vh=5,drive=0,double=0):
        if not ev: return s
        x=play(ev,prog,s.b,s.n,bank,hum,vh)
        if double: x=x*.6+pan(play(ev,prog,s.b,s.n,bank,hum*1.8,vh+4),.5)*.35+pan(play(ev,prog,s.b,s.n,bank,hum*2,vh+4),-.5)*.35
        return s.raw(x,db,p,send,lo,hi,drive)
    def raw(s,x,db,p=0,send=.3,lo=None,hi=None,drive=0):
        if drive: x=sat(x/max(1e-6,np.abs(x).max())*drive,1)
        if lo or hi: x=wrapf(lambda y:eq(y,lo,hi),x)
        a=np.abs(x).max(1); lv=np.sqrt((x[a>.02*a.max()]**2).mean()) if a.max()>0 else 1  # loudness while it plays
        x=pan(x*10**(db/20)/lv,p); s.dry+=x*(1-send*.4); s.wet+=x*send; return s
    def out(s,lv,drive=1.1):
        w=wrapf(lambda y:eq(y,180,7000),rev(s.wet,s.ir)); x=s.dry+w*.9; x=x+wrapf(lambda y:eq(y,3200,None,1),x)*1.1; x=wrapf(lambda y:comp(eq(y,32),.22,2.2),x); x=sat(x,drive); return limit(norm(x,10**(lv/20)),.86)
S={}
def song(f): S[f.__name__]=f; return f
def two(name,calm,fight,lc=-22,lf=-18.5): save(calm.out(lc),name); save(fight.out(lf,1.25),name+'-b')
# ---------------------------------------------------------------- title and map: The Toll House
@song
def title():
    B=4;T=16; cs=bars('Dm Dm Bb Bb Gm Dm As A Dm F C Gm Bb Gm A A',B); m=Mix(66,B*T,HALL)
    t=mel('A3:3 F3:1 | E3:1 F3:1 D3:2 | D3:2 F3:1 Bb3:1 | A3:1 G3:1 F3:2 | G3:3 Bb3:1 | A3:2 F3:2 | E3:3 D3:1 | C#3:4 | D4:3 C4:1 | A3:2 C4:2 | G3:3 E3:1 | Bb3:2 D4:2 | F4:3 D4:1 | D4:1 C4:1 Bb3:2 | A3:2 C#4:2 | E4:3 -:1',0,84)
    m.add(t,42,-19,-.15,.45,hi=5200); m.add([(a,d,k+12,v-22) for a,d,k,v in cut(t,32,64)],48,-27,.25,.6)
    m.add(pad(cs,B,50,56),48,-27,.1,.5,hi=4200); m.add(cut(pad(cs,B,57,60),32,64),52,-29,0,.7,hi=5000)
    m.add(arp(cs,B,57,(0,1,2,3,4,3,2,1),.5,54,2.4,(0,)),46,-26,.35,.5); m.add(bass(cs,B,33,[(0,3.9,0)],70),43,-25,0,.3)
    m.raw(hits(tolling(146.8),[(0,1),(32,1)],66,B*T),-22,-.1,.7); m.raw(hits(tolling(110),[(8,.8),(40,.8),(56,.8)],66,B*T),-25,.2,.7); m.raw(hits(tolling(293.7,2),[(2,.6),(34,.6),(60,.5)],66,B*T),-30,.4,.8)
    save(m.out(-20.5),'title')
# ---------------------------------------------------------------- Stiltmere: a rowing song that lost its rowers (6/8)
@song
def stilt():
    B=6;T=32;q=186; cs=bars('Dm Dm C C Dm Am Dm Dm | Dm Dm C C F C Dm Dm | F F C C Gm Dm A A | F C Gm Dm Gm Am Dm Dm',B); c=Mix(q,B*T,HALL); f=Mix(q,B*T,HALL)
    t=mel('D4:2 F4:1 A4:3 | G4:2 F4:1 D4:3 | E4:2 G4:1 C5:3 | B4:1 A4:1 G4:1 E4:3 | D4:2 F4:1 A4:2 D5:1 | C5:2 A4:1 E4:3 | F4:2 E4:1 D4:3 | D4:5 -:1 |'
          'D4:2 F4:1 A4:3 | D5:2 C5:1 A4:3 | G4:2 E4:1 C4:3 | E4:1 F4:1 G4:1 E4:3 | F4:2 A4:1 C5:3 | E5:2 C5:1 G4:3 | A4:1 G4:1 F4:1 E4:2 C4:1 | D4:6 |'
          'A4:3 C5:3 | F5:4 E5:1 C5:1 | G4:3 C5:3 | E5:4 D5:1 C5:1 | Bb4:3 D5:3 | A4:3 F4:3 | E4:3 A4:3 | C#5:6 |'
          'C5:2 A4:1 F4:3 | G4:2 E4:1 C4:3 | D4:2 G4:1 Bb4:3 | A4:2 F4:1 D4:3 | G4:1 A4:1 Bb4:1 D5:3 | C5:2 B4:1 A4:3 | F4:2 E4:1 D4:3 | D4:6',0,82)
    c.add(cut(t,0,96)+cut(t,144,192),78,-23,.2,.6,hi=5000); c.add(cut(t,96,144),110,-24,-.2,.5,hi=4800)
    c.add(arp(cs,B,50,(0,2,3,4,3,2),1,60,2.2,(0,3)),15,-25,.3,.4); c.add(pad(cs,B,45,55),21,-29,-.3,.5,hi=2600); c.add(bass(cs,B,38,[(0,5.8,0)],66),42,-24,0,.4)
    c.raw(hits(tolling(146.8),[(0,1),(96,.8)],q,B*T),-28,0,.8)
    f.add(t,40,-21,-.2,.35,hi=7000,double=1); f.add([(a,d,k-12,v) for a,d,k,v in t],48,-25,.25,.4)
    f.add(bass(cs,B,38,[(0,.6,0),(1,.45,0),(2,.45,5),(3,.6,0),(4,.45,0),(5,.45,5)],92),42,-20.5,.05,.25,hum=.006); f.add(bass(cs,B,26,[(0,1.4,0),(3,1.2,0)],96),43,-21,0,.2)
    f.add(arp(cs,B,62,(0,2,3,4,3,2),1,78,1.3,(0,3)),105,-27,.45,.2); f.raw(hits(boom(54,.45),rep([(0,1),(3,.8),(5,.55)],B,T),q,B*T),-18,0,.3); f.raw(hits(boom(110,.16,.8),rep([(1,.4),(2,.6),(4,.4),(5,.6)],B,T),q,B*T),-25,.25,.3); f.add([(b,1,54,v) for b,v in rep([(0,60),(2,40),(3,70),(5,44)],B,T)],54,-60)
    two('stilt',c,f)
# ---------------------------------------------------------------- Drowned Causeway: the tide keeps coming (C phrygian)
@song
def causeway():
    B=4;T=24;q=100; cs=bars('Cm Cm Db Db Cm Cm Bbm Cm | Ab Ab Fm Fm Db Db G G | Cm Db Cm Bbm Ab Fm Db G',B); c=Mix(q,B*T,CAVE); f=Mix(q,B*T,HALL)
    t=mel('C4:3 Eb4:1 | G4:3 F4:1 | F4:2 Db4:2 | Ab3:3 Bb3:1 | C4:2 G3:2 | Eb4:2 D4:1 C4:1 | Db4:2 F4:2 | Eb4:4 | Ab4:3 G4:1 | Eb4:2 C4:2 | F4:3 G4:1 | Ab4:2 F4:2 | F4:2 Ab4:2 | Db5:3 C5:1 | B4:3 G4:1 | D4:4 |'
          'C5:3 G4:1 | Ab4:2 F4:2 | G4:3 Eb4:1 | F4:2 Db4:2 | C4:2 Eb4:2 | Ab4:2 F4:2 | F4:2 Eb4:1 Db4:1 | D4:2 B3:2',0,84)
    c.add(cut([(a,d,k+12,v) for a,d,k,v in t],0,96),75,-24,.25,.7,hi=5200); c.add(pad(cs,B,48,58),52,-26,0,.6,hi=3400); c.add(pad(cs,B,55,48),44,-29,-.25,.5,hi=4200); c.add(bass(cs,B,36,[(0,3.9,0)],74),43,-23,0,.4); c.add(arp(cs,B,72,(None,4,None,2,None,3,None,1),.5,46,3),11,-31,.5,.7)
    f.add(t,60,-20.5,.15,.4,double=1); f.add([(a,d,k-12,v) for a,d,k,v in t],57,-22,-.25,.35); f.add(pad(cs,B,60,80),44,-23,.1,.4)
    f.add(bass(cs,B,36,[(i*.5,.4,0 if i%4!=3 else 5) for i in range(8)],94),48,-21.5,0,.25,hum=.006); f.add(bass(cs,B,24,[(0,1.4,0),(1.5,1.4,0),(3,.9,5)],98),43,-20,0,.2)
    f.raw(hits(boom(48,.55),rep([(0,1),(1.5,.8),(3,.7)],B,T),q,B*T),-17.5,0,.35); f.raw(hits(boom(92,.2,.7),rep([(i*.25,.25+.5*((i%8)/8)) for i in range(16)],B,T,range(0,24,2)),q,B*T),-26,-.2,.35); f.raw(hits(boom(130,.12,1),rep([(2,.9),(3.5,.5),(3.75,.7)],B,T),q,B*T),-25,.3,.3)
    two('causeway',c,f)
# ---------------------------------------------------------------- Bellfounder's Crag: hammers in the snow
@song
def crag():
    B=4;T=24;q=92; cs=bars('Em Em C D Em G Am B | Em C G D Am Em C B | C D Em Em Am C B B',B); c=Mix(q,B*T,HALL); f=Mix(q,B*T,HALL)
    t=mel('E4:3 G4:1 | B4:4 | C5:2 G4:2 | A4:3 F#4:1 | G4:2 E4:2 | D4:2 G4:2 | A4:2 C5:2 | B4:4 | E5:3 D5:1 | C5:2 G4:2 | B4:3 D5:1 | A4:2 F#4:2 | C5:2 E5:2 | B4:3 G4:1 | E4:2 G4:2 | F#4:2 D#4:2 |'
          'G4:3 E4:1 | A4:3 F#4:1 | B4:2 E5:2 | B4:4 | C5:2 A4:2 | G4:2 E4:2 | F#4:3 A4:1 | B4:4',0,84)
    c.add(t,60,-23,.1,.6,hi=3600); c.add(pad(cs,B,52,54),48,-26,-.2,.5,hi=4000); c.add(arp(cs,B,64,(0,3,2,4,3,5,2,4),.5,50,2.4),46,-28,.4,.5); c.add(bass(cs,B,28,[(0,3.9,0)],72),43,-24,0,.3)
    c.raw(hits(clang(620,.6,3),rep([(2,.8)],B,T)+rep([(3.5,.45)],8,12),q,B*T),-31,-.45,.8); c.raw(hits(tolling(82.4*2),[(0,1),(32,.9),(64,.9)],q,B*T),-27,.2,.8)
    f.add(t,61,-21,.1,.35,double=1); f.add([(a,d,k-12,v+6) for a,d,k,v in t],57,-22,-.2,.35); f.add(pad(cs,B,59,84),52,-23.5,0,.5)
    f.add(bass(cs,B,40,[(0,.4,0),(.5,.2,0),(.75,.2,0),(1,.4,5),(1.5,.4,0),(2,.4,0),(2.5,.2,0),(2.75,.2,0),(3,.4,12),(3.5,.4,5)],94),48,-21,.15,.25,hum=.005); f.add(bass(cs,B,28,[(0,.9,0),(1,.9,0),(2,.9,0),(3,.9,5)],98),43,-20,0,.2)
    f.raw(hits(clang(520,.35,4),rep([(1,1),(3,1)],B,T),q,B*T),-23,-.25,.4); f.raw(hits(clang(780,.25,5),rep([(2.5,.5),(3.75,.6)],B,T),q,B*T),-29,.4,.4)
    f.raw(hits(boom(50,.5),rep([(0,1),(.75,.6),(2,.9),(2.75,.6)],B,T),q,B*T),-17.5,0,.3); f.raw(hits(boom(100,.2,.7),rep([(1,.8),(3,.8),(3.5,.5)],B,T),q,B*T),-23.5,.1,.3)
    two('crag',c,f)
# ---------------------------------------------------------------- Lamp-oil Works: a lullaby under the machines
@song
def works():
    B=4;T=32;q=116; cs=bars('Fm Fm Gb Gb Fm Fm Eb C | Fm Fm Gb Gb Bbm Db C C | Db Db Ab Ab Gb Gb C C | Fm Gb Fm Eb Db Gb C C',B); c=Mix(q,B*T,HALL); f=Mix(q,B*T,YARD)
    t=mel('C5:2 Ab4:2 | F4:3 G4:1 | Gb4:2 Bb4:2 | Db5:4 | C5:2 Ab4:2 | F4:2 C5:2 | Bb4:2 G4:2 | E4:4 | C5:2 Ab4:2 | F4:2 Ab4:2 | Gb4:2 Bb4:2 | Db5:2 Gb5:2 | F5:2 Db5:2 | Ab4:2 F4:2 | E4:2 G4:2 | C5:4 |'
          'F5:3 Ab4:1 | Db5:4 | Eb5:3 C5:1 | Ab4:4 | Db5:3 Bb4:1 | Gb4:4 | E4:2 G4:2 | Bb4:4 | C5:2 F4:2 | Db5:2 Bb4:2 | Ab4:2 C5:2 | Bb4:2 G4:2 | F4:2 Ab4:2 | Gb4:2 Bb4:2 | G4:2 E4:2 | C4:4',0,80)
    m=[.0,1.5,3]
    c.add([(a,d,k+12,v) for a,d,k,v in t],10,-24,.2,.6); c.add(pad(cs,B,48,54),20,-29,-.2,.5,hi=2200); c.add(bass(cs,B,29,[(0,1.2,0),(1.5,1.2,0),(3,.8,0)],80),70,-24,0,.25); c.add(pad(cs,B,53,50),44,-29,.25,.5,hi=3600)
    c.raw(hits(clang(300,.35,7,.6),rep([(0,.8),(1.5,.5),(3,.6)],B,T),q,B*T),-31,.4,.5); c.raw(hits(boom(46,.4,.1),rep([(0,1),(1.5,.6)],B,T),q,B*T),-25,0,.3)
    f.add([(a,d,k-12,v+8) for a,d,k,v in t],57,-20.5,.15,.3,double=1); f.add(t,48,-24,-.25,.35)
    f.add(bass(cs,B,29,[(a,.32,s) for a,s in((0,0),(.5,0),(1,0),(1.5,3),(2,0),(2.5,0),(3,5),(3.5,0))],104),30,-22.5,-.35,.12,lo=90,hi=4200,hum=.007); f.add(bass(cs,B,29,[(a,.32,s) for a,s in((0,0),(.5,0),(1,0),(1.5,3),(2,0),(2.5,0),(3,5),(3.5,0))],100),29,-23,.35,.12,lo=90,hi=4200,hum=.009)
    f.add(bass(cs,B,29,[(0,.45,0),(.5,.45,0),(1,.45,0),(1.5,.45,3),(2,.45,0),(2.5,.45,0),(3,.45,5),(3.5,.45,0)],100),34,-21,0,.08)
    f.raw(hits(clang(340,.3,8),rep([(0,.9),(1.5,.7),(3,.9)],B,T),q,B*T),-24,-.3,.3); f.raw(hits(clang(700,.18,9),rep([(1,.6),(2.5,.7),(3.5,.5)],B,T),q,B*T),-28,.35,.3)
    f.raw(hits(boom(52,.35),rep([(0,1),(1.5,.8),(2.5,.7),(3,.8)],B,T),q,B*T),-17.5,0,.2); f.raw(hits(boom(170,.12,1.4),rep([(1,1),(3,1)],B,T),q,B*T),-21,0,.35)
    two('works',c,f)
# ---------------------------------------------------------------- Whispering Reeds: a harvest waltz for the dead (3/4)
@song
def reeds():
    B=3;T=48;q=162; cs=bars('Am Am E E Am Am Dm E | Am Am G C F Dm E Am | C C G G Am Am E E | F C Dm Am Bb Am E E | Am Dm Am E Am F Dm E | Am G F E Dm E Am Am',B); c=Mix(q,B*T,HALL); f=Mix(q,B*T,YARD)
    t=mel('E5:1 C5:1 A4:1 | E5:2 F5:1 | E5:1 D5:1 B4:1 | G#4:3 | A4:1 C5:1 E5:1 | A5:2 G5:1 | F5:1 D5:1 A4:1 | B4:3 | E5:1 C5:1 A4:1 | A5:2 E5:1 | G5:1 D5:1 B4:1 | E5:2 C5:1 | A4:1 C5:1 F5:1 | D5:2 F5:1 | E5:1 D5:1 G#4:1 | A4:3 |'
          'G5:2 E5:1 | C5:3 | D5:2 B4:1 | G4:3 | C5:1 D5:1 E5:1 | A5:2 E5:1 | G#5:2 E5:1 | B4:3 | A5:2 F5:1 | G5:2 E5:1 | F5:1 E5:1 D5:1 | E5:2 C5:1 | D5:1 F5:1 Bb5:1 | A5:2 E5:1 | G#5:1 B5:1 G#5:1 | E5:3 |'
          'A5:1 G5:1 E5:1 | F5:1 D5:1 A4:1 | C5:1 E5:1 A5:1 | G#5:3 | A5:1 E5:1 C5:1 | F5:1 C5:1 A4:1 | D5:1 F5:1 A5:1 | B5:3 | C6:1 B5:1 A5:1 | B5:1 G5:1 D5:1 | A5:1 F5:1 C5:1 | G#4:1 B4:1 E5:1 | F5:1 E5:1 D5:1 | E5:1 D5:1 G#4:1 | A4:3 | A4:2 -:1',0,82)
    c.add([(a,d,k-12,v) for a,d,k,v in t],68,-23.5,.2,.5,hi=4800); c.add(bass(cs,B,33,[(0,.8,0)],80),45,-23,0,.35); c.add([(t0+b,.4,k,58) for cc,t0 in cs for b in(1,2) for k in sorted(near((chd(cc)[0]+i)%12,57) for i in chd(cc)[1])],45,-26,-.25,.4); c.add(pad(cs,B,52,46),44,-30,.3,.5,hi=3600); c.add(arp(cs,B,69,(4,None,2,None,3,None),.5,44,2.6),46,-31,.5,.6)
    f.add(t,40,-20,-.2,.3,hi=8000,double=1); f.add([(a,d,k-12,v) for a,d,k,v in t],110,-24,.3,.3)
    f.add(bass(cs,B,45,[(0,.5,0),(1,.35,5),(1.5,.35,5),(2,.35,12),(2.5,.35,5)],92),42,-21,.1,.2,hum=.006); f.add(bass(cs,B,33,[(0,1,0),(2,.8,5)],98),43,-20.5,0,.2)
    f.add(arp(cs,B,57,(0,2,3,2,4,2),.5,80,1.1,(0,)),105,-26,.45,.15); f.add([(t0+b,.4,k,80) for cc,t0 in cs for b in(1,2) for k in sorted(near((chd(cc)[0]+i)%12,57) for i in chd(cc)[1])],48,-25,-.3,.25)
    f.raw(hits(boom(58,.35),rep([(0,1),(2.5,.6)],B,T),q,B*T),-18,0,.25); f.raw(hits(boom(140,.12,1),rep([(1,.7),(2,.8)],B,T),q,B*T),-23,.2,.3); f.raw(hits(clang(1900,.08,11),rep([(.5,.4),(1,.8),(1.5,.4),(2,.8)],B,T),q,B*T),-33,.4,.3)
    two('reeds',c,f)
# ---------------------------------------------------------------- Sunken Chapel: the choir under the lake; the Sexton takes the same hymn for his fight
HYMN='D4:4 | G4:2 A4:2 | Bb4:3 A4:1 | G4:4 | Eb4:2 G4:2 | C5:4 | A4:3 G4:1 | F#4:4 | D5:3 C5:1 | Bb4:2 F4:2 | A4:3 C5:1 | G4:2 Eb4:2 | G4:2 Bb4:2 | D5:4 | C5:2 Eb5:2 | D5:4 | Bb4:2 G4:2 | A4:2 C5:2 | Bb4:2 G4:2 | F#4:2 A4:2'
HCH='Gm Gm Eb Eb Cm Cm D D | Gm Bb F Cm Eb Gm Cm D | Eb F Gm D'
@song
def chapel():
    B=4;T=20;q=76; cs=bars(HCH,B); c=Mix(q,B*T,CAVE); f=Mix(q,B*T,HALL); t=mel(HYMN,0,82)
    c.add(t,52,-22,0,.7,hi=5200); c.add(pad(cs,B,43,56),19,-26,.1,.6,hi=2600); c.add(bass(cs,B,31,[(0,3.95,0)],70),43,-25,0,.4); c.add(arp(cs,B,74,(None,None,4,None,None,None,2,None),.5,44,4),98,-32,.45,.8,hi=6000)
    c.raw(hits(tolling(98,4),[(0,1),(32,1),(64,.8)],q,B*T),-24,0,.8)
    f.add(t,52,-21,0,.5); f.add([(a,d,k-12,v+6) for a,d,k,v in t],57,-22.5,.2,.35); f.add(pad(cs,B,43,80),19,-25,-.1,.4,hi=4200)
    f.add(arp(cs,B,55,(0,2,1,2,3,2,1,2,0,2,1,2,3,2,1,2),.25,88,.9,(0,4,8,12)),48,-21.5,-.2,.25,hum=.005); f.add(bass(cs,B,43,[(i*.5,.4,0) for i in range(8)],96),42,-22,.2,.2,hum=.005); f.add(bass(cs,B,31,[(0,1.9,0),(2,1.9,5)],96),43,-21,0,.2)
    f.raw(hits(boom(46,.6),rep([(0,1),(1.5,.7),(2,.9),(3.5,.7)],B,T),q,B*T),-17.5,0,.35); f.raw(hits(boom(104,.2,.7),rep([(1,.9),(2.75,.5),(3,.9)],B,T),q,B*T),-22.5,.1,.35); f.raw(hits(tolling(98,3),[(0,1),(32,1),(64,1)],q,B*T),-22,0,.5)
    two('chapel',c,f)
@song
def crail():
    B=4;T=40;q=138; hc=[]
    cs=bars(' '.join(x for c in HCH.replace('|','').split() for x in(c,c)),B); t=[(a*2,d*2,k,v+8) for a,d,k,v in mel(HYMN,0,84)]; f=Mix(q,B*T,HALL)
    g=[(0,.4,0),(.5,.2,0),(.75,.2,0),(1,.4,0),(1.5,.2,0),(1.75,.2,0),(2,.4,0),(2.5,.2,0),(2.75,.2,0),(3,.4,3),(3.5,.4,-5)]
    f.add(t,52,-20,0,.45); f.add([(a,d,k-12,v) for a,d,k,v in t],57,-21,.2,.3,double=1); f.add(pad(cs,B,43,92),19,-22.5,0,.35,hi=5000)
    r=bass(cs,B,31,g,108); f.add(r,30,-22.5,-.6,.08,lo=85,hi=4600,hum=.006); f.add(r,30,-22.5,.6,.08,lo=85,hi=4600,hum=.01); f.add([(a,d,k+7,v) for a,d,k,v in r],30,-26,0,.08,lo=120,hi=4200); f.add(bass(cs,B,31,[(i*.5,.45,0) for i in range(8)],104),34,-20.5,0,.05)
    f.add(arp(cs,B,55,(0,2,1,2,3,2,1,2,0,2,1,2,3,2,4,3),.25,96,.9,(0,4,8,12)),48,-23,.25,.2,hum=.005)
    f.raw(hits(boom(55,.22),rep([(0,1),(.75,.6),(1.5,.6),(2,.95),(2.75,.6),(3.5,.7)],B,T),q,B*T),-18,0,.1); f.raw(hits(boom(185,.13,1.8),rep([(1,1),(3,1)],B,T),q,B*T),-20,0,.35); f.raw(hits(clang(2300,.12,12),rep([(i,.7) for i in range(4)],B,T),q,B*T),-31,.35,.2); f.raw(hits(tolling(98,3),[(i*32,1) for i in range(5)],q,B*T),-21,0,.5); f.raw(hits(boom(44,.7),[(i*16,1) for i in range(10)],q,B*T),-21,0,.5)
    save(f.out(-17.5,1.35),'crail')
# ---------------------------------------------------------------- the other bosses
@song
def boss():
    B=4;T=40;q=148; cs=bars('Dm Dm Dm Eb Dm Dm Bb A | Dm Bb C Dm Gm Bb A A | Dm Dm Dm Eb Dm Dm Bb A | Bb C Dm F Gm Dm Eb A | Dm Eb Dm Eb Gm Eb A A',B); f=Mix(q,B*T,HALL)
    a='D4:3 F4:1 | F4:2 D4:2 | E4:3 G4:1 | A4:4 | Bb4:3 A4:1 | G4:1 F4:1 D4:2 | E4:2 G4:2 | C#5:4'; h='D5:4 | E5:4 | F5:3 E5:1 | C5:4 | D5:3 C5:1 | A4:4 | G4:2 Bb4:2 | A4:2 C#5:2'; z='D4:2 -:1 A3:1 | Bb3:2 G3:2 | D4:2 -:1 F4:1 | Eb4:2 Bb3:2 | G4:2 Bb4:2 | Eb5:2 Bb4:2 | A4:2 C#5:2 | E5:4'
    f.add(mel(a,32,98),61,-20,.1,.3,double=1); f.add(mel(a,32,96,tr=-12),57,-21,-.2,.3); f.add(mel(h,96,96),52,-19.5,0,.5); f.add(mel(h,96,92),48,-22,.2,.35); f.add(mel(z,128,96),61,-20,-.1,.35); f.add(mel(z,128,96,tr=-12),58,-22,.1,.25)
    f.add(cut(pad(cs,B,53,88),0,32)+cut(pad(cs,B,53,88),64,96),52,-24,0,.5); f.add(cut(pad(cs,B,57,84),32,160),44,-26,.25,.3)
    g=[(0,.22,0),(.5,.2,0),(.75,.2,0),(1,.22,0),(1.5,.2,0),(1.75,.2,0),(2,.22,0),(2.5,.2,0),(2.75,.2,0),(3,.4,3),(3.5,.4,1)]; w=[(0,1.9,0),(2,1.4,0),(3.5,.4,1)]
    r=cut(bass(cs,B,38,g,110),0,96)+cut(bass(cs,B,38,g,110),96,128)+cut(bass(cs,B,38,w,112),128,160)
    f.add(r,30,-21.5,-.65,.07,lo=80,hi=4600,hum=.005); f.add(r,30,-21.5,.65,.07,lo=80,hi=4600,hum=.01); f.add([(x,d,k+7,v) for x,d,k,v in cut(bass(cs,B,38,w,108),32,160)],29,-25,0,.1,lo=120,hi=4200); f.add([(x,d,k-12,v) for x,d,k,v in r],34,-20,0,.05)
    f.add(cut(arp(cs,B,62,(0,2,3,2,0,2,3,4,0,2,3,2,0,2,4,3),.25,92,.9,(0,8)),64,160),48,-24,-.25,.2,hum=.005)
    k1=rep([(0,1),(.75,.6),(1.5,.7),(2,.9),(2.75,.6),(3.5,.7)],B,32); k2=[(b+128,v) for b,v in rep([(0,1),(1.75,.8),(3.5,.8)],B,8)]
    f.raw(hits(boom(55,.22),k1+k2,q,B*T),-17.5,0,.1); f.raw(hits(boom(185,.13,1.8),rep([(1,1),(3,1)],B,32)+[(b+128,v) for b,v in rep([(2,1)],B,8)],q,B*T),-19.5,0,.35); f.raw(hits(clang(2300,.12,12),rep([(i*.5,.8 if i%2==0 else .45) for i in range(8)],B,T),q,B*T),-31,.35,.2)
    f.raw(hits(boom(46,.6),rep([(0,1)],8,20)+[(b,.7) for b in np.arange(156,160,.5)]+[(b,.7) for b in np.arange(28,32,.5)],q,B*T),-20.5,0,.5); f.raw(hits(clang(420,.6,13),[(0,1),(32,1),(64,1),(96,1),(128,1)],q,B*T),-23,0,.5)
    save(f.out(-17.5,1.35),'boss')
# ---------------------------------------------------------------- The Long Night
@song
def night():
    B=4;T=32;q=126; cs=bars('Bm Bm G A Bm D Em F# | G A Bm Bm Em G F# F# | Em Bm G D Em F# Bm Bm | Bm G D A Bm G Em F#',B); c=Mix(q,B*T,HALL); f=Mix(q,B*T,HALL)
    t=mel('B4:3 D5:1 | F#5:4 | G5:2 D5:2 | E5:3 C#5:1 | D5:2 B4:2 | A4:2 D5:2 | E5:2 G5:2 | F#5:4 | B4:2 D5:2 | C#5:2 E5:2 | D5:3 C#5:1 | B4:4 | G4:2 B4:2 | D5:3 B4:1 | A#4:2 C#5:2 | F#5:4 |'
          'G5:3 F#5:1 | D5:2 B4:2 | G5:2 B5:2 | A5:3 F#5:1 | E5:2 G5:2 | F#5:2 A#4:2 | B4:4 | -:4 | B4:1 C#5:1 D5:2 | B4:2 G4:2 | A4:2 F#5:2 | E5:4 | D5:1 E5:1 F#5:2 | G5:2 D5:2 | E5:2 G5:2 | F#5:2 C#5:2',0,82)
    c.add(t,8,-26,.3,.7); c.add(pad(cs,B,54,56),48,-25,0,.5,hi=4200); c.add(arp(cs,B,59,(0,1,2,3,2,1,2,1),.5,56,1.8,(0,)),46,-26,-.3,.5); c.add(bass(cs,B,35,[(0,3.9,0)],72),43,-24,0,.3); c.raw(hits(tolling(123.5),[(0,1),(64,1)],q,B*T),-25,0,.7)
    f.add(t,40,-21,-.15,.35,double=1); f.add([(a,d,k-12,v) for a,d,k,v in t],60,-21.5,.2,.35); f.add(pad(cs,B,59,84),52,-25,0,.5)
    f.add(arp(cs,B,47,(0,2,3,2,0,2,3,2,0,2,3,2,0,2,4,3),.25,90,.9,(0,4,8,12)),42,-22,.25,.2,hum=.005); f.add(bass(cs,B,35,[(i*.5,.42,0 if i!=7 else 5) for i in range(8)],98),43,-20.5,0,.15,hum=.005); f.add(bass(cs,B,35,[(0,.4,0),(1.5,.4,0),(3,.8,0)],100),30,-25,-.4,.1,lo=90,hi=3800)
    f.raw(hits(boom(52,.35),rep([(0,1),(1.5,.7),(2,.85),(3.5,.6)],B,T),q,B*T),-17.5,0,.25); f.raw(hits(boom(125,.15,.9),rep([(1,1),(3,1),(3.75,.5)],B,T),q,B*T),-21.5,.1,.3); f.raw(hits(boom(90,.18,.6),rep([(i*.25,.4) for i in range(16)],B,T,[i for i in range(32) if i%4!=3]),q,B*T),-24,-.25,.3)
    two('night',c,f)
# ---------------------------------------------------------------- The Saltpale: a caravan song in a scale that never settles
PT='D4:2 Eb4:.5 F#4:.5 G4:1 | A4:3 G4:.5 F#4:.5 | G4:1.5 F#4:.5 Eb4:1 F#4:1 | D4:4 | A4:2 Bb4:.5 A4:.5 G4:1 | F#4:2 G4:1 A4:1 | Bb4:1.5 A4:.5 G4:.5 F#4:.5 Eb4:1 | D4:4 | D5:2 C5:1 Bb4:1 | A4:3 Bb4:1 | G4:1 A4:.5 Bb4:.5 C5:1 Bb4:1 | A4:4 | Bb4:1.5 A4:.5 G4:1 F#4:1 | G4:2 Eb4:2 | F#4:1 Eb4:1 D4:.5 Eb4:.5 F#4:1 | D4:4'
PC='D D Eb D D D Cm D Gm D Cm D Eb Cm Eb D'
@song
def pale():
    B=4;T=16;q=88; cs=bars(PC,B); c=Mix(q,B*T,HALL); f=Mix(142,B*T*2,HALL); t=mel(PT,0,84)
    c.add(t,111,-22.5,-.15,.6,hi=4200); c.add([(a,d,k,54) for a,d,k in((i*8,8.1,k) for i in range(8) for k in(n('D3'),n('A3')))],48,-27,.1,.5,hi=3000); c.add(arp(cs,B,50,(0,None,2,1,None,2,3,None,1,None,2,1,0,None,2,None),.25,62,.8,(0,8)),104,-26.5,.4,.45,hum=.012)
    c.add(bass(cs,B,38,[(0,1.9,0),(2.5,1.3,5)],72),43,-25,0,.25); c.raw(hits(boom(78,.3,.8),rep([(0,.9),(2.5,.6)],B,T),q,B*T),-25,0,.4); c.raw(hits(boom(210,.1,1.4),rep([(1,.5),(1.75,.35),(3,.6),(3.5,.35)],B,T),q,B*T),-30,.3,.4); c.raw(hits(tolling(146.8,4),[(0,1),(32,.8)],q,B*T),-26,-.3,.8)
    q=142; c2=bars(' '.join(PC.split()*2),B); t2=mel(PT,0,96)+mel(PT,64,100); g=[(0,.4,0),(.5,.2,0),(1,.4,1),(1.5,.4,0),(2,.2,0),(2.5,.4,0),(3,.4,5),(3.5,.4,1)]
    f.add(cut(t2,0,64),111,-21,-.1,.35); f.add(cut(t2,64,128),61,-20.5,.1,.35,double=1); f.add([(a,d,k-12,v) for a,d,k,v in cut(t2,64,128)],48,-22,0,.4); f.add(pad(c2,B,50,84),48,-24.5,0,.4,hi=5000)
    f.add(arp(c2,B,50,(0,2,3,2,1,2,3,2,0,2,3,4,3,2,1,2),.25,88,.9,(0,6,12)),104,-23.5,.35,.25,hum=.005); f.add(bass(c2,B,38,g,104),43,-20.5,0,.15,hum=.005); f.add(bass(c2,B,38,g,100),30,-26,-.5,.1,lo=90,hi=3600)
    f.raw(hits(boom(62,.3,.8),rep([(0,1),(1.5,.8),(2.5,.7)],B,T*2),q,B*T*2),-17.5,0,.25); f.raw(hits(boom(230,.1,1.6),rep([(.5,.4),(1,.9),(1.75,.45),(2,.5),(3,1),(3.25,.4),(3.5,.6),(3.75,.4)],B,T*2),q,B*T*2),-21,.25,.3); f.raw(hits(clang(3100,.1,14),rep([(i,.7 if i%2 else .35) for i in range(4)],B,T*2),q,B*T*2),-32,-.35,.2)
    save(c.out(-22),'pale'); save(f.out(-18.5,1.25),'pale-b')
# ---------------------------------------------------------------- Mothwood: a lullaby on a music box that somebody keeps winding
MT='F#5:2 E5:1 | D5:2 C#5:1 | B4:2 D5:1 | C#5:3 | D5:2 C#5:1 | B4:2 A4:1 | G4:2 B4:1 | F#4:3 | B4:1 C#5:1 D5:1 | F#5:2 G5:1 | E5:1 D5:1 C#5:1 | E5:3 | D5:2 B4:1 | G4:2 E5:1 | C#5:2 A#4:1 | B4:3'
MC_='Bm G Em F# G D Em F# Bm D A A G Em F# Bm'
@song
def moth():
    B=3;T=32;q=96; cs=bars(' '.join(MC_.split()*2),B); c=Mix(q,B*T,CAVE); f=Mix(156,B*T*2,HALL); t=mel(MT,0,76)
    c.add(t,10,-22.5,.1,.7,hum=.02); c.add([(a,d,k-12,v) for a,d,k,v in mel(MT,48,74)],52,-25,-.1,.8,hi=4200); c.add(mel(MT,48,66),10,-26,.35,.8,hum=.02); c.add(pad(cs,B,47,52),48,-27,0,.6,hi=3200); c.add(arp(cs,B,59,(0,2,3,2,3,2),.5,48,2.2,(0,)),46,-27.5,-.35,.6); c.add(bass(cs,B,35,[(0,2.9,0)],66),43,-26,0,.4)
    c.raw(hits(tolling(987.8,1.6),[(9,.5),(33,.4),(57,.5),(81,.4)],q,B*T),-33,.5,.9)
    q=156; N_=T*2; c4=bars(' '.join(MC_.split()*4),B); m2=sum((mel(MT,48*i,92+2*i) for i in range(4)),[])
    f.add(cut(m2,0,96),40,-21.5,-.2,.35,double=1); f.add([(a,d,k-12,v) for a,d,k,v in cut(m2,96,192)],52,-20.5,0,.5); f.add([(a,d,k-12,v) for a,d,k,v in m2],60,-22.5,.2,.35); f.add(m2,10,-27.5,.4,.5); f.add(pad(c4,B,47,82),48,-25,0,.4)
    f.add(arp(c4,B,47,(0,2,3,4,3,2),.5,92,.9,(0,)),48,-22,.2,.25,hum=.005); f.add(arp(c4,B,59,(0,1,2,3,4,5,4,3,2,1,2,1),.25,70,1.,(0,6)),45,-26.5,-.4,.3,hum=.005); f.add(bass(c4,B,35,[(0,.9,0),(1,.45,0),(1.5,.45,0),(2,.9,5)],98),43,-20.5,0,.15)
    f.raw(hits(boom(55,.4),rep([(0,1),(1.5,.6)],B,N_),q,B*N_),-18,0,.3); f.raw(hits(boom(160,.14,1.1),rep([(1,.75),(2,.85),(2.5,.45)],B,N_),q,B*N_),-22,.15,.3); f.raw(hits(clang(4200,.08,16),rep([(i*.5,.6) for i in range(6)],B,N_),q,B*N_),-34,.4,.3)
    save(c.out(-22.5),'moth'); save(f.out(-18.5,1.25),'moth-b')
# ---------------------------------------------------------------- Redgate: a court dance for a dinner that never ends; Lord Harrow gets the same tune at a gallop
RT='C4:1 Eb4:.5 G4:.5 C5:1 B4:1 | C5:1.5 D5:.5 Eb5:1 D5:1 | C5:1 Ab4:1 F4:1 Ab4:1 | G4:3 G4:1 | Ab4:1 C5:.5 Eb5:.5 D5:1 C5:1 | B4:1 D5:1 F5:1 D5:1 | Eb5:1 C5:1 Db5:1 B4:1 | C5:4 | Eb5:1.5 D5:.5 Eb5:1 F5:1 | G5:2 Eb5:2 | F5:1.5 Eb5:.5 D5:1 C5:1 | B4:2 G4:2 | Ab4:1 G4:.5 Ab4:.5 C5:1 Ab4:1 | Db5:2 C5:1 Bb4:1 | B4:1 D5:1 G4:1 B4:1 | C5:4'
RC='Cm Cm Fm G Ab G Db Cm Cm Eb Fm G Ab Db G Cm'
@song
def red():
    B=4;T=16;q=92; cs=bars(RC,B); c=Mix(q,B*T,HALL); f=Mix(150,B*T*2,HALL); t=mel(RT,0,84)
    c.add(t,6,-23,.2,.45); c.add([(a,d,k-12,v-4) for a,d,k,v in t],70,-23.5,-.25,.4); c.add(arp(cs,B,48,(0,2,1,2),.5,58,.7,(0,)),6,-28,.4,.4); c.add(arp(cs,B,48,(None,2,None,2),1,56,.5),45,-27,-.3,.4); c.add(bass(cs,B,36,[(0,.9,0),(2,.9,-5)],80),43,-23,0,.25); c.add(pad(cs,B,48,48),19,-31,0,.7,hi=2600)
    c.raw(hits(boom(50,.6),rep([(0,.9)],B,T),q,B*T),-24,0,.6); c.raw(hits(clang(1900,.18,12),[(b,.6) for b in(7,15,23.5,31,39,47,55.5,63)],q,B*T),-31,.45,.5); c.raw(hits(tolling(130.8,4),[(0,1),(32,1)],q,B*T),-25,-.1,.8)
    q=150; feast(f,B,T*2,q,2); save(c.out(-22),'red'); save(f.out(-18.5,1.25),'red-b')
def feast(f,B,T,q,n2,hard=0):
    cs=bars(' '.join(RC.split()*n2),B); t=sum((mel(RT,64*i,94+i*3) for i in range(n2)),[]); g=[(0,.4,0),(.5,.2,0),(1,.4,0),(1.5,.4,-5),(2,.4,0),(2.5,.2,0),(3,.4,3),(3.5,.4,1)]
    f.add([(a,d,k-12,v) for a,d,k,v in t],58 if hard else 57,-20.5,-.15,.3,double=1); f.add(cut(t,0,64),6,-24,.35,.3); f.add(cut(t,64,B*T),61 if hard else 40,-21,.15,.35,double=1); f.add(pad(cs,B,48,86),52 if hard else 48,-24,0,.45)
    f.add(arp(cs,B,48,(0,2,3,2,1,2,3,2,0,2,3,4,3,2,1,2),.25,90,.9,(0,4,8,12)),48,-23,.2,.2,hum=.005); f.add(bass(cs,B,36,g,104),43,-20.5,0,.12,hum=.005); r=bass(cs,B,36,g,106)
    f.add(r,30,-22 if hard else -26,-.6,.08,lo=85,hi=4400,hum=.006); f.add(r,30,-22 if hard else -26,.6,.08,lo=85,hi=4400,hum=.01)
    if hard: f.add([(a,d,k+7,v) for a,d,k,v in r],30,-25.5,0,.08,lo=120,hi=4200); f.add(pad(cs,B,48,90),19,-25,0,.4,hi=4600)
    f.raw(hits(boom(54,.25),rep([(0,1),(1.5,.7),(2,.95),(2.75,.5),(3.5,.65)],B,T),q,B*T),-17.5,0,.15); f.raw(hits(boom(180,.13,1.7),rep([(1,1),(3,1)],B,T),q,B*T),-20,0,.35); f.raw(hits(clang(2300,.12,12),rep([(i+.5,.6) for i in range(4)],B,T),q,B*T),-31,.35,.2); f.raw(hits(clang(900,.3,12),rep([(3,.8)],B*2,T//2),q,B*T),-28,-.4,.3); f.raw(hits(tolling(130.8,3),[(i*32,1) for i in range(T//8)],q,B*T),-23,0,.5)
@song
def harrow():
    B=4;T=48;q=156; f=Mix(q,B*T,HALL); feast(f,B,T,q,3,1); save(f.out(-17.5,1.35),'harrow')
# ---------------------------------------------------------------- the end of a raid
@song
def win():
    m=Mix(84,14,HALL); m.add(mel('D4:1 F4:1 A4:1 D5:3 | C5:1 E5:1 F#5:4',0,92),60,-20,.1,.4,double=1); m.add([(0,3,n(k),84) for k in('D3','A3','F4')]+[(3,3,n(k),86) for k in('Bb2','F3','D4')]+[(6,2,n(k),88) for k in('C3','G3','E4')]+[(8,4,n(k),92) for k in('D3','A3','D4','F#4')],48,-21,0,.5); m.add([(8,4,n(k),84) for k in('A4','D5','F#5')],52,-24,0,.6); m.raw(hits(tolling(146.8),[(0,.8),(8,1)],84,14),-20,0,.6); m.raw(hits(boom(50,.6),[(0,.8),(3,.7),(6,.7),(7.5,.6),(8,1)],84,14),-19,0,.4)
    x=m.out(-19); k=int(.6*SR); x[-k:]*=np.linspace(1,0,k)[:,None]; save(x,'win',False)
@song
def lose():
    m=Mix(60,9,CAVE); m.add(mel('D4:1.5 C4:.5 | Bb3:1.5 A3:.5 | F3:1 E3:1 | D3:2',0,84),42,-19,0,.5); m.add([(0,2,n(k),64) for k in('D3','F3','A3')]+[(2,2,n(k),64) for k in('Bb2','D3','G3')]+[(4,3.6,n(k),60) for k in('D2','A2','D3','F3')],48,-23,0,.6); m.raw(hits(tolling(73.4,4),[(0,1),(4,.8)],60,9),-18,0,.7)
    x=m.out(-20); k=int(.8*SR); x[-k:]*=np.linspace(1,0,k)[:,None]; save(x,'lose',False)
if __name__=='__main__':
    for k in(sys.argv[1:] or S): R.seed(7); S[k]()
