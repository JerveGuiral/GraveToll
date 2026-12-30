# Copies the game into the app with the 3D library, the fonts and smaller sound files inside, so that it needs no connection.
import shutil,re,os,glob
H=os.path.dirname(os.path.abspath(__file__));S=H+'/../game/';W=H+'/out/assets/web/';V=H+'/vendor/'
shutil.rmtree(H+'/out/assets',ignore_errors=True);shutil.copytree(S,W)
for a,b in(('build/three.module.min.js','three.module.min.js'),('examples/jsm/loaders/GLTFLoader.js','jsm/loaders/GLTFLoader.js'),('examples/jsm/utils/SkeletonUtils.js','jsm/utils/SkeletonUtils.js'),('examples/jsm/utils/BufferGeometryUtils.js','jsm/utils/BufferGeometryUtils.js'),('LICENSE','LICENSE.txt')):
    os.makedirs(os.path.dirname(W+'lib/'+b),exist_ok=True);shutil.copy(V+'three/'+a,W+'lib/'+b)
os.makedirs(W+'fonts');css=open(V+'fonts/f.css').read()
css=re.sub(r'https://fonts\.gstatic\.com/\S+/([^/)]+)',r'\1',css);open(W+'fonts/fonts.css','w').write(css)
for f in glob.glob(V+'fonts/*.woff2')+glob.glob(V+'fonts/OFL*.txt'):shutil.copy(f,W+'fonts/')
# the app carries the sound as Opus, which is half the size of the MP3 files on the web page
for f in glob.glob(W+'audio/*.mp3'):
    o=V+'opus/'+os.path.basename(f)[:-4]+'.ogg';shutil.copy(o,W+'audio/');os.remove(f)
j=open(W+'sound.js').read();assert j.count('.mp3`')==1;open(W+'sound.js','w').write(j.replace('.mp3`','.ogg`'))
i=open(W+'index.html').read()
def r(a,b):
    global i
    assert i.count(a)==1,a;i=i.replace(a,b)
r('https://fonts.googleapis.com/css2?family=Grenze+Gotisch:wght@600&family=Grenze:wght@400;600&display=swap','fonts/fonts.css')
r('https://cdn.jsdelivr.net/npm/three@0.160.1/build/three.module.min.js','./lib/three.module.min.js')
r('https://cdn.jsdelivr.net/npm/three@0.160.1/examples/jsm/','./lib/jsm/')
i=re.sub(r'<script>setTimeout\(\(\)=>\{if\(!window\.gravetoll\).*?</script>','<script src="app.js"></script>',i);assert 'app.js' in i
i=re.sub(r'<meta name="claude:search"[^>]*>\n?','',i)
assert not re.search(r'(src|href)="https?:|url\(["\']?https?:|":"https?:',i)
open(W+'index.html','w').write(i)
open(W+'app.js','w').write('''// The Android back button: close what is open, pause a raid, or let the app leave.
window.appBack=()=>{const g=window.gravetoll,el=k=>document.getElementById(k),up=k=>el(k)&&!el(k).hidden;if(!g)return'leave';
 if(['arm','jour','upg','bag','bnt','shop','prof','sett'].some(up)){g.toMap();return'stay'}
 const m=g.s.mode;if(m==='chart'){el('chart').click();return'stay'}if(m==='play'){el('menuB').click();return'stay'}return'leave'};
setTimeout(()=>{if(!window.gravetoll)document.getElementById('mP').textContent='The game did not start. Update Android System WebView and Chrome in the Play Store, then open Gravetoll again.'},20000);
''')
