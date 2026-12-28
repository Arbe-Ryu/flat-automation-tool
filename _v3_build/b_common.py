import re, sys
class Doc:
    def __init__(s, t): s.t = t
    def rep(s, old, new, count=1):
        n = s.t.count(old)
        if n != count:
            raise SystemExit(f"REPLACE COUNT {n}!={count}: {old[:120]!r}")
        s.t = s.t.replace(old, new)
    def sect(s, start, end, new):
        a = s.t.find(start)
        if a < 0 or s.t.count(start) != 1: raise SystemExit(f"SECT start? {start!r} {s.t.count(start)}")
        b = s.t.find(end, a + len(start))
        if b < 0: raise SystemExit(f"SECT end? {end!r}")
        s.t = s.t[:a] + new + s.t[b:]
    def after(s, anchor, new):
        if s.t.count(anchor) != 1: raise SystemExit(f"AFTER {anchor!r} {s.t.count(anchor)}")
        s.t = s.t.replace(anchor, anchor + new)
    def before(s, anchor, new):
        if s.t.count(anchor) != 1: raise SystemExit(f"BEFORE {anchor!r} {s.t.count(anchor)}")
        s.t = s.t.replace(anchor, new + anchor)
def frag(n): return open(f'/workspace/flat-tool/_v3_build/frag/{n}').read()
