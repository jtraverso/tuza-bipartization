from fractions import Fraction
from itertools import combinations_with_replacement, product


def expected_coefficients(sizes, counts):
    return tuple(
        Fraction(counts[i] * (sizes[j] - counts[j]) + counts[j] * (sizes[i] - counts[i]),
                 sizes[i] * (sizes[j] - (i == j)))
        for i, j in combinations_with_replacement(range(len(sizes)), 2)
    )


def crosses_cap(edges, cuts):
    return any(base + sum(weight * count for weight, count in zip(weights, edges)) > 62
               for base, weights in cuts)


first_cuts = {
    (0, 0): [(5, 4, 0, 0, 0)],
    (0, 1): [(5, 4, 0, 0, 0), (5, 1, 0, 2, 1)],
    (0, 2): [(5, 2, 2, 0, 0), (5, 5, 0, 0, 0), (0, 9, 0, 0, 0)],
    (0, 3): [(5, 1, 3, 0, 0), (5, 5, 0, 0, 1), (0, 3, 3, 0, 1)],
    (1, 0): [(2, 2, 0, 3, 1), (1, 3, 0, 3, 1), (4, 1, 0, 3, 1), (3, 2, 0, 3, 1)],
    (1, 1): [(4, 1, 1, 2, 1), (4, 5, 0, 0, 1)],
    (1, 2): [(4, 4, 0, 1, 1)],
    (1, 3): [(4, 1, 3, 0, 1), (4, 5, 0, 0, 1)],
}

survivors = []
count = 0
for (eta, t), choices in first_cuts.items():
    a, b = 5 - eta, 9 + eta
    cuts = []
    for x, y, u_z, u_other, z_side in choices:
        u = u_z + u_other
        q = x + y
        from_u = u * (3 - u) + u * (15 - q) + (3 - u) * q
        fixed = from_u + x + eta * z_side + (t - u_z if z_side else u_z)
        cut_weights = expected_coefficients((a, b), (x, y))
        cuts.append((fixed, (*cut_weights,
                             Fraction(a - x if z_side else x, a),
                             Fraction(b - y if z_side else y, b))))
    for za, zb in product(range(1 if eta else a + 1), range(b + 1)):
        dz = eta + t + za + zb
        if dz < 8:
            continue
        for aa, ab in product(range(7 if eta and not t else 1), range(a * b + 1)):
            bb = 61 - dz - a - aa - ab
            if not 0 <= bb <= b * (b - 1) // 2 or 2 * aa + ab + za < 4 * a or 2 * bb + ab + zb < 5 * b:
                continue
            count += 1
            row = (aa, ab, bb, za, zb)
            if not crosses_cap(row, cuts):
                survivors.append((eta, t, *row))
assert count == 5371
assert survivors == [(1, 0, aa, ab, bb, 0, 7) for aa, ab, bb in (
    (1, 14, 34), (1, 15, 33), (2, 13, 34), (2, 14, 33),
    (2, 15, 32), (3, 13, 33), (3, 14, 32),
)]

cuts = []
for a, x, y, u, v_side, z_side in (
    (1, 1, 2, 3, 0, 1), (0, 4, 0, 3, 1, 0), (1, 2, 1, 3, 0, 1), (1, 5, 3, 0, 1, 0),
):
    q = a + x + y + v_side
    from_u = u * (3 - u) + u * (15 - q) + (3 - u) * q
    fixed = from_u + (4 - a if v_side else a) + (7 - x if z_side else x) + (v_side != z_side)
    cuts.append((fixed, expected_coefficients((4, 7, 3), (a, x, y))))
count = 0
for _, _, aa, ab, bb, _, _ in survivors:
    for ax, xx, yy in product(range(ab + 1), range(22), range(4)):
        ay, xy = ab - ax, bb - xx - yy
        if ay > 12 or not 0 <= xy <= 21 or 2 * xx + xy + ax < 28 or 2 * yy + xy + ay < 15:
            continue
        count += 1
        assert crosses_cap((aa, ax, ay, xx, xy, yy), cuts)
assert count == 4108
print('PASS: 5371 first count tuples, 7 remaining, and 4108 second count tuples excluded')
