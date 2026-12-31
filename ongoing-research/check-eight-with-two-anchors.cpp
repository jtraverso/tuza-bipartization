#include <algorithm>
#include <array>
#include <bit>
#include <cstdlib>
#include <iostream>
#include <string_view>
#include <vector>

using Mask = unsigned;
using Row = std::array<Mask, 8>;

Row incident{};
std::array<std::vector<Mask>, 5> matchings;
std::vector<Mask> triangles;

void makeMatchings(const Row& edge, Mask vertices, Mask chosen, int used) {
    if (!vertices) {
        matchings[used].push_back(chosen);
        return;
    }
    const int u = std::countr_zero(vertices);
    vertices &= vertices - 1;
    makeMatchings(edge, vertices, chosen, used);
    for (Mask rest = vertices; rest; rest &= rest - 1) {
        const int v = std::countr_zero(rest);
        makeMatchings(edge, vertices ^ (1u << v), chosen | (1u << (edge[u] + v - u - 1)), used + 1);
    }
}

bool anchors(Mask graph, int needed, Mask forbidden) {
    if (needed > 8 || std::popcount(graph) < needed) return false;
    for (int first = std::min(4, needed); first >= std::max(0, needed - 4); --first) {
        for (Mask a : matchings[first]) {
            if ((a & graph) != a || (a & forbidden)) continue;
            const Mask remaining = graph ^ a;
            for (Mask b : matchings[needed - first]) if ((b & remaining) == b) return true;
        }
    }
    return false;
}

bool packing(Mask graph, int needed, Mask forbidden, std::size_t start = 0) {
    if (std::popcount(graph) < needed) return false;
    if (anchors(graph, needed, forbidden)) return true;
    if (std::popcount(graph) < needed + 2) return false;
    for (std::size_t k = start; k < triangles.size(); ++k) {
        const Mask t = triangles[k];
        if ((graph & t) == t && packing(graph ^ t, needed - 1, forbidden, k + 1)) return true;
    }
    return false;
}

Mask nextMask(Mask mask) {
    const Mask low = mask & -mask;
    const Mask carry = mask + low;
    return carry | (((carry ^ mask) / low) >> 2);
}

