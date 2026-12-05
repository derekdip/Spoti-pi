\\ TWC-2: rank of the image of the global units of a number field in the local module
\\ (+)_{Q | p, e(Q) = d} U^1(Q)/U^1(Q)^p, computed with the p-adic log to precision p*Q = Q^(d+1).
locdigits(nf, z, pi, d, modpr, f) = {
  my(v = vector(d * f), w = z);
  for(i=1,d, my(c = nfmodpr(nf, nfeltdiv(nf, w, nfeltpow(nf, pi, i)), modpr), cl = nfmodprlift(nf, c, modpr), cp = Vec(c.pol));
    cp = concat(vector(f - #cp), cp);
    for(j=1,f, v[(i-1)*f + j] = cp[j]);
    w = nfeltadd(nf, w, nfeltmul(nf, -cl, nfeltpow(nf, pi, i))));
  v
};
loclog(nf, u, N, d) = {
  my(xx = nfeltadd(nf, nfeltpow(nf, u, N), -1), s = 0);
  for(j=1,d, s = nfeltadd(nf, s, nfeltmul(nf, (-1)^(j+1)/j, nfeltpow(nf, xx, j))));
  s
};
locrank(pol, p, d) = {
  my(F = bnfinit(pol, 1), nf = F.nf, prs = idealprimedec(nf, p), rows = List(), U = F.fu, Qs = List());
  for(i=1,#prs, if(prs[i].e == d, listput(Qs, prs[i])));
  if(#Qs == 0, error("no prime with e = d"));
  my(M = matrix(#U, 0));
  for(qi=1,#Qs, my(Q = Qs[qi], f = Q.f, modpr = nfmodprinit(nf, Q), pi = Q.gen[2], N = p^f - 1, B = matrix(#U, d * f));
    if(nfeltval(nf, pi, Q) != 1, pi = nfeltadd(nf, pi, p); if(nfeltval(nf, pi, Q) != 1, error("no uniformizer")));
    for(a=1,#U, my(dg = locdigits(nf, loclog(nf, nfalgtobasis(nf, U[a]), N, d), pi, d, modpr, f)); for(j=1,#dg, B[a,j] = Mod(dg[j], p)));
    M = concat(M, B));
  [F.cyc, #U, if(#U, matrank(M), 0)]
};
fieldF(p, d) = {
  my(K = bnfinit(y^2+1,1), P = idealprimedec(K,p)[1], R = bnrinit(K,P,1));
  subst(polredbest(bnrclassfield(R, matdiagonal([d]), 2)), x, t)
};
fieldL(p, d, q) = subst(polredbest(polcompositum(subst(fieldF(p, d), t, x), x^2 + q)[1]), x, t);
