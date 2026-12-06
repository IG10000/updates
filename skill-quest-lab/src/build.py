import glob,sys
d=''.join(open(f).read()+'\n' for f in sorted(glob.glob('data/*.js')))
s=open('shell.html').read().replace('/*DATA*/',d)
open('../index.html','w').write(s)
print(len(s.encode()),'bytes')
