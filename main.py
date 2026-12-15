import glob,bisect as b
f,=glob.glob('/input/*')
a=map(int,open(f).read().split()[1:])
w=open('/output/'+f[7:-2]+'out','w').write
for n in a:
 d=[]
 while n:n-=1;i=b.bisect(d,x:=(next(a),n));d[i:i+1]=x,
 w(f'{len(d)}\n')