"""klang(x): Stimme klar und warm machen, ohne Tonhoehen-Verbiegen (das klang blechern)"""
import numpy as np
from scipy.signal import butter,sosfilt,lfilter
R=24000
def peq(x,f,g,q=1.):
    A=10**(g/40);w=2*np.pi*f/R;a=np.sin(w)/(2*q);c=np.cos(w);b=[1+a*A,-2*c,1-a*A];d=[1+a/A,-2*c,1-a/A];return lfilter(np.array(b)/d[0],np.array(d)/d[0],x)
def klang(x):
    x=sosfilt(butter(2,70,'high',fs=R,output='sos'),x);x=peq(x,170,2.0,.8);x=peq(x,420,-2.2,1.);x=peq(x,3200,2.6,.9);x=peq(x,7000,-1.5,2.);x=peq(x,9500,2.0,.8)
    # sanfter Kompressor
    e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same')+1e-9);th=.10;g=np.where(e>th,(e/th)**(1/2.6-1),1.);g=np.convolve(g,np.hanning(600)/np.hanning(600).sum(),'same');x=x*g
    return (x/np.sqrt((x[np.abs(x)>.01]**2).mean())*.15).astype('f4')
