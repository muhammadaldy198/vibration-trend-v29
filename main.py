import os,json
M=lambda x:sorted(x)[len(x)//2]
I,O='/input','/output';f=os.listdir(I)[0]
t,v=json.load(open(I+'/'+f)).values();a=[p for p in zip(t,v)if p[1]*3>M(v)];L=0;on=None
T,Y=zip(*a)
n=len(Y)
if n>14<T[-1]-T[0]:
 ds=[(M(Y[i:i+7])/M(Y[i-8:i]),i)for i in range(8,n-6)];D,i=max(ds);L=1
 if D>1.1:
  j=[i for d,i in ds if d>max(1.1,D**.55)][0];on,R=T[j],M(Y[-9:])/M(Y[j:j+9])
  L=4-(R<.9)*2-(R>1.3)
 elif M(Y[-3:])>M(Y[:9])*1.4:L=0
open(O+'/'+f[:-2]+'out','w').write(json.dumps({'label':'insufficient_data no_change spike_recovery sustained_rise step_stable'.split()[L],'onset_time':on}))
