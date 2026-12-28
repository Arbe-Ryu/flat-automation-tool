import re,sys
L=open('out.md').read().split('\n'); out=[]; incode=False; n=0
for l in L:
    if l.startswith('```'):
        if not incode and out and out[-1].strip(): out.append(''); n+=1
        incode=not incode; out.append(l); continue
    if not incode and out and out[-1].strip():
        prev=out[-1]
        if re.match(r'^#{1,6} ',l) or (l.startswith('|') and not prev.startswith('|')) or (prev.startswith('|') and not l.startswith('|')) or (prev.startswith('```')) :
            out.append(''); n+=1
    out.append(l)
open('out_norm.md','w').write('\n'.join(out)); print('inserted',n)
