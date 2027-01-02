"""Временный звук серии 1: всё синтезировано, голоса — черновой синтез Piper. В чистовике заменить живыми.
python zvuk.py <папка с dmitri.onnx и irina.onnx>  ->  zvuk-seriya-1.m4a"""
import json,sys,os,subprocess,wave,tempfile
import numpy as np
from scipy.signal import butter,sosfilt,resample_poly,stft,istft
SR=44100;rng=np.random.default_rng(3);VD=sys.argv[1];GID=len(sys.argv)>2 and sys.argv[2]=='gid'  # gid — образец для Flow: без пения и речи
SH={n:(t,d) for n,t,d in json.load(open('dist/shots.json'))};R=json.load(open('src/rhythm.json'));TOT=sum(SH[max(SH)])
L=np.zeros((int((TOT+.1)*SR),2))
def put(x,t,g=1,pan=0):
    i=int(t*SR);x=x[:max(0,len(L)-i)];a=(pan+1)*np.pi/4
    L[i:i+len(x),0]+=x*g*np.cos(a)*1.41;L[i:i+len(x),1]+=x*g*np.sin(a)*1.41
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,fs=SR,output='sos'),x)
n=lambda d:rng.standard_normal(int(d*SR))
tt=lambda d:np.arange(int(d*SR))/SR
def env(t,pts): return np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
def drum(low=True):
    t=tt(.9);f=(78+38*np.exp(-t*16)) if low else np.full_like(t,262.)
    x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*(5 if low else 9))
    if not low: x+=.5*np.sin(2*np.pi*530*t)*np.exp(-t*12)+.25*np.sin(2*np.pi*795*t)*np.exp(-t*16)
    return x*.8+bp(n(.9),300,3000)*np.exp(-t*90)*.5
def kart():
    t=tt(.5);return sum(np.sin(2*np.pi*f*t+f)*np.exp(-t*k) for f,k in((2890,9),(4310,11),(5870,15),(7420,20)))*.12
def clay(f=1450,k=55,g=1):
    t=tt(.2);return g*(np.sin(2*np.pi*f*t)*np.exp(-t*k)+.6*np.sin(2*np.pi*f*1.73*t)*np.exp(-t*k*1.3)+.35*np.sin(2*np.pi*f*2.9*t)*np.exp(-t*k*1.8)+bp(n(.2),900,7000)*np.exp(-t*200)*.5)*.4
def slap():
    t=tt(.12);return bp(n(.12),250,2200)*np.exp(-t*55)+np.sin(2*np.pi*150*t)*np.exp(-t*50)*.5
def step(): 
    t=tt(.16);return lp(n(.16),420)*np.exp(-t*28)*2.2+bp(n(.16),900,2600)*np.exp(-t*35)*.1
def hits(a,b): 
    P=R['period'];return [(k*P+h,i) for k in range(int(a/P)-1,int(b/P)+2) for i,h in enumerate(R['hits']) if a-1e-6<=k*P+h<b]
