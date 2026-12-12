o=open;from os import*;from bisect import*
g=getenv;n=next;i=g('MAKEFUN_INPUT_DIR','/input');f,=listdir(i);a=map(int,o(i+'/'+f).read().split());w=o(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w')
for _ in[0]*n(a):
 t=[]
 for _ in[0]*n(a):j=bisect_left(t,x:=n(a));t[j:j+1]=x,
 print(len(t),file=w)