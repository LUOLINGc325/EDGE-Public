"""Replay the three seed words and all coefficients. Python 3.10+."""
from itertools import product

words = {
    3 : """H0 H1 H1 C01 H1 S0 S1 H0 H1 H0 S0 H1 S1 H1 H2 H2 C12 H2 S1 S2 H2 S1 H2 S2 H2 H0 H1 H1 C01 H1 S0 S1 H0 H1 H0 S1 H1 H1 H2 C12 H2 S1 S2 H1 H1 S1 H1 H2 S2 H2 S0 S1 H2 S2""",
    4 : """S0 H0 H0 S1 H1 H1 C01 H1 S0 S1 H0 H1 S1 H0 S0 H1 H2 S3 H3 H3 C23 H3 S2 S3 H2 H3 S3 H2 S2 H3 H1 H2 H2 C12 H2 S1 S2 H1 H2 H1 S1 H2 S2 H2 H0 H1 H1 C01 H1 S0 S1 H0 H1 H0 S0 S1 H1 H3 H3 C23 H3 S2 S3 H3 H3 S3 H3 S2 H2 H2 C12 H2 S1 S2 H2 S2 S1 H2 S3 H3 H3 C23 H3 S2 S3 H3 S3 H3 S0 H0 H1 H1 C01 H1 S0 S1 H0 S0 H1 S0""",
    5 : """H3 H4 C34 H4 S3 S4 H3 H3 S3 S4 S0 H0 S1 H1 H1 C01 H1 S0 S1 H0 S0 H1 S1 H0 S0 H0 H1 H2 S3 H3 H3 C23 H3 S2 S3 H2 H3 S3 H2 S2 H3 S2 H2 H2 C12 H2 S1 S2 H2 S2 S1 H2 H2 S3 H3 H3 C23 H3 S2 S3 H2 H3 S3 H3 S4 H4 H4 C34 H4 S3 S4 H3 H4 S4 H3 H4 S4 H0 H1 H1 C01 H1 S0 S1 H0 H1 H0 S1 H1 H2 H2 C12 H2 S1 S2 H2 S1 H2 S2 H2 S2 H2 H3 H3 C23 H3 S2 S3 H2 S2 H3 H2 S2 H2 H3 S3 H3 H2 H2 C12 H2 S1 S2 H2 H2 S2 H2 H0 H1 H1 C01 H1 S0 S1 H0 H1 H0 S0 H1 S1 H1 S3 H3 S4 H4 H4 C34 H4 S3 S4 H3 S3 H4 S4 S3 H0""",
}

for n, word in words.items():
    rows = [1<<i for i in range(2*n)]
    count = 0
    for g in word.split():
        i = int(g[1])*2
        if g[0] == "C":
            j = int(g[2])*2
            assert abs(i-j) == 2
            rows[j] ^= rows[i]
            rows[i+1] ^= rows[j+1]
            count += 1
        elif g[0] == "H":
            rows[i], rows[i+1] = rows[i+1], rows[i]
        else:
            assert g[0] == "S"
            rows[i+1] ^= rows[i]
    print(n, count, rows)
    assert count == 4*n-8
    if n == 3:
        assert [x & 3 for x in rows] == [1,2]*3
        continue
    coeff = [0,0,0]
    for w in product(range(1,4), repeat=n-1):
        for v in range(4):
            x = v+sum(b<<(2*i+2) for i,b in enumerate(w))
            y = sum(((x&r).bit_count()%2)<<i for i,r in enumerate(rows))
            c = v^(y&3)
            scale = 3**sum(((y>>(2*i))&3)==0 for i in range(1,n))
            for a in range(4):
                sign = (-1)**((v&a).bit_count()%2)
                base = (3 if a==0 else -1)+(2*(-1)**((c&a).bit_count()%2) if c else 0)
                coeff[[5,3,1].index(abs(base))] += scale*sign*(1 if base>0 else -1)
    print("coefficients",coeff)
    assert coeff == {4:[375,-27,2],5:[1875,81,-6]}[n]
