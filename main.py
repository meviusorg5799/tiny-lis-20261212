p=open;from bisect import*;from os import*;o=getenv('MAKEFUN_OUTPUT_DIR','/output');i=getenv('MAKEFUN_INPUT_DIR','/input');f,=listdir(i);a=map(int,p(i+'/'+f).read().split());w=p(o+'/'+f[:-2]+'out','w')
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):j=bisect_left(t,x:=next(a));t[j:j+1]=x,
 print(len(t),file=w)