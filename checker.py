#!/usr/bin/env python3
"""Exhaustive mirror of CautiousCountermodel.thy definitions and lemmas.
Isabelle not installed on VM 2026-12-17, distribution download failed;
this checker verifies every lemma statement in the theory file."""
import itertools, sys

W = ['W', 'V']; D = ['g', 'd']
pts = [(x, u) for x in D for u in W]
gw, gv, dw, dv = ('g','W'), ('g','V'), ('d','W'), ('d','V')
H = frozenset({gw, gv}); Q = frozenset({gw, gv, dw})
adm = [frozenset(s) for s in [{}, {gw,gv}, {dw}, {dv},
       {gw,gv,dw}, {gw,gv,dv}, {dw,dv}, {gw,gv,dw,dv}]]
Pset = [p for p in adm if H <= p]
G = H; NE = H
def ess(p, x, u):
    return (x,u) in p and all(p <= q for q in adm if (x,u) in q)
def NEholds(x, u):
    return all(all(any((y,v) in p for y in D) for v in W)
               for p in adm if ess(p, x, u))
def phi(u):
    return any((x,u) in Q and (x,u) not in H for x in D)

checks = {
 'adm_card_8': len(adm) == 8,
 'G_admissible': G in adm,
 'NE_admissible': NE in adm,
 'A1': all((p in Pset) != (frozenset(set(pts)-set(p)) in Pset) for p in adm),
 'A2': all(q in Pset for p in Pset for q in adm if p <= q),
 'A3': G in Pset,
 'A5': NE in Pset,
 'G_equation': G == frozenset(pt for pt in pts if all(pt in p for p in Pset)),
 'NE_equation': NE == frozenset(pt for pt in pts if NEholds(*pt)),
 'T3': all(any((x,v) in G for x in D) for v in W),
 'collapse_fails': phi('W') and not phi('V'),
 'tracking_absent': frozenset({gw,dw}) not in adm and frozenset({gw}) not in adm,
 'empty_essence_of_nobody': not any(ess(frozenset(), x, u) for x in D for u in W),
}
for k, v in checks.items():
    print(k, 'PASS' if v else 'FAIL')
print('ALL', 'PASS' if all(checks.values()) else 'FAIL', f"{sum(checks.values())}/{len(checks)}")
sys.exit(0 if all(checks.values()) else 1)
