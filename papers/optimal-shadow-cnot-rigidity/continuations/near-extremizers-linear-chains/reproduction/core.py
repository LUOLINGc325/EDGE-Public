"""Exact finite-core check. Python >=3.10, standard library only.

Order bits of the input by (s,y_1,...,y_d), output by (t,z_1,...,z_d).
s is the sum of the n ordinary inputs. Ordinary output i is x_i+t.
Columns are packed with the first bit least significant.
"""
from collections import Counter


def weight(x):
    return ((x | (x >> 1)) & 21).bit_count()  # 0 <= x < 64


def check(d, e):
    n = 7 if e else 8   # Change by two without reducing any row weight for larger n.
    length = 2*(1+d)
    size = 1 << length
    columns = []
    total = 0
    scores = Counter()
    minima = Counter()

    def least_weight():
        def hit(pair, u):
            return any((u & c).bit_count() % 2 for c in pair)
        result = n+d
        for i in range(1+d):  # one ordinary representative, then the d exceptions
            for b in (1, 2, 3):
                u = b << (2*i)
                plain = columns[:2]
                own = [plain[0] ^ 1, plain[1] ^ 2] if i == 0 else plain
                w = (n-1)*hit(plain, u) + hit(own, u)
                w += sum(hit(columns[j:j+2], u) for j in range(2, length, 2))
                result = min(result, w)
        return result

    # For a packed output b assign its contribution to the leading coefficient.
    reward = [3**(d-weight(b >> 2)) if b & 3 else 0 for b in range(size)]
    # If a column prefix maps a, adding column c maps a+2^i to its old image XOR c.
    # Store images only for arguments where each completed exceptional pair is nonzero.
    def visit(i, images):
        nonlocal total
        if i == length:
            value = sum(reward[b] for b in images)
            scores[value] += 1
            total += 1
            if value == 3*5**d:
                minima[least_weight()] += 1
            return
        # For each prior column b_j require
        # <c,b_j>_{diag(eJ,J_d)} + <P e_i,P b_j> + <P c,P e_j>
        #    = <e_i,e_j>_{diag(0,J_d)}, P selects the first pair.
        # The constraints are scalar linear equations in the bits of c.
        opts = (1 << size)-1
        for j,b in enumerate(columns):
            swapped = ((b & 21) << 1) | ((b & 42) >> 1)
            mask = (swapped if e else (swapped & ~3)) ^ ((1 << (j ^ 1)) if j < 2 else 0)
            rhs = int(i >= 2 and (i ^ 1) == j) ^ (((b >> (i ^ 1)) & 1) if i < 2 else 0)
            opts &= solution[mask][rhs]
        while opts:
            bit = opts & -opts
            opts -= bit
            c = bit.bit_length()-1
            columns.append(c)
            new = [b ^ c for b in images]
            if i >= 3 and i % 2:  # Keep 01, 10, 11; discard the 00 input choice.
                visit(i+1, images[len(images)//2:] + new)
            else:
                visit(i+1, images + new)
            columns.pop()

    solution = []
    for mask in range(size):
        odd = sum(1 << b for b in range(size) if (b & mask).bit_count() % 2)
        solution.append((((1 << size)-1) ^ odd, odd))
    visit(0, [0])
    assert max(scores) == 3*5**d
    assert min(minima) >= 7
    print(d, n, total, max(scores), scores[max(scores)], dict(minima), flush=True)


if __name__ == "__main__":
    print("d n total max leading_ties {least_row_weight:count}")
    for exceptions in range(3):
        for parity in range(2):
            check(exceptions, parity)
