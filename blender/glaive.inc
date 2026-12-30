# glaive: long dark blade broken from a bell, embers in the crack
gx,gz=-.379,.872; W=['weapon']
c.add(*lathe([(.011,-.86),(.0155,-.85),(.0155,.9),(.011,.91)],(gx,0,gz),(0,-1,0),8),LEATHD,W,sub=0)
for y in(-.6,-.3,-.13,-.09,.07,.11,.4,.7): c.add(*lathe([(.0155,-.014),(.021,-.009),(.021,.009),(.0155,.014)],(gx,y,gz),(0,-1,0),8),BRZ if abs(y)>.2 else CRIMD,W,sub=0)
c.add(*spike((gx,.88,gz),(gx,.98,gz),(gx,1.1,gz),.024,1),STEEL,W,sub=0,smooth=False)
c.add(*lathe([(.018,-.05),(.03,-.04),(.026,0),(.044,.03),(.036,.05),(.02,.06)],(gx,-.82,gz),(0,-1,0),8),BRZ,W,sub=0,smooth=False)
for sgn,l in((1,.17),(-1,.1)): c.add(*spike((gx,-.84,gz+sgn*.01),(gx,-.86,gz+sgn*l*.8),(gx,-.99 if sgn>0 else -.76,gz+sgn*l),.026,.5),STEELD,W,sub=0,smooth=False)
N=16; vs=[];fs=[]
for i in range(N):
    t=i/(N-1); y=-.86-.86*t; back=gz+.03+.26*t**2.1; wd=(.07+.1*math.sin(math.pi*min(1,t*.95+.05))**.8)*(1-t**4)+.002
    if i in(4,5): wd*=.9
    if i==9: back+=.028
    edge_=back-wd; th=.014*(1-t*.7); mid=edge_+wd*.55; vs+=[V((gx,y,back)),V((gx+th,y,mid)),V((gx,y,edge_)),V((gx-th,y,mid))]
for i in range(N-1):
    for j in range(4): a,b2=i*4+j,i*4+(j+1)%4; fs.append((a,b2,b2+4,a+4))
fs+=[(3,2,1,0),tuple(4*(N-1)+j for j in range(4))]; bl=c.add(vs,fs,STEEL,W,sub=0,smooth=False); ca=bl.data.color_attributes['Col'].data
for i in range(len(ca)): ca[i].color=(*{0:INK,1:STEELD,2:hexc(0xf4f8ff),3:STEELD}[i%4],1)
zig=[(-.9,.035),(-1.0,.06),(-1.06,.03),(-1.15,.075),(-1.21,.05),(-1.32,.1),(-1.4,.1),(-1.52,.17)]
for sx in(1,-1):
    up=[V((gx+sx*.0165,y,gz+z+.007*(1-i/8))) for i,(y,z) in enumerate(zig)]; lo=[V((gx+sx*.0165,y,gz+z-.007*(1-i/8))) for i,(y,z) in enumerate(zig)]; m=len(zig)
    c.add(up+lo,[(i,i+1,m+i+1,m+i) for i in range(m-1)],EMBER,W,sub=0,solid=.004,glow=True)
