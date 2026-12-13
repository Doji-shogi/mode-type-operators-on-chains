"""
Mode-type operators on a finite chain: computational verification.

Definition (Horiuchi).  Let L be a totally ordered set and f : I -> L.
For a, b in I,
      a *_f b  =  sup { c in [a^b, a v b] : f(c) = m },
      m = sup { f(x) : x in [a^b, a v b] }.
On a finite chain I = L_n = {0, 1, ..., n-1} the regularity conditions (I), (II)
hold automatically for every f, so every f : L_n -> L_n yields an operator.

Reference for the counts compared against:
  De Baets / Mas, Monserrat, Torrens: the number of idempotent discrete
  uninorms on a chain of n elements is 2^(n-1).
"""
from itertools import product

# ---------------------------------------------------------------- operator
def table(f):
    """Operation table of *_f on L_n, given f as a list of length n."""
    n = len(f)
    T = [[0]*n for _ in range(n)]
    for a in range(n):
        for b in range(n):
            lo, hi = min(a, b), max(a, b)
            m = max(f[lo:hi+1])
            T[a][b] = max(c for c in range(lo, hi+1) if f[c] == m)
    return T

# ---------------------------------------------------------------- properties
def props(T):
    n = len(T)
    R = {}
    R['commutative'] = all(T[a][b] == T[b][a] for a in range(n) for b in range(n))
    R['idempotent']  = all(T[a][a] == a for a in range(n))
    R['averaging']   = all(min(a,b) <= T[a][b] <= max(a,b)
                           for a in range(n) for b in range(n))
    R['monotone']    = all(T[a][c] <= T[b][c]
                           for a in range(n) for b in range(a, n) for c in range(n))
    R['associative'] = all(T[T[a][b]][c] == T[a][T[b][c]]
                           for a, b, c in product(range(n), repeat=3))
    R['quasitrivial'] = all(T[a][b] in (a, b) for a in range(n) for b in range(n))
    R['neutral']   = [e for e in range(n) if all(T[e][x] == x for x in range(n))]
    R['absorbing'] = [z for z in range(n) if all(T[z][x] == z for x in range(n))]
    return R

def show(f, title):
    T = table(f); n = len(f); R = props(T)
    print(f"--- {title}")
    print(f"    f = {f}")
    print("    " + "  ".join(f"{k}={R[k]}" for k in
          ('commutative','associative','monotone','averaging','idempotent')))
    print(f"    quasitrivial={R['quasitrivial']}  neutral={R['neutral']}  absorbing={R['absorbing']}")
    print("      *  " + " ".join(str(j) for j in range(n)))
    for i in range(n):
        print(f"      {i}  " + " ".join(str(T[i][j]) for j in range(n)))
    return T

# ---------------------------------------------------------------- enumeration
def mode_ops(n):
    """All distinct mode-type operators on L_n."""
    s = set()
    for f in product(range(n), repeat=n):
        s.add(tuple(map(tuple, table(list(f)))))
    return s

def all_internal_ops(n):
    """Brute force: ALL commutative, associative, monotone, averaging
    operations on L_n (averaging forces idempotency and a <= a*b <= b)."""
    pairs = sorted(((a, b) for a in range(n) for b in range(a+1, n)),
                   key=lambda p: p[1]-p[0])
    T = [[0]*n for _ in range(n)]
    for a in range(n):
        T[a][a] = a
    assigned = [[False]*n for _ in range(n)]
    for a in range(n):
        assigned[a][a] = True
    out = set()

    def mono_ok(a, b):
        for x, y in ((a, b), (b, a)):
            for u in range(n):
                if assigned[u][y]:
                    if u < x and T[u][y] > T[x][y]: return False
                    if u > x and T[u][y] < T[x][y]: return False
        return True

    def rec(i):
        if i == len(pairs):
            for a in range(n):
                for b in range(n):
                    for c in range(n):
                        if T[T[a][b]][c] != T[a][T[b][c]]:
                            return
            out.add(tuple(map(tuple, T)))
            return
        a, b = pairs[i]
        for v in range(a, b+1):                 # averaging: a <= a*b <= b
            T[a][b] = T[b][a] = v
            assigned[a][b] = assigned[b][a] = True
            if mono_ok(a, b):
                rec(i+1)
            assigned[a][b] = assigned[b][a] = False
        T[a][b] = T[b][a] = 0

    rec(0)
    return out

def catalan(k):
    c = 1
    for i in range(k):
        c = c * 2 * (2*i + 1) // (i + 2)
    return c

# ---------------------------------------------------------------- main
if __name__ == "__main__":
    print("=" * 72)
    print("1. Examples")
    print("=" * 72)
    T = show([0, 1, 9, 8, 7, 6, 5], "STRICTLY UNIMODAL, peak at c=2")
    med = lambda a, b, al: sorted([a, b, al])[1]
    print("    equals median(a,b,2) for all a,b ?",
          all(T[a][b] == med(a, b, 2) for a in range(7) for b in range(7)))
    print("    NOTE: strictness matters. With f=[0,1,3,1,0,0,0] (flat tail)")
    T2 = table([0, 1, 3, 1, 0, 0, 0])
    print("          4*5 =", T2[4][5], "but median(4,5,2) =", med(4, 5, 2))
    print()
    show([6, 5, 4, 0, 4, 5, 6], "SINGLE VALLEY at c=3  (an idempotent uninorm)")
    print()
    show([0, 3, 1, 0, 1, 3, 0], "TWO EQUAL PEAKS at c=1 and c=5  (outside the uninorm world)")
    print()
    show([0, 1, 0], "SMALLEST OPERATOR OUTSIDE THE UNINORM WORLD (n=3)")

    print()
    print("=" * 72)
    print("2. Enumeration on L_n")
    print("=" * 72)
    print(" n | mode-type | Catalan C_n | all comm+assoc+mono+averaging | equal?"
          " | uninorms 2^(n-1) | outside")
    for n in range(2, 8):
        M = mode_ops(n)
        uni = sum(1 for T in M
                  if any(all(T[e][x] == x for x in range(n)) for e in range(n)))
        qt = sum(1 for T in M
                 if all(T[a][b] in (a, b) for a in range(n) for b in range(n)))
        assert uni == qt, "neutral element and quasitriviality should coincide"
        if n <= 6:
            A = all_internal_ops(n)
            eq, na = str(M == A), str(len(A))
        else:
            eq, na = "-", "(not run: search space too large)"
        print(f" {n} | {len(M):9d} | {catalan(n):11d} | {na:>29s} | {eq:>6s}"
              f" | {2**(n-1):16d} | {len(M) - 2**(n-1)}")
    print()
    print("  'equal?' = the mode-type operators are exactly ALL commutative,")
    print("  associative, monotone, averaging operations on L_n.")
    print("  'uninorms' counts those with a neutral element; for mode-type")
    print("  operators this coincides with quasitriviality, and matches the")
    print("  known count 2^(n-1) of idempotent discrete uninorms.")
