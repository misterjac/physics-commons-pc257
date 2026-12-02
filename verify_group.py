"""Compute reduced-state spectra of two finite-group quantum-double vacua."""

from collections import Counter, defaultdict
from itertools import permutations, product


# Embed the cycle 0-1-2-3-0 on a sphere, with 02 drawn inside and 13
# outside. The resulting cellular embedding is the boundary of a tetrahedron.
# Thickening the cycle gives the annulus. B comprises the two opposite arcs.
EDGES = ((0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (1, 3))
CUTS = {
    "AB": (0, 1, 3),
    "BC": (1, 2, 3),
    "B": (1, 3),
    "ABC": (0, 1, 2, 3),
}


def gauge_configurations(elements, identity, edge_value):
    """Enumerate the vacuum support in the edge basis, fixing h_0 = e."""
    configurations = []
    for other in product(elements, repeat=3):
        labels = (identity, *other)
        configurations.append(
            tuple(edge_value(labels[u], labels[v]) for u, v in EDGES)
        )
    assert len(set(configurations)) == len(configurations)
    return configurations


def flat_spectrum(configurations, cut):
    """Compute G = C C^T and G^2 with integers, for the 0/1 amplitude matrix C."""
    complement = tuple(i for i in range(len(EDGES)) if i not in cut)
    columns = defaultdict(list)
    for configuration in configurations:
        inside = tuple(configuration[i] for i in cut)
        outside = tuple(configuration[i] for i in complement)
        columns[outside].append(inside)

    gram = defaultdict(Counter)
    for column in columns.values():
        for i in column:
            gram[i].update(column)

    square = defaultdict(Counter)
    for i, row in gram.items():
        for j, first in row.items():
            for k, second in gram[j].items():
                square[i][k] += first * second

    trace = sum(row[i] for i, row in gram.items())
    trace_square = sum(row[i] for i, row in square.items())
    assert trace == len(configurations)
    factor, remainder = divmod(trace_square, trace)
    assert factor > 0 and remainder == 0
    for i, row in gram.items():
        assert square[i] == {j: factor * value for j, value in row.items()}
    # G is real symmetric and G^2 = factor * G, so this gives the full
    # nonzero spectrum of the normalized reduced state G / trace.
    rank, remainder = divmod(trace, factor)
    assert remainder == 0
    return rank


def permutation_edge_value(source, target):
    """Return source^{-1} composed with target in the permutation group."""
    inverse = tuple(source.index(j) for j in range(len(source)))
    return tuple(inverse[j] for j in target)


def verify(name, elements, identity, edge_value):
    configurations = gauge_configurations(elements, identity, edge_value)
    ranks = {cut: flat_spectrum(configurations, edges) for cut, edges in CUTS.items()}
    print(f"{name}, {len(configurations)} equal-amplitude edge configurations")
    for cut, rank in ranks.items():
        print(f"  {cut}: rank {rank}, eigenvalue 1/{rank} with multiplicity {rank}")
    numerator = ranks["AB"] * ranks["BC"]
    denominator = ranks["B"] * ranks["ABC"]
    assert numerator == len(elements) ** 2 * denominator
    print(f"  exp(I(A:C|B)) = {numerator // denominator}")
    return ranks


if __name__ == "__main__":
    cyclic = {}
    for d in (2, 3, 4, 6):
        cyclic[d] = verify(f"Z{d}", range(d), 0, lambda source, target: (target - source) % d)
    assert all(cyclic[6][cut] == cyclic[2][cut] * cyclic[3][cut] for cut in CUTS)
    print("Z6 = Z2 x Z3: the four independently computed flat spectra factor")
    verify("S3", tuple(permutations(range(3))), (0, 1, 2), permutation_edge_value)
