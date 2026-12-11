import os,bisect
n=os.listdir('/input')[0];o=open('/output/'+n[:-2]+'out','w')
for l in open('/input/'+n).readlines()[2::2]:
 t=[]
 for x in map(int,l.split()):i=bisect.bisect_left(t,x);t[i:i+1]=x,
 print(len(t),file=o)
