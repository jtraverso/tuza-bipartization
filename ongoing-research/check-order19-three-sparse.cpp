#include <algorithm>
#include <array>
#include <iostream>

using Sparse = std::array<int, 3>;
using Full = std::array<std::array<int, 2>, 2>;

class Counts {
    int a, b;
    Full full, capacity;
    Sparse side, contact;
    std::array<std::array<bool, 3>, 3> adjacent{};
    int crossing, sparseEdges;
    std::array<std::array<int, 2>, 3> neighbors{};
    int checked = 0;

    bool possible(int fullCrossing) {
        if (fullCrossing < 0) return false;
        const int possibleCrossing = full[0][0] * full[1][1] + full[0][1] * full[1][0];
        int upper = 0;
        for (int i = 0; i < 2; ++i) {
            int j = 1 - i;
            int toA = 0, toB = 0;
            for (int w = 0; w < 3; ++w) {
                if (side[w]) toA += neighbors[w][i];
                else toB += neighbors[w][j];
            }
            int bound = std::min({full[0][i] * full[1][j],
                                  full[0][i] * capacity[0][i] - toA,
                                  full[1][j] * capacity[1][j] - toB});
            if (bound < 0) return false;
            upper += bound;
        }
        if (upper < fullCrossing) return false;

        int zero = 0, totalCapacity = 0, restricted = 0, unrestricted = 0;
        std::array<bool, 3> isolated{};
        for (int w = 0; w < 3; ++w) {
            int d = neighbors[w][0] + neighbors[w][1]
                    + adjacent[w][(w + 1) % 3] + adjacent[w][(w + 2) % 3];
            isolated[w] = (d == 0);
            zero += isolated[w];
            totalCapacity += (17 - d - (contact[w] >= 0)) / 2;
            Full free = full;
            for (int i = 0; i < 2; ++i) free[1 - side[w]][i] -= neighbors[w][i];
            if (contact[w] >= 0) {
                restricted += std::min(free[0][0], free[1][1]) + std::min(free[0][1], free[1][0]);
            } else {
                unrestricted += std::min(free[0][0] + free[1][0], free[0][1] + free[1][1]);
            }
        }

        int sparsePairs = 0;
        std::array<std::array<bool, 3>, 3> eligible{};
        for (int u = 0; u < 3; ++u) for (int v = u + 1; v < 3; ++v) {
            if (adjacent[u][v]) continue;
            int witnesses = 0;
            if (side[u] == side[v]) {
                witnesses = 1;
                for (int i = 0; i < 2; ++i) {
                    witnesses += std::max(0, neighbors[u][i] + neighbors[v][i] - full[1 - side[u]][i]);
                }
                const int other = 3 - u - v;
                witnesses += adjacent[u][other] && adjacent[v][other];
            }
            if (witnesses <= 1) {
                eligible[u][v] = true;
                ++sparsePairs;
            }
        }
        int pivotPacking = 0;
        for (int i = 0; i < a; ++i) for (int j = 0; j < b; ++j) {
            if (i + j >= zero && (a - 1 - i) * (b - 1 - j) >= crossing) {
                pivotPacking = std::max(pivotPacking, (i + j - zero) / 2);
            }
        }
        const int bases = std::min(restricted, possibleCrossing - fullCrossing) + unrestricted;
        if (pivotPacking + std::min(totalCapacity, bases + sparsePairs + zero) < 14) return false;

        ++checked;
        for (unsigned mask = 0; mask < 32; ++mask) {
            const int x = mask & 1u, y = mask >> 1 & 1u;
            int cost = full[1][x] + full[0][y] + (x == y);
            int monochromatic = 0;
            for (int u = 0; u < 3; ++u) {
                const int s = mask >> (u + 2) & 1u;
                cost += neighbors[u][s] + (s == (side[u] ? x : y));
                if (contact[u] >= 0) cost += (s != contact[u] % 2);
                if (isolated[u] && s == (side[u] ? y : x)) ++monochromatic;
                for (int v = u + 1; v < 3; ++v) {
                    if (s != int(mask >> (v + 2) & 1u)) continue;
                    cost += adjacent[u][v];
                    monochromatic += eligible[u][v];
                }
            }
            if (cost < 8 || cost + 2 * monochromatic <= 14) return false;
        }
        return true;
    }

