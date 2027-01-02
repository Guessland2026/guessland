"""Gegenprobe: erkennt den Text der Stimme wieder (sherpa-onnx whisper tiny.en)"""
import sys,sherpa_onnx,soundfile as sf,json,librosa
P='/home/claude/tts/sherpa-onnx-whisper-tiny.en/tiny.en-'
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',tokens=P+'tokens.txt',num_threads=1)
for n in sys.argv[1:]:
    a,r=sf.read(f'vo_{n}.wav',dtype='float32');a=librosa.resample(a,orig_sr=r,target_sr=16000);o=[]
    for s in json.load(open(f'zeit_{n}.json'))['S']:
        for w,x,y,*_ in s['z']:
            q=R.create_stream();q.accept_waveform(16000,a[int(max(0,x-.05)*16000):int((y+.1)*16000)]);R.decode_stream(q);o.append(w+': '+q.result.text.strip())
    print(n,' | '.join(o))
