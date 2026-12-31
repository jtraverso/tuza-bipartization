"""Check the aggregate counts for a four-cycle and exactly two sparse rows."""
from itertools import product


def pivot_bound(a, b, crossing, zero_low):
    return max(((i + j - zero_low) // 2
                for i in range(a) for j in range(b)
                if i + j >= zero_low and (a - 1 - i) * (b - 1 - j) >= crossing),
               default=0)


def count_cases(edges, a):
    b = 15 - a
    crossing = edges - 40
    cut_cases = 0
    for side_u, side_v in ((0, 0), (0, 1), (1, 1)):
        left = a - 1 - (side_u == 0) - (side_v == 0)
        right = b - 1 - (side_u == 1) - (side_v == 1)
        for left0, right0 in product(range(left + 1), range(right + 1)):
            full = ((left0, left - left0), (right0, right - right0))
            labels = (left0 + right0, 11 - left0 - right0)
            if min(labels) < 5:
                continue
            ranges = [range(n + 1) for n in (*full[1 - side_u], *full[1 - side_v])]
            for u0, u1, v0, v1 in product(*ranges):
                U, V = (u0, u1), (v0, v1)
                for joined in range(1 + (side_u != side_v)):
                    full_crossing = crossing - sum(U) - sum(V) - joined
                    if full_crossing < 0:
                        continue
                    caps = []
                    for i in range(2):
                        j = 1 - i
                        to_left = (U[i] if side_u == 1 else 0) + (V[i] if side_v == 1 else 0)
                        to_right = (U[j] if side_u == 0 else 0) + (V[j] if side_v == 0 else 0)
                        caps.append(min(
                            full[0][i] * full[1][j],
                            full[0][i] * min(b - 3, 10 - labels[i]) - to_left,
                            full[1][j] * min(a - 3, 10 - labels[j]) - to_right,
                        ))
                    if min(caps) < 0 or sum(caps) < full_crossing:
                        continue

                    def cost(x, y, u, v):
                        return (full[1][x] + full[0][y] + U[u] + V[v] + (x == y)
                                + (u == (x if side_u else y)) + (v == (x if side_v else y))
                                + joined * (u == v))

                    if any(cost(*placement) < 8 for placement in product(range(2), repeat=4)):
                        continue
                    cut_cases += 1
                    zero_low = int(sum(U) + joined == 0) + int(sum(V) + joined == 0)
                    # The isolated open vertices available for pivot-only triangles
                    # must be full-contact vertices, so remove the isolated low rows.
                    packing_bound = 2 * min(labels) + zero_low + 1 + pivot_bound(a, b, crossing, zero_low)
                    assert packing_bound < 14, (edges, a, full, U, V, joined, packing_bound)
    return cut_cases


def main():
    expected = {(58, 5): 918, (58, 6): 1600, (58, 7): 1200,
                (59, 5): 62, (59, 6): 1562, (59, 7): 1200}
    for (edges, a), total in expected.items():
        assert count_cases(edges, a) == total
        print(f"PASS: {edges} leave edges, pivot parts {a} and {15 - a}, {total} cut-compatible counts")


if __name__ == "__main__":
    main()
