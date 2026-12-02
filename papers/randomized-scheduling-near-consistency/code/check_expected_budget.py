"""Exact finite check of the correct-input rank ledger; not a universal proof."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from pathlib import Path
import json


def opt(y):
    return sum((len(y)-i)*v for i, v in enumerate(sorted(y)))


def enumerate_correct(y, threshold, beta):
    bins = {}
    for i, v in enumerate(y):
        a = min(y)
        while 2*a <= v:
            a *= 2
        bins.setdefault(a, []).append(i)
    phases = list(sorted(bins.items()))
    paths = 0
    repeats = 0
    bound = F(0)
    for a, _ in phases:
        count = sum(v >= a for v in y)
        if count >= threshold:
            bound += (count-1)*beta*a/2

    def visit(k, service, clock, completions, ledger, probability):
        nonlocal paths, repeats
        if k == len(phases):
            cost = sum(completions)
            assert cost-opt(y) == ledger, (y, service, cost, ledger)
            paths += 1
            return probability*cost
        a, group = phases[k]
        ids = [i for i, v in enumerate(y) if service[i] < v]
        # On correct inputs with sorted y, ids is exactly the predicted tail.
        assert ids == [i for i, v in enumerate(y) if v >= a]
        choices = ids if len(ids) >= threshold else [None]
        total = F(0)
        for chosen in choices:
            state = list(service)
            now = clock
            complete = list(completions)
            charge = ledger
            if chosen is not None:
                tau = beta*a
                assert tau < y[chosen]
                if state[chosen] > 0:
                    repeats += 1
                amount = max(F(0), tau-state[chosen])
                charge += ids.index(chosen)*amount
                state[chosen] += amount
                now += amount
            for i in group:
                now += y[i]-state[i]
                state[i] = y[i]
                complete.append(now)
            total += visit(k+1, tuple(state), now, complete, charge,
                           probability/len(choices))
        return total

    expected = visit(0, (F(0),)*len(y), F(0), [], F(0), F(1))
    assert expected-opt(y) <= bound
    assert expected <= (1+2*beta/threshold)*opt(y)
    return paths, repeats


def main():
    cases = paths = repeats = 0
    values = tuple(map(F, [1, 2, 3, 4, 8]))
    for n in range(2, 6):
        for y in combinations_with_replacement(values, n):
            for threshold in (2, 3, 5):
                for beta in (F(1, 4), F(1, 2), F(3, 4)):
                    p, r = enumerate_correct(y, threshold, beta)
                    cases += 1
                    paths += p
                    repeats += r
    assert repeats > 0
    result = {
        'status': 'PASS', 'scope': 'finite exact rational path enumeration only',
        'parameter_instances': cases, 'sample_paths': paths,
        'repeated_probe_branches': repeats,
        'checks': ['cost - OPT equals sum((rank-1)*new_service) on every path',
                   'conditional expected rank bound with cumulative service',
                   'expected consistency 1 + 2 beta/N'],
        'lean_compiled': False,
    }
    out = Path(__file__).resolve().parents[1]/'results'/'expected_budget_checks.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
