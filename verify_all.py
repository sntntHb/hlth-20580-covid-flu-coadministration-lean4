import random
from fractions import Fraction
rng = random.Random(20580)
for _ in range(5000):
    u1 = Fraction(rng.randint(40, 95), 100); r2 = Fraction(rng.randint(30, 70), 100); c = r2 + Fraction(rng.randint(1, 29), 100)
    assert u1 * c - u1 * r2 == u1 * (c - r2) > 0
    a = Fraction(rng.randint(70, 100), 100); e = Fraction(rng.randint(50, 95), 100)
    assert (r2 * e < c * a * e) == (r2 < c * a)
assert Fraction(9, 10) * Fraction(19, 20) - Fraction(3, 5) == Fraction(51, 200) > 0
print("HLTH-20580 VERIFY_ALL_PASS (5000 trials)")
