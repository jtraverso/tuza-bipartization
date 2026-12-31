#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <unordered_set>

using Mask = std::uint64_t;
using Row = std::array<unsigned, 11>;

bool packing(Row adj, int target, unsigned seed) {
    for (int depth = 0; depth < target; ++depth) {
        int best = 100000, x = -1, y = -1, z = -1;
        for (int u = 0; u < 11; ++u) for (unsigned js = adj[u] & (~0u << (u + 1)); js; js &= js - 1) {
            const int v = std::countr_zero(js);
            const unsigned common = adj[u] & adj[v];
            for (unsigned ks = common & (~0u << (v + 1)); ks; ks &= ks - 1) {
                const int w = std::countr_zero(ks);
                seed ^= seed << 13;
                seed ^= seed >> 17;
                seed ^= seed << 5;
                const int conflicts = std::popcount(common) + std::popcount(adj[u] & adj[w]) + std::popcount(adj[v] & adj[w]);
                const int score = 128 * conflicts + (seed & 127u);
                if (score < best) { best = score; x = u; y = v; z = w; }
            }
        }
        if (x < 0) return false;
        adj[x] ^= (1u << y) | (1u << z);
        adj[y] ^= (1u << x) | (1u << z);
        adj[z] ^= (1u << x) | (1u << y);
    }
    return true;
}

bool exact(const Row& adj, int target, std::unordered_set<Mask>& impossible) {
    if (!target) return true;
    int degreeSum = 0, odd = 0, minChoices = 11, x = -1, y = -1;
    unsigned options = 0;
    Mask key = static_cast<Mask>(target) << 55;
    int offset = 0;
    for (int u = 0; u < 11; ++u) {
        const int d = std::popcount(adj[u]);
        degreeSum += d;
        odd += d % 2;
        key |= static_cast<Mask>(adj[u] >> (u + 1)) << offset;
        offset += 10 - u;
        for (unsigned js = adj[u] & (~0u << (u + 1)); js; js &= js - 1) {
            const int v = std::countr_zero(js);
            const unsigned common = adj[u] & adj[v];
            const int count = std::popcount(common);
            if (count < minChoices) { minChoices = count; x = u; y = v; options = common; }
        }
    }
    if (degreeSum - odd < 6 * target || impossible.contains(key)) return false;
    Row next = adj;
    next[x] ^= 1u << y;
    next[y] ^= 1u << x;
    for (unsigned ws = options; ws; ws &= ws - 1) {
        const int w = std::countr_zero(ws);
        next[x] ^= 1u << w;
        next[y] ^= 1u << w;
        next[w] ^= (1u << x) | (1u << y);
        if (exact(next, target - 1, impossible)) return true;
        next[x] ^= 1u << w;
        next[y] ^= 1u << w;
        next[w] ^= (1u << x) | (1u << y);
    }
    if (exact(next, target, impossible)) return true;
    impossible.insert(key);
    return false;
}

Mask nextMask(Mask mask) {
    const Mask low = mask & -mask;
    const Mask carry = mask + low;
    return carry | (((carry ^ mask) / low) >> 2);
}

int main(int argc, char** argv) {
    if (argc != 3 && argc != 4) return 2;
    const int holes = std::atoi(argv[1]), target = std::atoi(argv[2]);
    const int reserve = argc == 4 ? std::atoi(argv[3]) : 0;
    if (holes < 1 || holes > 13 || target < 1 || reserve < 0 || reserve > 2) return 2;
    std::array<Mask, 9> incident{};
    std::array<std::pair<int, int>, 36> edge{};
    int ix = 0;
    for (int u = 0; u < 9; ++u) for (int v = u + 1; v < 9; ++v, ++ix) {
        incident[u] |= Mask{1} << ix;
        incident[v] |= Mask{1} << ix;
        edge[ix] = {u, v};
    }
    long long masks = 0, tested = 0;
    int attempts = 0;
    for (Mask missing = (Mask{1} << holes) - 1; missing < (Mask{1} << 36); missing = nextMask(missing)) {
        ++masks;
        bool sorted = true;
        for (int u = 1, last = std::popcount(missing & incident[0]); u < 9; ++u) {
            const int degree = std::popcount(missing & incident[u]);
            if (degree > last) { sorted = false; break; }
            last = degree;
        }
        if (!sorted) continue;
        ++tested;
        Row adj{};
        for (int u = 0; u < 11; ++u) adj[u] = 2047u ^ (1u << u);
        for (Mask s = missing; s; s &= s - 1) {
            const auto [u, v] = edge[std::countr_zero(s)];
            adj[u] ^= 1u << v;
            adj[v] ^= 1u << u;
        }
        bool packed = false;
        for (Mask anchors = (Mask{1} << reserve) - 1; anchors < 512;) {
            Row available = adj;
            int strong = 0, usable = 0;
            for (Mask s = anchors; s; s &= s - 1) {
                const int v = std::countr_zero(s);
                const int d = std::popcount(missing & incident[v]);
                usable += d >= 1;
                strong += d >= 2;
                available[v] ^= 1u << 9;
                available[9] ^= 1u << v;
            }
            if (usable == reserve && (reserve < 2 || strong)) {
                int p = 1;
                while (p <= 150 && !packing(available, target, 2654435761u * p)) ++p;
                std::unordered_set<Mask> impossible;
                if (p <= 150 || exact(available, target, impossible)) {
                    packed = true;
                    if (p > attempts) attempts = p;
                    break;
                }
            }
            if (!anchors) break;
            anchors = nextMask(anchors);
        }
        if (!packed) {
            std::cout << "FAIL " << holes << ' ' << target << ' ' << missing << ' ' << tested << '\n';
            return 1;
        }
    }
    long long expected = 1;
    for (int i = 1; i <= holes; ++i) expected = expected * (37 - i) / i;
    if (masks != expected) return 2;
    std::cout << "PASS " << holes << ' ' << target << ' ' << masks << ' ' << tested << ' ' << attempts;
    if (reserve) std::cout << ' ' << reserve;
    std::cout << '\n';
}
