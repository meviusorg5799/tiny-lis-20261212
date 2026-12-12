import os,bisect as b;i,o=[v+'/'for k,v in os.environ.items()if'PUT'in k];f,=os.listdir(i);a=map(int,open(i+f).read().split());n=next;w=open(o+f[:-2]+'out','w')
for _ in[0]*n(a):
 for _ in(t:=[])or[0]*n(a):j=b.bisect(t,x:=n(a));t[j:j+1]=x+1,
 print(len(t),file=w)