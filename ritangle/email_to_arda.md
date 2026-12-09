**To:** Arda Simsek
**Subject:** Ritangle Q21, Q22 and Q28: answers and working

Hi Arda,

Here are our answers for Q21 and Q22, plus where we are on Q28. Each answer comes from checking every arrangement of the numbers in a Python script, and each result was checked a second way.

---

**Q21: U = 12**

Numbers used: A = 1, B = 14, C = 4.

The line x/a + y/b = 1 can be rewritten as bx + ay − ab = 0. The distance from the point (p, 0) to that line is

  d = |b(p − a)| / √(a² + b²)

| Point (p, 0) | Line | Distance |
|---|---|---|
| (1, 0) | x/14 + y/4 = 1 | 3.5714 |
| (1, 0) | x/4 + y/14 = 1 | 2.8846 |
| **(14, 0)** | **x/1 + y/4 = 1** | **12.6119** |
| (14, 0) | x/4 + y/1 = 1 | 2.4254 |
| (4, 0) | x/1 + y/14 = 1 | 2.9924 |
| (4, 0) | x/14 + y/1 = 1 | 0.7125 |

The largest distance is 4 × 13 / √17 = 52/√17 ≈ 12.6119, so **U = 12**.
Check: the foot of the perpendicular was also found by vector projection, and it gives the same six distances.

---

**Q22: V = 17**

Numbers used: D = 17, E = 5, F = 19. The nth term is first + (n − 1) × difference.

| First term | Difference | Position | Term | Prime? |
|---|---|---|---|---|
| 17 | 5 | 19 | 107 | Yes |
| 17 | 19 | 5 | 93 = 3 × 31 | No |
| **5** | **17** | **19** | **311** | **Yes** |
| 5 | 19 | 17 | 309 = 3 × 103 | No |
| 19 | 17 | 5 | 87 = 3 × 29 | No |
| 19 | 5 | 17 | 99 = 9 × 11 | No |

The largest prime is 311. √311 ≈ 17.635, so **V = 17**.
Check: each term was also built step by step from the sequence, and its primality was tested two separate ways.

---

**Q28: β still to come (we need X, Y, Z)**

X, Y and Z come from Q24 to Q26, and those aren't in our list of letters yet. The method is ready, though. The three boxes are:
- the angle at the bottom-left corner,
- the base next to that angle,
- the side opposite that angle.

That is the "ambiguous case" (two sides and a non-included angle), so a single arrangement can give 0, 1 or 2 triangles. The unknown third side s solves

  s = c·cos θ ± √(a² − c²·sin²θ),  and the area is ½·c·s·sin θ.

The script tries all 6 arrangements, keeps every valid triangle (s > 0), and checks each area again with the shoelace formula on coordinates. Once we have X, Y and Z, running `python3 q21_q22_q28.py X Y Z` prints β. The stage 3 code is α + β to 4 d.p., and that also needs α from Q27, which will use U = 12 and V = 17.

---

The full script is below.

Cheers,
Hugo

