import glob,os,json
from PIL import Image
D='/tmp/tb/ui/'; os.makedirs(D,exist_ok=True); n=[f.split('/')[-1][:-4] for f in sorted(glob.glob('p/*.png')) if 'person' not in f]; C=8; R=(len(n)-1)//C+1; s=144; o=Image.new('RGBA',(C*s,R*s)); css=[]
for i,k in enumerate(n): o.paste(Image.open(f'p/{k}.png').resize((s,s),Image.LANCZOS),(i%C*s,i//C*s)); css.append(f'.i-{k}{{background-position:{round(i%C/(C-1)*100,3):g}% {round(i//C/(R-1)*100,3):g}%}}')
o.save(D+'icons.webp',quality=86,method=6); open('icons.css','w').write(f'.i{{display:inline-block;flex:none;width:1.4em;height:1.4em;background:url(ui/icons.webp) 0 0/{C*100}% {R*100}% no-repeat;vertical-align:-.36em}}'+''.join(css))
for k in 'panel slot sloton ring ringgo btn btngo btnon bar note board'.split():
    im=Image.open(f'f/{k}.png').convert('RGBA'); 
    if k=='board': im=im.convert('RGB')
    im.save(D+k+'.webp',quality=82,method=6)
print(len(n),R,n)
