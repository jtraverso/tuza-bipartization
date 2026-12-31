#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <vector>

using Mask = std::uint64_t;
using Row = std::array<unsigned, 9>;

Row adjacency(int n, Mask code) {
    Row rows{};
    int bit = 0;
    for (int u = 0; u < n; ++u) for (int v = u + 1; v < n; ++v, ++bit) {
        if (code & (Mask{1} << bit)) {
            rows[u] |= 1u << v;
            rows[v] |= 1u << u;
        }
    }
    return rows;
}

Mask encode(int n, const Row& rows, const Row& order) {
    Mask code = 0;
    int bit = 0;
    for (int u = 0; u < n; ++u) for (int v = u + 1; v < n; ++v, ++bit) {
        if (rows[order[u]] & (1u << order[v])) code |= Mask{1} << bit;
    }
    return code;
}

Mask canonical(int n, const Row& rows) {
    Row colors{}, order{}, expected{};
    for (int u = 0; u < n; ++u) {
        colors[u] = n - std::popcount(rows[u]);
        expected[u] = colors[u];
    }
    std::sort(expected.begin(), expected.begin() + n);
    Mask best = ~Mask{0};
    const auto visit = [&](auto&& visit, int depth, unsigned used) -> void {
        if (depth == n) {
            best = std::min(best, encode(n, rows, order));
            return;
        }
        unsigned tried = 0;
        for (int u = 0; u < n; ++u) {
            if ((used & (1u << u)) || colors[u] != expected[depth]) continue;
            bool twin = false;
            for (unsigned s = tried; s; s &= s - 1) {
                const int v = std::countr_zero(s);
                if ((rows[u] & ~(1u << v)) == (rows[v] & ~(1u << u))) twin = true;
            }
            if (twin) continue;
            order[depth] = u;
            visit(visit, depth + 1, used | (1u << u));
            tried |= 1u << u;
        }
    };
    visit(visit, 0, 0);
    return best;
}

int main(int argc, char** argv) {
    if (argc != 2) return 2;
    const int target = std::atoi(argv[1]);
    if (target < 1 || target > 14) return 2;
    std::array<int, 10> lower{};
    lower[9] = target;
    for (int n = 9; n >= 2; --n) lower[n - 1] = lower[n] - 2 * lower[n] / n;
    std::set<Mask> children{0};
    for (int n = 2; n <= 9; ++n) {
        auto parents = std::move(children);
        children.clear();
        for (Mask code : parents) {
            const auto old = adjacency(n - 1, code);
            const int m = std::popcount(code);
            for (unsigned neighbors = 0; neighbors < (1u << (n - 1)); ++neighbors) {
                const int d = std::popcount(neighbors);
                if (m + d < lower[n] || m + d > target || n * d > 2 * (m + d)) continue;
                Row rows = old;
                rows[n - 1] = neighbors;
                bool valid = true;
                for (int v = 0; v < n - 1; ++v) {
                    if (neighbors & (1u << v)) rows[v] |= 1u << (n - 1);
                    if (std::popcount(rows[v]) < d) { valid = false; break; }
                }
                if (valid) children.insert(canonical(n, rows));
            }
        }
        std::cerr << n << ' ' << children.size() << '\n';
    }
    for (Mask code : children) std::cout << code << '\n';
}
