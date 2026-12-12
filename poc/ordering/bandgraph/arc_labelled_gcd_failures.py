"""gcd>1: every word that beats C in some q-coefficient crosses the arcs differently from C."""
_src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'arc_labelled_steps.py')).read()
exec(_src.split('m,n=5,11')[0])
import math
def qspec(P):
    c=collections.Counter()
    for k,v in P.items(): c[sum(k)]+=v
    return c
for m,n in [(2,8),(3,9),(4,10),(4,16),(6,12),(8,14)]:
    g=math.gcd(m,n); C=canon(christoffel(m//g,n//g)*g); cc=counts(C); qC=qspec(F(C))
    fails=[]; 
    for w in words(m,n):
        if w==C: continue
        qW=qspec(F(w))
        if any(qW[d]>qC[d] for d in qW): fails.append((w,counts(w)==cc))
    print((m,n),'C counts',cc,'q-failures:',len(fails),'of which same arc counts:',sum(1 for f in fails if f[1]))
