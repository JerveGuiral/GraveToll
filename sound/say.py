import numpy as np,hashlib,os,warnings; warnings.filterwarnings('ignore')
from scipy.signal import resample_poly
_k=None; C='/tmp/au/cache'; os.makedirs(C,exist_ok=True)
def say(text,voice,speed=1.,ph=False,lang='en-gb'):
    """speech from the Kokoro model (Apache 2.0) at 44.1 kHz, silence trimmed. voice may be a blend: 'bm_george:.6+am_onyx:.4'"""
    global _k; f=f'{C}/{hashlib.md5(repr((text,voice,speed,ph,lang)).encode()).hexdigest()}.npy'
    if os.path.exists(f): return np.load(f)
    if _k is None:
        from kokoro_onnx import Kokoro; _k=Kokoro('/tmp/au/kokoro.onnx','/tmp/au/voices.bin')
    if ':' in voice: v=sum(_k.voices[a.split(':')[0]]*float(a.split(':')[1]) for a in voice.split('+'))
    else: v=voice
    x,sr=_k.create(text,voice=v,speed=speed,lang=lang,is_phonemes=ph,trim=True); x=resample_poly(x,147,80).astype(np.float64); np.save(f,x); return x
