import sherpa_onnx as so,json,numpy as np,soundfile as sf,sys,re,difflib
from scipy.signal import resample_poly
W='asr/sherpa-onnx-whisper-base.en/base.en-'; C='asr/sherpa-onnx-ced-small-audio-tagging-2024-04-19/'
rec=so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',num_threads=4)
def hear(x): s=rec.create_stream(); s.accept_waveform(16000,np.pad(resample_poly(x,160,441),(3000,8000)).astype(np.float32)); rec.decode_stream(s); return s.result.text.strip()
tag=so.AudioTagging(so.AudioTaggingConfig(model=so.AudioTaggingModelConfig(ced=C+'model.onnx',num_threads=4),labels=C+'class_labels_indices.csv',top_k=4))
def what(x): s=tag.create_stream(); s.accept_waveform(16000,resample_poly(x,160,441).astype(np.float32)); return [(e.name,round(e.prob,2)) for e in tag.compute(s)]
if __name__=="__main__":
    if sys.argv[1]=='voice':
        import ast
        src=open('/tmp/au/lines.py').read(); ns={}; exec(src,ns); B=ns['BARK']; import subprocess
        ST=json.loads(subprocess.run(['node','--input-type=module','-e',"import{STORY}from'/tmp/tb/world.js';console.log(JSON.stringify(STORY))"],capture_output=True,text=True).stdout)
        nrm=lambda s:re.sub(r'[^a-z ]','',s.lower().replace('’','').replace('...',' ')).split()
        for a,T in json.load(open('out/voice.json')).items():
            x,_=sf.read(f'out/voice-{a}.wav')
            for k,(s,d) in T.items():
                if '-' in k: b,r=k.split('-'); t=B[b][r[:-1]][int(r[-1])]
                else: t=ST[a][k[:-1]][int(k[-1])][1]
                h=hear(x[int(s*44100):int((s+d)*44100)]); q=difflib.SequenceMatcher(None,nrm(t),nrm(h)).ratio()
                if q<.82: print(f'{q:.2f} {a} {k} {d:.1f}s | {t} | {h}')
    elif sys.argv[1]=='sfx':
        x,_=sf.read('out/sfx.wav')
        for k,(s,d) in json.load(open('out/sfx.json')).items():
            y=x[int(s*44100):int((s+d)*44100)]; y=np.tile(np.pad(y,(0,9000)),max(1,int(2/(d+.2)))) ; print(k,what(y*2))
    else:
        for f in sys.argv[2:]:
            x,_=sf.read(f'out/{f}.wav'); x=x.mean(1) if x.ndim>1 else x; print(f,what(x[:44100*10]),what(x[44100*30:44100*40]) if len(x)>44100*41 else '')
