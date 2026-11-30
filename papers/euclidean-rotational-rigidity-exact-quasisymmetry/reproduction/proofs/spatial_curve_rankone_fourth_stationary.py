"""Recover the lowest fourth physical curl weight at a finite-speed rank-one zero."""
from flint import fmpq

from spatial_curve_critical_clock.raw_fourth import R, G, build, names


def verify():
    row = build()[3][0, 3]
    weights = {name: 0 for name in names}
    weights.update(a=1, ia=-1, w=2)
    for j in range(1, 9):
        weights[f'L{j}'] = weights[f'M{j}'] = 2
    weight = tuple(weights[name] for name in names)
    rank_slots = names.index('A'), names.index('h30')
    leading = {}
    for monomial, coefficient in row.to_dict().items():
        if any(monomial[j] for j in rank_slots):
            continue
        valuation = sum(int(degree)*v for degree, v in zip(monomial, weight))
        assert valuation >= -4
        if valuation == -4:
            leading[monomial] = coefficient
    L, h, ia = G['L0'], G['h40'], G['ia']
    assert R.from_dict(leading) == -ia**4*(fmpq(2, 3)*L**3+16*L*h)
    c = G['k']
    value = -fmpq(2, 3)*(-c)**3-16*(-c)*(-c*c/8)
    assert value == -fmpq(4, 3)*c**3
    print("The fourth physical curl forces -4*c^3/3=0 at a regular rank-one zero.")


if __name__ == '__main__':
    verify()
