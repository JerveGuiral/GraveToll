import os;H=os.path.dirname(os.path.abspath(__file__))
from PIL import Image,ImageDraw,ImageFilter,ImageChops,ImageEnhance
import math
N=864
fg=Image.open(H+'/fg.png').convert('RGBA')
# background: night sky, blood moon, bell-ring circles
bg=Image.new('RGB',(N,N));d=ImageDraw.Draw(bg)
for y in range(N):
    k=y/N;d.line([(0,y),(N,y)],fill=(int(9+20*k),int(18+16*k),int(28+14*k)))
glow=Image.new('RGB',(N,N));g=ImageDraw.Draw(glow);g.ellipse([172,120,692,640],fill=(150,28,16));glow=glow.filter(ImageFilter.GaussianBlur(70));bg=ImageChops.screen(bg,glow)
m=Image.new('RGBA',(N,N));q=ImageDraw.Draw(m);q.ellipse([212,160,652,600],fill=(214,74,40,255));q.ellipse([300,240,380,320],fill=(190,56,30,255));q.ellipse([520,400,600,480],fill=(190,56,30,255))
m=m.filter(ImageFilter.GaussianBlur(1.2));bg.paste(m,(0,0),m)
bg.save(H+'/bg.png')
# ink outline round the figure
a=fg.split()[3];ol=a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1));ink=Image.new('RGBA',(N,N),(8,8,12,255));ink.putalpha(ol)
f=Image.alpha_composite(ink,ImageEnhance.Color(ImageEnhance.Brightness(fg).enhance(1.12)).enhance(1.12));f.save(H+'/fg2.png')
full=Image.alpha_composite(bg.convert('RGBA'),f);
def mask(kind,s):
    M=Image.new('L',(s*4,s*4));d=ImageDraw.Draw(M);(d.ellipse if kind=='c' else lambda b,fill:d.rounded_rectangle(b,s*4*.2,fill=fill))([0,0,s*4-1,s*4-1],fill=255);return M.resize((s,s),Image.LANCZOS)
c=full.crop((144,144,720,720)) # the part a launcher shows
sh=Image.new('RGB',(1000,420),(230,230,230))
for i,(k,s) in enumerate((('c',384),('r',384),('c',96))):
    t=c.resize((s,s),Image.LANCZOS);sh.paste(t,(10+i*400,10),mask(k,s))
sh.save(H+'/prev.png');c.save(H+'/square.png')
