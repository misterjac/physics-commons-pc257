"""Verify exact reduced spectra of a quantum-double vacuum under a boundary gate."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product


# The cycle 0-1-2-3-0 lies between 02 (inside) and 13 (outside) on the sphere.
# Subdivide 02 into 04 and 42, then double 04 by adding a parallel edge.
EDGES = ((0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (0, 4), (4, 2), (1, 3))
X, Y = 4, 5
B = {1, 3}
C = {2}
A_MINUS, A, A_PLUS = {0}, {0, X}, {0, X, Y}
NORM = 400


def amplitudes(dressed):
    """Amplitudes are integers in units of 1/20, with vertex 0 fixed to zero."""
    state = Counter()
    for other in product(range(2), repeat=4):
        labels = (0, *other)
        bits = tuple(labels[u] ^ labels[v] for u, v in EDGES)
        assert bits[X] == bits[Y]
        if dressed and bits[X] == 1:
            # On the target, U|1>=(3|0>+4|1>)/5, U|0>=(4|0>-3|1>)/5.
            flipped = bits[:Y] + (0,) + bits[Y + 1 :]
            state[flipped] += 3
            state[bits] += 4
        else:
            state[bits] += 5
    assert sum(value**2 for value in state.values()) == NORM
    return state


def reduced_gram(state, cut):
    columns = defaultdict(list)
    for bits, amplitude in state.items():
        inside = tuple(bit for i, bit in enumerate(bits) if i in cut)
        outside = tuple(bit for i, bit in enumerate(bits) if i not in cut)
        columns[outside].append((inside, amplitude))
    gram = defaultdict(Counter)
    for column in columns.values():
        for i, a in column:
            for j, b in column:
                gram[i][j] += a * b
    return gram


def check_spectrum(state, cut, expected):
    """Prove the claimed spectrum using an annihilating polynomial and traces."""
    gram = reduced_gram(state, cut)
    # expected maps positive eigenvalues of the integer Gram matrix to counts.
    # G is real symmetric. Check G prod_lambda (G-lambda I) = 0 entry by entry.
    polynomial = gram
    for eigenvalue in expected:
        result = defaultdict(Counter)
        for i, row in polynomial.items():
            for j, first in row.items():
                for k, second in gram[j].items():
                    result[i][k] += first * second
                result[i][j] -= eigenvalue * first
        polynomial = result
    assert all(value == 0 for row in polynomial.values() for value in row.values())

    # For one or two distinct positive roots the two moments fix their counts.
    assert 1 <= len(expected) <= 2
    trace = sum(row[i] for i, row in gram.items())
    trace_square = sum(value**2 for row in gram.values() for value in row.values())
    assert trace == sum(k * m for k, m in expected.items()) == NORM
    assert trace_square == sum(k**2 * m for k, m in expected.items())


def entropy_power(spectrum):
    """exp(400 S) is rational because the normalized eigenvalues are k/400."""
    value = Fraction(1)
    for k, count in spectrum.items():
        value *= Fraction(NORM, k) ** (k * count)
    return value


def verify(label, state, region_a, spectrum_ab, spectrum_abc):
    cuts = {"AB": region_a | B, "BC": B | C, "B": B, "ABC": region_a | B | C}
    spectra = {"AB": spectrum_ab, "BC": {50: 8}, "B": {100: 4}, "ABC": spectrum_abc}
    for name in cuts:
        check_spectrum(state, cuts[name], spectra[name])
    powers = {name: entropy_power(spectrum) for name, spectrum in spectra.items()}
    assert powers["AB"] * powers["BC"] == 4**NORM * powers["B"] * powers["ABC"]
    details = []
    for name, spectrum in spectra.items():
        entries = ", ".join(f"{Fraction(k, NORM)} x {m}" for k, m in spectrum.items())
        details.append(f"{name} [{entries}]")
    print(f"{label}: " + ", ".join(details) + ", exp(I) = 4")
    return powers


if __name__ == "__main__":
    vacuum = amplitudes(dressed=False)
    verify("bare A-", vacuum, A_MINUS, {50: 8}, {100: 4})
    before = verify("bare A", vacuum, A, {25: 16}, {50: 8})
    verify("bare A+", vacuum, A_PLUS, {50: 8}, {100: 4})
    after = verify("dressed A", amplitudes(dressed=True), A, {40: 8, 10: 8}, {80: 4, 20: 4})
    assert after["AB"] < before["AB"]
    assert after["ABC"] < before["ABC"]
    assert after["AB"] / before["AB"] == after["ABC"] / before["ABC"]
    print("S(AB) and S(ABC) decrease by the same strictly positive amount.")
