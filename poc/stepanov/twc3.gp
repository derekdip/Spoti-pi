ff2i(c) = if(type(c) == "t_FFELT", lift(polcoef(c.pol, 0)), lift(c));
v2field(h, p) = {
  my(K = nfinit(y^2+1), R = rnfequation(K, h, 1), P = R[1], ai = R[2], kk = R[3], B = polredbest(P, 1),
     T = B[1], th = lift(B[2]), iN = subst(lift(ai), x, th) % T, xP = (th - kk*iN) % T,
     N = nfinit([T, [p]]), prs = idealprimedec(N, p), Q = 0, e = (p-1)/2, w);
  w = nfeltdiv(N, 1, nfalgtobasis(N, xP));
  for(j=1,#prs, if(prs[j].e == e && nfeltval(N, w, prs[j]) == 1, Q = prs[j]));
  if(Q == 0, error("no ramified prime with v(1/xP) = 1"));
  my(G = nfgaloisconj(N), ib = nfalgtobasis(N, iN), aut = List(), modpr = nfmodprinit(N, Q), lam = List());
  for(j=1,#G, if(nfgaloisapply(N, G[j], ib) == ib, listput(aut, G[j]);
      listput(lam, ff2i(nfmodpr(N, nfeltdiv(N, nfgaloisapply(N, G[j], w), w), modpr)))));
  [N, Q, modpr, w, Vec(aut), Vec(lam)]
};
v2digits(N, z, w, modpr, d) = {
  my(out = vector(d), r = z);
  for(i=0,d-1, my(c = nfmodpr(N, nfeltdiv(N, r, nfeltpow(N, w, i)), modpr), cl = ff2i(c));
    out[i+1] = cl; r = nfeltadd(N, r, nfeltmul(N, -cl, nfeltpow(N, w, i))));
  out
};
v2proj(N, L, w, modpr, aut, lam, p, k, d) = {
  my(E = 0);
  for(j=1,#aut, E = nfeltadd(N, E, nfeltmul(N, lift(Mod(lam[j], p)^(-k/2)), nfgaloisapply(N, aut[j], L))));
  v2digits(N, E, w, modpr, d)
};