    bool visit(int vertex, int remaining) {
        if (vertex == 3) return possible(remaining);
        const int other = 1 - side[vertex];
        for (int i = 0; i <= full[other][0]; ++i) for (int j = 0; j <= full[other][1]; ++j) {
            if (contact[vertex] >= 0 && (contact[vertex] % 2 ? j : i)) continue;
            int d = i + j + (contact[vertex] >= 0) + 1
                    + adjacent[vertex][(vertex + 1) % 3] + adjacent[vertex][(vertex + 2) % 3];
            if (d > (side[vertex] ? a : b)) continue;
            neighbors[vertex] = {i, j};
            if (visit(vertex + 1, remaining - i - j)) return true;
        }
        return false;
    }

public:
    Counts(int aSize, const Full& parts, const Full& caps, const Sparse& sides, const Sparse& contacts,
           int edges, unsigned sparseMask)
        : a(aSize), b(15 - aSize), full(parts), capacity(caps), side(sides), contact(contacts),
          crossing(edges), sparseEdges(std::popcount(sparseMask)) {
        for (int i = 0, bit = 0; i < 3; ++i) for (int j = i + 1; j < 3; ++j, ++bit) {
            adjacent[i][j] = adjacent[j][i] = (sparseMask >> bit) & 1u;
        }
    }

    bool survives() {
        for (int i = 0; i < 3; ++i) for (int j = i + 1; j < 3; ++j) {
            if (adjacent[i][j] && (side[i] == side[j] || (contact[i] >= 0 && contact[i] == contact[j]))) {
                return false;
            }
        }
        return visit(0, crossing - sparseEdges);
    }

    int finalTests() const { return checked; }
};

int main() {
    const long long expected[2][3] = {{6, 15739, 77847}, {0, 5339, 44846}};
    for (int h = 58; h <= 59; ++h) for (int a = 5; a <= 7; ++a) {
        long long tested = 0;
        for (int aSparse = 0; aSparse <= 3; ++aSparse) {
            // Permute sparse vertices so those in A come first.
            const Sparse side{int(aSparse == 0), int(aSparse <= 1), int(aSparse <= 2)};
            const int A = a - 1 - aSparse, B = 11 - a + aSparse;
            for (int a0 = 0; a0 <= A; ++a0) for (int b0 = 0; b0 <= B; ++b0) {
                const Full full{{{a0, A - a0}, {b0, B - b0}}};
                const std::array<int, 2> label{a0 + b0, 10 - a0 - b0};
                for (int r0 = -1; r0 < 4; ++r0) for (int r1 = -1; r1 < 4; ++r1) for (int r2 = -1; r2 < 4; ++r2) {
                    const Sparse contact{r0, r1, r2};
                    const int total = (r0 >= 0) + (r1 >= 0) + (r2 >= 0);
                    std::array<int, 4> degree{};
                    for (int r : contact) if (r >= 0) ++degree[r];
                    bool valid = true;
                    for (int i = 0; i < 4; ++i) if (degree[i] + degree[(i + 1) % 4] > 1) valid = false;
                    if (!valid) continue;
                    Full capacity{};
                    for (int i = 0; i < 2; ++i) for (int j = 0; j < 2; ++j) {
                        int high = 2 + label[j] + std::max(degree[j], degree[j + 2]);
                        capacity[i][j] = std::min((i ? a : 15 - a) - 3, 12 - high);
                        if (full[i][j] && capacity[i][j] < 0) valid = false;
                    }
                    if (!valid) continue;
                    for (unsigned mask = 0; mask < 8; ++mask) {
                        Counts counts(a, full, capacity, side, contact, h - 38 - total, mask);
                        if (counts.survives()) {
                            std::cout << "OPEN: " << h << " edges and part size " << a << '\n';
                            return 1;
                        }
                        tested += counts.finalTests();
                    }
                }
            }
        }
        if (tested != expected[h - 58][a - 5]) return 2;
        std::cout << "PASS: " << h << " edges, pivot parts " << a << " and " << (15 - a)
                  << ", " << tested << " final cut tests\n";
    }
}