```python
"""Ritangle Q21, Q22 and Q28 solver.

Letter values (answers to earlier clues): A=1, B=14, C=4, D=17, E=5, F=19.
Every case is brute-forced over all arrangements, then checked a second way.
"""
from itertools import permutations
from math import sqrt, sin, cos, radians, isqrt, floor
from fractions import Fraction
import sys

A, B, C = 1, 14, 4
D, E, F = 17, 5, 19

# ---------------------------------------------------------------- Q21
# Point (p, 0); line x/a + y/b = 1  <=>  b x + a y - a b = 0.
# Distance = |b p + a*0 - a b| / sqrt(a^2 + b^2) = |b| |p - a| / sqrt(a^2 + b^2)
def dist_formula(p, a, b):
    return abs(b * p - a * b) / sqrt(a * a + b * b)

# Check 2: drop the perpendicular by vector projection (no formula reused)
def dist_projection(p, a, b):
    # two points on the line: its intercepts (a,0) and (0,b)
    x1, y1, x2, y2 = a, 0, 0, b
    dx, dy = x2 - x1, y2 - y1
    t = ((p - x1) * dx + (0 - y1) * dy) / (dx * dx + dy * dy)
    fx, fy = x1 + t * dx, y1 + t * dy            # foot of perpendicular
    return sqrt((p - fx) ** 2 + (0 - fy) ** 2)

print("Q21: point (p,0), line x/a + y/b = 1")
print(f"{'p':>3} {'a':>3} {'b':>3} {'distance':>12} {'check':>12}")
q21 = []
for p, a, b in permutations([A, B, C]):
    d1, d2 = dist_formula(p, a, b), dist_projection(p, a, b)
    assert abs(d1 - d2) < 1e-12
    q21.append((d1, p, a, b))
    print(f"{p:>3} {a:>3} {b:>3} {d1:>12.6f} {d2:>12.6f}")
best = max(q21)
U = floor(best[0])
print(f"Largest distance = {best[0]:.6f} at point ({best[1]},0), "
      f"line x/{best[2]} + y/{best[3]} = 1  (exactly 52/sqrt(17))")
print(f"U = {U}\n")

# ---------------------------------------------------------------- Q22
def is_prime(n):
    if n < 2:
        return False
    return all(n % k for k in range(2, isqrt(n) + 1))

def is_prime_check2(n):          # independent check: count divisors
    return n > 1 and sum(1 for k in range(1, n + 1) if n % k == 0) == 2

print("Q22: term_n = first + (n - 1) * difference")
print(f"{'first':>5} {'diff':>5} {'n':>3} {'term':>6}  prime?")
primes = []
for a1, d, n in permutations([D, E, F]):
    term = a1 + (n - 1) * d
    # check 2: build the sequence term by term
    seq = [a1 + k * d for k in range(n)]
    assert seq[-1] == term
    pr = is_prime(term)
    assert pr == is_prime_check2(term)
    print(f"{a1:>5} {d:>5} {n:>3} {term:>6}  {pr}")
    if pr:
        primes.append(term)
P = max(primes)
V = isqrt(P)
print(f"Largest prime = {P}, sqrt = {sqrt(P):.6f}")
print(f"V = {V}\n")

# ---------------------------------------------------------------- Q28
# Boxes: the angle at the bottom-left vertex (degrees), the base next to it,
# and the side opposite that angle.  That is the SSA ("ambiguous") case:
# angle t, adjacent side c, opposite side a.  The third side s satisfies
#   a^2 = c^2 + s^2 - 2 c s cos t  =>  s = c cos t +/- sqrt(a^2 - c^2 sin^2 t)
# and each positive s gives a triangle of area (1/2) c s sin t.
def q28_triangles(X, Y, Z):
    out = []
    for t, c, a in permutations([X, Y, Z]):
        if not 0 < t < 180:
            continue
        T = radians(t)
        disc = a * a - (c * sin(T)) ** 2
        if disc < -1e-12:
            continue
        roots = {c * cos(T) + sqrt(max(disc, 0)), c * cos(T) - sqrt(max(disc, 0))}
        for s in roots:
            if s <= 1e-12:
                continue
            area = 0.5 * c * s * sin(T)
            # check 2: put the triangle on coordinates and use the shoelace formula
            P0, P1 = (0, 0), (c, 0)
            P2 = (s * cos(T), s * sin(T))
            assert abs(sqrt((P2[0] - c) ** 2 + P2[1] ** 2) - a) < 1e-9
            shoelace = abs(P1[0] * P2[1] - P2[0] * P1[1]) / 2
            assert abs(shoelace - area) < 1e-9
            out.append((area, t, c, a, s))
    return sorted(out)

if len(sys.argv) == 4:
    X, Y, Z = map(float, sys.argv[1:])
    tris = q28_triangles(X, Y, Z)
    print(f"Q28 with X={X}, Y={Y}, Z={Z}:")
    for area, t, c, a, s in tris:
        print(f"  angle {t:g} deg, base {c:g}, opposite side {a:g}, "
              f"third side {s:.6f}, area {area:.6f}")
    print(f"beta (smallest area) = {tris[0][0]:.6f}")
else:
    print("Q28: run again as  python3 q21_q22_q28.py X Y Z  once X, Y, Z are known.")
```
