\\ For F = relative-degree-d subfield of the ray class field mod P over K = Q(i): image of the global units
\\ (with all K-conjugates) in U^1/(U^1)^p at the totally ramified prime Q above P, via the p-adic log.
dig(nf, w, pi, d, modpr) = {
  my(v = vector(d));
  for(i=1,d, my(c = nfmodprlift(nf, nfmodpr(nf, nfeltdiv(nf, w, nfeltpow(nf, pi, i)), modpr), modpr));
    v[i] = c; w = nfeltadd(nf, w, nfeltmul(nf, -c, nfeltpow(nf, pi, i))));
  v
};
llog(nf, u, p, d) = {
  my(xx = nfeltadd(nf, nfeltpow(nf, u, p-1), -1), s = 0);
  for(j=1,d, s = nfeltadd(nf, s, nfeltmul(nf, (-1)^(j+1)/j, nfeltpow(nf, xx, j))));
  s
};
\\ returns [class group, #fund units, matrix M (rows: sigma^j u_a, cols: digits 1..d) mod p, sigma]
unitdata(p, d, which) = {
  my(K = bnfinit(y^2+1,1), P = idealprimedec(K,p)[which], R = bnrinit(K,P,1));
  my(pol = subst(polredbest(bnrclassfield(R, matdiagonal([d]), 2)), x, t), F = bnfinit(pol,1), nf = F.nf);
  my(prs = idealprimedec(nf,p), Q = 0);
  for(i=1,#prs, if(prs[i].e == d, Q = prs[i]));
  if(Q == 0, error("no totally ramified prime"));
  my(aut = nfgaloisconj(nf), sq = nfroots(nf, x^2+1)[1], G = List());
  for(j=1,#aut, if(nfgaloisapply(nf, aut[j], sq) == sq, listput(G, aut[j])));
  if(#G != d, error("not d K-automorphisms"));
  my(sig = 0);
  for(j=1,#G, my(s = G[j], tt = s, o = 1); while(tt != t, tt = nfgaloisapply(nf, s, tt); o++); if(o == d, sig = s; break));
  my(U = F.fu, modpr = nfmodprinit(nf, Q), pi = Q.gen[2]);
  if(nfeltval(nf, pi, Q) != 1, error("gen not uniformizer"));
  my(M = matrix(#U * d, d), row = 0);
  for(a=1,#U, my(su = nfalgtobasis(nf, U[a]));
    for(j=0,d-1, row++; my(dg = dig(nf, llog(nf, su, p, d), pi, d, modpr));
      for(i=1,d, M[row,i] = Mod(polcoef(nfmodpr(nf, dg[i], modpr).pol, 0), p));
      su = nfgaloisapply(nf, sig, su)));
  [F.cyc, #U, M, sig]
};
