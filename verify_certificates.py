"""Exact finite checks of the stabilizer quotient and Markov-sector identities."""

from collections import Counter, deque
from fractions import Fraction
from itertools import product
from math import lcm, log, prod


def check_clock_factors(primes):
    """Track basis indices and phases of a cyclic Pauli exactly modulo 2d."""
    d = prod(primes)
    phase_offset = int(d % 2 == 0)

    def apply_power(index, power):
        # g = exp(pi i * phase_offset / d) X Z, with g^d = identity.
        phase = power * (phase_offset + 2 * index + power - 1)
        return (index + power) % d, phase % (2 * d)

    powers = [(d // p) * pow(d // p, -1, p) for p in primes]
    for p, power in zip(primes, powers):
        phases = {}
        for index in range(d):
            output, phase = apply_power(index, power)
            assert all(output % other == index % other for other in primes if other != p)
            assert phases.setdefault(index % p, phase) == phase
            assert apply_power(index, p * power) == (index, 0)
    for index in range(d):
        assert apply_power(index, d) == (index, 0)
        output, phase = index, 0
        for power in powers:
            output, increment = apply_power(output, power)
            phase += increment
        assert (output, phase % (2 * d)) == apply_power(index, 1)
    print(f"d={d}: cyclic Pauli splits into exact single-prime powers, including phase")


def subgroup(generators):
    """Generate an additive subgroup of the three-ququart Pauli label space."""
    identity = (0,) * 6
    known = {identity}
    frontier = deque([identity])
    while frontier:
        current = frontier.popleft()
        for generator in generators:
            new = tuple((v + w) % 4 for v, w in zip(current, generator))
            if new not in known:
                known.add(new)
                frontier.append(new)
    return known


def select(state, sites):
    return tuple(state[i] for i in sites)


def flat_rank(configurations, sites):
    """Trace out the complement from an equal-amplitude pure vector directly."""
    complement = sorted(set(range(3)) - set(sites))
    matrix = Counter()
    for left, right in product(configurations, repeat=2):
        if select(left, complement) == select(right, complement):
            matrix[select(left, sites), select(right, sites)] += 1
    trace = sum(weight for (i, j), weight in matrix.items() if i == j)
    assert trace == len(configurations)
    purity = Fraction(sum(weight**2 for weight in matrix.values()), trace**2)
    rank = 1 / purity
    assert rank.denominator == 1
    # M^2 = (Tr M / rank) M proves that every nonzero eigenvalue is equal.
    square = Counter()
    for (i, j), left in matrix.items():
        for (k, h), right in matrix.items():
            if j == k:
                square[i, h] += left * right
    for key in matrix.keys() | square.keys():
        assert rank * square[key] == trace * matrix[key]
    return int(rank)


def check_ququart():
    # Order of coordinates is x_A,x_B,x_C,z_A,z_B,z_C for X^x Z^z.
    stabilizer = subgroup([
        (2, 0, 2, 0, 0, 0), (0, 0, 0, 1, 0, 3),
        (0, 0, 0, 2, 0, 0), (0, 0, 0, 0, 1, 0),
    ])
    ket = {(0, 0, 0), (2, 0, 2)}
    for label in stabilizer:
        shifted = set()
        for word in ket:
            assert sum(a * b for a, b in zip(label[3:], word)) % 4 == 0
            shifted.add(tuple((a + b) % 4 for a, b in zip(label[:3], word)))
        assert shifted == ket
    assert len(stabilizer) == 4**3
    ab = {g for g in stabilizer if g[2] == g[5] == 0}
    bc = {g for g in stabilizer if g[0] == g[3] == 0}
    generated = subgroup(ab | bc)
    quotient_size = len(stabilizer) // len(generated)
    assert (len(ab), len(bc), len(ab & bc), len(generated)) == (8, 8, 4, 16)
    assert quotient_size == 4
    # Index four and exponent two distinguish Z_2 x Z_2 from Z_4.
    assert all(tuple(2 * x % 4 for x in g) in generated for g in stabilizer)
    ranks = [flat_rank(ket, sites) for sites in [(0, 1), (1, 2), (1,), (0, 1, 2)]]
    assert ranks == [2, 2, 1, 1]
    assert ranks[0] * ranks[1] == quotient_size * ranks[2] * ranks[3]
    print("d=4: quotient Z_2 x Z_2; direct marginal ranks AB, BC, B, ABC = 2, 2, 1, 1; I = ln 4")


def marginal(law, sites):
    counts = Counter()
    for state, weight in law.items():
        counts[select(state, sites)] += weight
    return counts


def entropy_power(law, scale):
    """exp(scale * S), exactly rational for a common denominator scale."""
    return prod(p ** -int(scale * p) for p in law.values())


def divergence_power(law, reference, scale):
    """exp(scale * D(law || reference)), using only rational arithmetic."""
    return prod((p / reference[k]) ** int(scale * p) for k, p in law.items())


def check_sector(reference, predicate, expected_weight, invisible):
    retained = {k: p for k, p in reference.items() if predicate(k[0], k[2])}
    weight = sum(retained.values())
    assert weight == expected_weight
    state = {k: p / weight for k, p in retained.items()}
    # Every marginal denominator divides this common multiple as well.
    scale = lcm(*(p.denominator for p in state.values()))
    ab, bc, b = [marginal(state, sites) for sites in [(0, 1), (1, 2), (1,)]]
    scale_cmi = (entropy_power(ab, scale) * entropy_power(bc, scale)
                 / (entropy_power(b, scale) * entropy_power(state, scale)))
    ab_div, bc_div, b_div = [
        divergence_power(law, marginal(reference, sites), scale)
        for law, sites in [(ab, (0, 1)), (bc, (1, 2)), (b, (1,))]
    ]
    deficit = ab_div * bc_div / b_div
    assert weight ** -scale == scale_cmi * deficit
    assert max(ab_div, bc_div) <= deficit <= ab_div * bc_div
    if invisible:
        assert ab_div == bc_div == b_div == deficit == 1
        assert scale_cmi == 2**scale
        print(f"invisible sector: weight {weight}; D_AB = D_BC = 0; I = ln 2")
    else:
        assert scale_cmi > 1 and ab_div > 1 and bc_div > 1 and b_div > 1 and deficit > 1
        # Decimal values are for display. The equality and inequalities above are exact.
        cmi = (log(scale_cmi.numerator) - log(scale_cmi.denominator)) / scale
        print(f"visible sector: weight {weight}; 0 < I = {cmi:.8f} < -ln(weight) = {-log(weight):.8f}")


def check_markov():
    # Each row represents eight equiprobable units. A and C depend on B.
    a_rows = [(2, 2, 4), (1, 3, 4)]
    c_rows = [(3, 1, 4), (1, 3, 4)]
    reference = {
        (a, b, c): Fraction((b + 1) * a_rows[b][a] * c_rows[b][c], 3 * 8**2)
        for a, b, c in product(range(3), range(2), range(3))
    }
    assert sum(reference.values()) == 1 and len(set(reference.values())) > 1
    check_sector(reference, lambda a, c: (a == 2) == (c == 2), Fraction(1, 2), True)
    check_sector(reference, lambda a, c: a == c, Fraction(19, 48), False)


if __name__ == "__main__":
    for factors in [(2, 3), (2, 5), (3, 5), (2, 3, 5)]:
        check_clock_factors(factors)
    check_ququart()
    check_markov()
