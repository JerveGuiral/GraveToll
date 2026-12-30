import sys;from PIL import Image
o=sys.argv[1];f=sys.argv[2:];s=Image.new('RGB',(560*len(f),560))
for i,p in enumerate(f):
    m=Image.open(p).convert('RGB').resize((280,280))
    for a in(0,1):
        for b in(0,1): s.paste(m,(i*560+a*280,b*280))
s.save(o)
