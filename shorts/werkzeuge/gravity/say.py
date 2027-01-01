"""Kostenlose Sprecherstimme (Kokoro, Apache 2.0). say(text, voice, speed) -> (Samples, Rate)"""
from kokoro_onnx import Kokoro; import numpy as np
K=Kokoro('/home/claude/tts/k.onnx','/home/claude/tts/v.bin')
def say(s,voice='am_michael',speed=1.12):
    a,r=K.create(s,voice=voice,speed=speed,lang='en-us'); i=np.where(np.abs(a)>.01)[0]; return a[max(0,i[0]-400):i[-1]+1500],r
