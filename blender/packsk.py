from PIL import Image
N='spear stones passing strokes guard cross choir verse reap round siphon furrow crows harvest fan shade dance marks veil hundred split longnail backstep rain snare sky flare chain hymn stars hollow dawn'.split()
s=144;o=Image.new('RGBA',(8*s,4*s))
for i,n in enumerate(N): o.paste(Image.open(f'/tmp/w/sk/{n}.png').resize((s,s),Image.LANCZOS),(i%8*s,i//8*s))
o.save('/tmp/tb/ui/skills.webp',quality=86,method=6)
print(','.join(f'.i-{n}' for n in N)+'{background-image:url(ui/skills.webp);background-size:800% 400%}'+''.join(f'.i-{n}{{background-position:{round(i%8/7*100,3):g}% {round(i//8/3*100,3):g}%}}' for i,n in enumerate(N)))
