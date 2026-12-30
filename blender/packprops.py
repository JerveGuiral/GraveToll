import json,os
t=0
for b in 'shared stilt causeway works reeds chapel crag tower pale moth red'.split():
    s='export default '+json.dumps(json.load(open(f'/tmp/w/P/{b}.json')),separators=(',',':'))+';\n'; open(f'/tmp/tb/props/{b}.js','w').write(s); t+=len(s); print(b,len(s)//1024)
print(t//1024)
