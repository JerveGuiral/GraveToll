"""Copies the finished audio into the game and writes sounds.js, the table the game reads"""
import json,sys,shutil,glob,os,subprocess,soundfile as sf
sys.path.insert(0,'/tmp/au'); from lines import BARK
D='/tmp/tb/audio'; os.makedirs(D,exist_ok=True); O='/tmp/au/out/'
for f in glob.glob(D+'/*.mp3'): os.remove(f)
LEN={}
for f in glob.glob(O+'*.mp3'):
    n=os.path.basename(f)[:-4]
    if n=='sfx' or n.startswith('voice-') or n.startswith('amb-'): shutil.copy(f,D+'/')
    else:
        shutil.copy(f,f'{D}/m-{n}.mp3'); i=sf.info(O+n+'.wav'); LEN[n]=round(i.frames/44100-(0 if n in('win','lose') else .5),5)
ST=json.loads(subprocess.run(['node','--input-type=module','-e',"import{STORY}from'/tmp/tb/world.js';console.log(JSON.stringify(STORY))"],capture_output=True,text=True).stdout)
V={}
for a,T in json.load(open(O+'voice.json')).items():
    V[a]={}
    for k,p in T.items():
        if '-' in k: b,r=k.split('-'); t=BARK[b][r[:-1]][int(r[-1])]
        else: t=ST[a][k[:-1]][int(k[-1])][1]
        V[a][t]=p
K={'snaretoll':67,'starcall':67,'bell':67,'bellswing':62,'toll':60,'tollrise':67,'raise':62,'rest':67,'ready':62,'revive':60,'note':67,'claim':67,'b-ring':62,'fell':67,'stepin':62}
j=lambda x:json.dumps(x,separators=(',',':'),ensure_ascii=False)
open('/tmp/tb/sounds.js','w').write('// Written by pack.py. Where each sound and spoken line sits inside the files in audio/: [start, length] in seconds.\nexport const SFX='+j(json.load(open(O+'sfx.json'))).replace('],','],\n',10**6).replace('],\n"','],"').replace('],"','],"')+';\n// spoken lines, by place\nexport const VOX='+j(V)+';\n// what each boss says in a fight, and when\nexport const BARK='+j(BARK)+';\n// the note each bell sound is made in, so that it can follow the key of the music\nexport const KEYS='+j(K)+';\n// length of each piece of music\nexport const LEN='+j(LEN)+';\n')
print(LEN,sum(os.path.getsize(f) for f in glob.glob(D+'/*.mp3'))//1024,'KB')