int main(int argc, char** argv) {
    const bool opposite = argc == 7 && std::string_view(argv[6]) == "--opposite-bases";
    if (argc != 4 && argc != 6 && !opposite) return 2;
    const int m = std::atoi(argv[1]);
    const int target = std::atoi(argv[2]);
    const int forbiddenCount = std::atoi(argv[3]);
    if (m < 1 || m > 28 || target < 1 || forbiddenCount < 0 || forbiddenCount > 4) return 2;
    const bool reserveBase = forbiddenCount == 4;
    const bool listFailures = !forbiddenCount && argc == 6 && std::string_view(argv[5]) == "--list-failures";
    if (opposite && !reserveBase) return 2;
    if ((reserveBase || listFailures) != (argc >= 6)) return 2;
    const int maxHoles = (reserveBase || listFailures) ? std::atoi(argv[4]) : 7;
    const int maxIndependence = reserveBase ? std::atoi(argv[5]) : 8;
    if (maxHoles < 0 || maxHoles > 7 || maxIndependence < 1 || maxIndependence >= 9) return 2;
    Row edge{};
    int ix = 0;
    for (int u = 0; u < 8; ++u) {
        edge[u] = ix;
        for (int v = u + 1; v < 8; ++v) {
            incident[u] |= 1u << ix;
            incident[v] |= 1u << ix;
            ++ix;
        }
    }
    for (int u = 0; u < 8; ++u) for (int v = u + 1; v < 8; ++v) for (int w = v + 1; w < 8; ++w) {
        triangles.push_back((1u << (edge[u] + v - u - 1)) | (1u << (edge[u] + w - u - 1)) |
                            (1u << (edge[v] + w - v - 1)));
    }
    makeMatchings(edge, 255, 0, 0);
    if (matchings[0].size() != 1 || matchings[1].size() != 28 || matchings[2].size() != 210 ||
        matchings[3].size() != 420 || matchings[4].size() != 105) return 2;
    std::array<Mask, 256> internal{};
    if (reserveBase) {
        for (unsigned sub = 0; sub < 256; ++sub) {
            for (int u = 0; u < 8; ++u) for (int v = u + 1; v < 8; ++v) {
                if ((sub & (1u << u)) && (sub & (1u << v))) internal[sub] |= 1u << (edge[u] + v - u - 1);
            }
        }
    }
    long long masks = 0, tested = 0, withLargerPacking = 0, withEverySpoke = 0, withJoin = 0;
    int largestBadCapacity = 0;
    for (Mask graph = (1u << m) - 1; graph < (1u << 28); graph = nextMask(graph)) {
        ++masks;
        bool sorted = true;
        for (int u = 1; u < 8; ++u) {
            if (std::popcount(graph & incident[u-1]) < std::popcount(graph & incident[u])) {
                sorted = false;
                break;
            }
        }
        if (!sorted) continue;
        if (7 - std::popcount(graph & incident[7]) > maxHoles) continue;
        ++tested;
        if (reserveBase) {
            if (packing(graph, target + 1, 0)) {
                ++withLargerPacking;
                continue;
            }
            Mask availableBases = 0;
            for (Mask left = graph; left; left &= left - 1) {
                const Mask base = left & -left;
                if (packing(graph ^ base, target, 0)) availableBases |= base;
            }
            bool largeIndependentSet = false;
            for (unsigned sub = 0; sub < 256; ++sub) {
                if (std::popcount(sub) == maxIndependence + 1 && !(availableBases & internal[sub])) {
                    largeIndependentSet = true;
                    break;
                }
            }
            if (largeIndependentSet && opposite) {
                bool joined = false;
                for (unsigned sub = 0; sub < 256; ++sub) {
                    if (std::popcount(sub) != 3) continue;
                    const Mask crossing = internal[255] ^ internal[sub] ^ internal[255 ^ sub];
                    if ((availableBases & crossing) == crossing) { joined = true; break; }
                }
                if (!joined) { std::cout << "OPEN " << graph << '\n'; return 1; }
                ++withJoin;
            } else if (largeIndependentSet) {
                for (int u = 0; u < 8; ++u) {
                    if (!packing(graph, target, incident[u])) {
                        std::cout << "OPEN " << m << ' ' << target << ' ' << graph << ' ' << u << '\n';
                        return 1;
                    }
                }
                ++withEverySpoke;
            }
        } else if (!forbiddenCount) {
            if (!packing(graph, target, 0)) {
                if (listFailures) {
                    std::cout << "RESIDUAL " << graph << '\n';
                    continue;
                }
                std::cout << "OPEN " << m << ' ' << target << ' ' << graph << '\n';
                return 1;
            }
        } else if (forbiddenCount == 3) {
            int badCapacity = 0;
            for (int u = 0; u < 8; ++u) {
                if (!packing(graph, target, incident[u])) badCapacity += 8 - std::popcount(graph & incident[u]);
            }
            largestBadCapacity = std::max(largestBadCapacity, badCapacity);
        } else {
            for (Mask absent = (1u << forbiddenCount) - 1; absent < 256; absent = nextMask(absent)) {
                Mask banned = 0;
                for (Mask s = absent; s; s &= s - 1) banned |= incident[std::countr_zero(s)];
                if (!packing(graph, target, banned)) {
                    std::cout << "OPEN " << m << ' ' << target << ' ' << graph << ' ' << absent << '\n';
                    return 1;
                }
            }
        }
    }
    long long expected = 1;
    for (int i = 1; i <= m; ++i) expected = expected * (29 - i) / i;
    if (masks != expected) return 2;
    std::cout << "PASS " << m << ' ' << target << ' ' << forbiddenCount << ' ' << masks << ' ' << tested << '\n';
    if (forbiddenCount == 3) std::cout << "Maximum bad capacity " << largestBadCapacity << '\n';
    if (opposite) std::cout << "Larger packing " << withLargerPacking << ", independence "
                            << tested - withLargerPacking - withJoin << ", join " << withJoin << '\n';
    else if (reserveBase) std::cout << "Larger packing " << withLargerPacking << ", independence at most "
                               << maxIndependence << " for " << tested - withLargerPacking - withEverySpoke
                               << ", every spoke " << withEverySpoke << '\n';
}
