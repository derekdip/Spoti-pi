"""Arc-labelled ordering on more (m,n), including gcd>1 (C = power of the primitive Christoffel word).
Usage: python3 -I arc_labelled_more_cases.py "[(5,17),(5,23),(2,8),(3,9),(4,10),(4,16),(6,12)]"
"""
_src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'arc_labelled_steps.py')).read()
exec(_src.split('m,n=5,11')[0])
import sys, math
import sys
for m,n in eval(sys.argv[1]):
    g=math.gcd(m,n)
    C=canon(christoffel(m//g,n//g)*g); cc=counts(C); FC=F(C)
    r=collections.Counter()
    for w in words(m,n):
        if w==C: continue
        if counts(w)!=cc: r['diff counts']+=1; continue
        r['dominated' if ge(FC,F(w)) else 'NOT dominated']+=1
    print((m,n),'gcd',g,dict(r),flush=True)