# голоса хора: источник + форманты
MEL=[0,2,4,2,0,-3,-1,0];VOW=[(730,1090,2440),(570,840,2410),(530,1840,2480),(730,1090,2440)]
def voice(f0,end,scale=1,lag=0,seed=0):
    d=end+.35;t=tt(d);b=.6;st=np.array([MEL[int(x/b)%8] for x in np.maximum(0,t-lag)],float);k=int(.07*SR);st=np.convolve(np.pad(st,(k,k),'edge'),np.ones(k)/k,'same')[k:-k]
    f=f0*2**(st/12)*(1+.006*np.sin(2*np.pi*5.3*t+seed)+.002*np.sin(2*np.pi*.7*t+seed*2));ph=np.cumsum(f)/SR
    src=(ph%1)*2-1;src=lp(src,3800)+.03*n(d)[:len(t)];out=np.zeros_like(t);w=np.maximum(0,t-lag)/b
    for vi in range(4):
        m=((w.astype(int)//2)%4==vi).astype(float);kk=int(.05*SR);m=np.convolve(m,np.ones(kk)/kk,'same');y=sum(g*bp(src,F*scale*.9,F*scale*1.1,1) for F,g in zip(VOW[vi],(1,.6,.25)));out+=m*y
    return out*(.75+.25*np.cos(2*np.pi*(w%1)))*env(t,[(0,1),(end-.25,1),(end,.0),(d,0)])
for f0,end,sc,lag,pan,g in((131,7.6,1,.01,-.5,.5),(98,8.5,.96,.03,.5,.45),(131,9.1,1.02,.0,.1,.4),(165,6.9,1,.04,-.2,.25),(262,3.9,1.17,.02,.35,.3),(262,9.35,1.28,.03,.25,.26)): GID or put(voice(f0,end,sc,lag,f0%7),0,g,pan)
stop=SH[4][0]
for t,i in hits(0,stop): put(drum(True),t,.75 if i in(0,3) else .25);put(drum(False),t,.4);put(kart(),t,.5 if i==0 else .25,-.3);put(slap(),t,.12,.2)
for t,i in hits(stop,stop+1): put(kart(),t,.2,-.3)
for t,i in hits(SH[6][0],SH[7][0]+.3): put(slap(),t,.5)
# фон
t=tt(TOT+.1);cr=np.sin(2*np.pi*4150*t)*(np.sin(2*np.pi*31*t)>.2)*(np.sin(2*np.pi*1.35*t)>.1)+.7*np.sin(2*np.pi*4720*t)*(np.sin(2*np.pi*27*t)>.3)*(np.sin(2*np.pi*.93*t+1)>.2);cr=lp(cr,7000)
q0,q1=SH[16][0],SH[17][0];s34=SH[34][0]
put(cr*env(t,[(0,0),(7,0),(13,.011),(q0-.1,.011),(q0,0),(q1,0),(q1+1,.008),(45,.016),(62,.016),(64,.03),(s34,.03),(s34+3.2,0)]),0)
fn=lp(n(TOT+.1)[:len(t)],180)*1.3;ck=np.zeros(len(t));ids=rng.integers(0,len(t)-900,int(TOT*13))
for i in ids: ck[i:i+500]+=rng.standard_normal(500)*np.exp(-np.arange(500)/rng.uniform(25,110))*rng.uniform(.1,1)
fi=env(t,[(0,0),(1,.1),(6,.5),(9.5,1),(q0-.1,1),(q0,0),(q1,0),(q1+.5,.8),(43,.8),(45.4,0),(62,0),(62.5,.35),(s34,.35),(s34+2.5,0)]);put((fn*.11+bp(ck,500,7000)*.16)*fi,0,.8,.1)
# руки Кази, звон ногтя, удар, черепки
a=SH[11][0];x=bp(n(1.4),500,1500)*(np.sin(2*np.pi*23*tt(1.4)+4*np.sin(2*np.pi*2*tt(1.4)))>.6)*np.hanning(int(1.4*SR));put(lp(x,2500),a+1,.12)
put(clay(980,9,.5),SH[12][0]+1.5,.35)
x=bp(n(.5),600,3000)*np.hanning(int(.5*SR));put(x,SH[13][0]+.8,.09)
b=SH[14][0]+.12;T=tt(1.1);put(np.sin(2*np.pi*np.cumsum(52+70*np.exp(-T*22))/SR)*np.exp(-T*6)*1.3+bp(n(1.1),250,6500)*np.exp(-T*16)*.9,b,.95)
for _ in range(46): u=rng.exponential(.38); u<2.5 and put(clay(rng.uniform(900,2900),rng.uniform(40,90)),b+.03+u,.75*np.exp(-u*1.5)*rng.uniform(.3,1),rng.uniform(-.6,.6))
c=SH[17][0]
for i in range(9): u=1.35*(1-(1-i/9)**1.6);put(clay(1250+40*i,60),c+u,.13)
put(clay(1100,40),c+1.44,.5)
# шаги
for i in range(5): put(step(),SH[20][0]+2+.5*i,.8*.72**i);put(step(),SH[20][0]+2.2+.5*i,.45*.72**i,.3)
e=SH[30][0]+1.02;u=SH[29][0]+.1;k=0
while u<e: put(step(),u,.25+.5*(u-SH[29][0])/3.5,.0);put(step(),u+.21,.2,.4);u+=np.pi/5.6;k+=1
# стук черепка: сначала в доме, потом в Кази
put(clay(1000,70),SH[23][0]+1.3,.2)
g=[(SH[24][0],.42),(SH[29][0]-.05,.38),(SH[29][0],.1),(SH[30][0],.16),(SH[31][0],.3),(s34,.32),(s34+4,.5),(s34+6.8,.5),(s34+7.2,.0),(TOT,0)]
dd=s34+6.9
for t0,i in hits(SH[24][0],SH[35][0]+.8):
    v=env(t0,g);ac=1 if i in(0,3) else .75
    if v>0: put(clay(1500 if t0<62 else 1380,48),t0,v*ac)
    if t0>=dd-.05: put(drum(True),t0,1.0*ac);put(drum(False),t0,.16*ac)
    elif t0>s34+4: put(lp(drum(True),300),t0,.35*(t0-s34-4)/3*ac)
# речь
def say(v,txt,ls=1.0):
    f=tempfile.mktemp('.wav');subprocess.run([os.path.join(os.path.dirname(sys.executable),'piper'),'-m',f'{VD}/{v}.onnx','--length-scale',str(ls),'-f',f],input=txt.encode(),check=True,capture_output=True)
    w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768;x=resample_poly(x,SR,w.getframerate());i=np.where(abs(x)>.02)[0];return x[max(0,i[0]-400):i[-1]+2500]
def low(x,k=.9): m=np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x);return m
def line(txt,t0,ls,lim,**k):
    x=say('dmitri',txt,ls);x=low(x,.92);x=x+.12*lp(x,300);x/=abs(x).max();print(f'{txt!r}: {len(x)/SR:.2f} с из {lim}');put(x,t0,.5);e=np.zeros(len(x)+SR//2)
    for dly,gg in((.031,.12),(.047,.09),(.071,.06)): e[int(dly*SR):int(dly*SR)+len(x)]+=x*gg
    put(lp(e,2500),t0,.5)
if not GID:
    line('На чью силу вы надеетесь?',SH[9][0]+.35,1.0,2.1)
    line('Сегодня прощаю.',SH[18][0]+.3,1.0,1.4);line('Услышу ещё раз,',SH[18][0]+1.9,1.0,1.5);line('отниму всё.',SH[19][0]+.1,1.05,1.35);line('И дом, и касту.',SH[20][0]+.25,1.1,1.8)
    x=say('irina','Тише.',1.3);f,tm,Z=stft(x,SR,nperseg=700);_,w=istft(abs(Z)*np.exp(2j*np.pi*rng.random(Z.shape)),SR,nperseg=700);w=bp(w,500,7500);put(w/abs(w).max(),SH[26][0]+.5,.3,.3)
L[int(q0*SR):int(q1*SR)]*=np.clip(1-np.arange(int(q1*SR)-int(q0*SR))/(.25*SR),0,1)[:,None]  # полная тишина после удара
L=np.tanh(L*1.15/np.percentile(abs(L),99.95)*.8)*.95;L[-2000:]*=np.linspace(1,0,2000)[:,None]
p=tempfile.mktemp('.wav');w=wave.open(p,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((L[:int(TOT*SR)]*32767).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-af','loudnorm=I=-17:TP=-1.5:LRA=14','-ar','44100','-c:a','aac','-b:a','128k','dist/zvuk-gid.m4a' if GID else 'zvuk-seriya-1.m4a'],check=True)
