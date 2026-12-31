#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string_view>
#include <unordered_set>
#include <vector>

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

int findPacking(const Row& adj, int target) {
    for (int attempt = 1; attempt <= 150; ++attempt) {
        if (packing(adj, target, 2654435761u * attempt)) return attempt;
    }
    std::unordered_set<Mask> impossible;
    return exact(adj, target, impossible) ? 151 : 0;
}

bool cutReserve(const Row& adj, const std::array<Mask, 9>& incident,
                const std::array<std::pair<int, int>, 36>& edges, Mask missing) {
    std::array<int, 36> reserves{};
    for (unsigned side = 1; side < 512; side += 2) {
        const int size = std::popcount(side);
        if (size * (9 - size) < 17) continue;
        Mask crossing = 0;
        for (int i = 0; i < 36; ++i) {
            const auto [x,z] = edges[i];
            if (((side >> x) ^ (side >> z)) & 1u) crossing |= Mask{1} << i;
        }
        const int cutEdges = std::popcount(crossing & ~missing);
        if (cutEdges < 17) continue;
        for (unsigned excluded = 0; excluded < 512; ++excluded) {
            int cost = 0;
            Mask needed = crossing;
            for (unsigned s = excluded; s; s &= s - 1) {
                const int x = std::countr_zero(s);
                cost += std::popcount(incident[x] & missing);
                needed &= ~incident[x];
            }
            if (cutEdges - cost < 17 || (needed & missing)) continue;
            bool canReserveEveryBase = true;
            for (Mask s = needed; s && canReserveEveryBase; s &= s - 1) {
                const int i = std::countr_zero(s);
                const auto [x,z] = edges[i];
                if (!reserves[i]) {
                    Row remaining = adj;
                    remaining[x] ^= 1u << z;
                    remaining[z] ^= 1u << x;
                    reserves[i] = findPacking(remaining, 11) ? 1 : -1;
                }
                canReserveEveryBase = reserves[i] > 0;
            }
            if (canReserveEveryBase) return true;
        }
    }
    return false;
}

int balancedNeighborhoodBound(const std::array<Mask, 9>& incident,
                              const std::array<std::pair<int, int>, 36>& edges,
                              Mask missing, Mask reservable) {
    unsigned support = 0;
    int alpha = 0;
    for (unsigned side = 0; side < 512; ++side) {
        const int size = std::popcount(side);
        if (size < 4) continue;
        bool independent = true;
        for (Mask s = reservable; s; s &= s - 1) {
            const auto [x, z] = edges[std::countr_zero(s)];
            const unsigned endpoints = (1u << x) | (1u << z);
            if ((side & endpoints) == endpoints) { independent = false; break; }
        }
        if (independent) {
            support |= side;
            alpha = std::max(alpha, size);
        }
    }
    if (!support) return 3;
    int internalBoundary = 0, holeCapacity = 0;
    for (int i = 0; i < 36; ++i) {
        const auto [x, z] = edges[i];
        if ((((support >> x) ^ (support >> z)) & 1u) && !(missing & (Mask{1} << i))) ++internalBoundary;
    }
    for (unsigned s = support; s; s &= s - 1) holeCapacity += std::popcount(incident[std::countr_zero(s)] & missing);
    const int highDegreeCount = (alpha + 2) / (alpha - 3);
    const int forced = std::max(holeCapacity, 6 + 3 * highDegreeCount);
    return internalBoundary + forced + 2 * (17 - std::popcount(support)) > 62 ? 4 : 0;
}

int elevenHoleCase(const Row& adj, const std::array<Mask, 9>& incident,
                   const std::array<std::pair<int, int>, 36>& edges, Mask missing) {
    if (findPacking(adj, 14)) return 1;
    int goodCapacity = 0, badUpper = 0;
    for (int x = 0; x < 9; ++x) {
        const int d = std::popcount(incident[x] & missing);
        Row available = adj;
        available[9] ^= 1u << x;
        available[x] ^= 1u << 9;
        if (findPacking(available, 13)) goodCapacity += d;
        else badUpper += std::min(8, (72 - 8 * d) / 6);
    }
    if (std::max(goodCapacity, 30 - badUpper) > 18) return 2;
    Mask reservable = 0;
    for (int i = 0; i < 36; ++i) {
        if (missing & (Mask{1} << i)) continue;
        const auto [x, z] = edges[i];
        Row available = adj;
        available[x] ^= 1u << z;
        available[z] ^= 1u << x;
        if (findPacking(available, 13)) reservable |= Mask{1} << i;
    }
    return balancedNeighborhoodBound(incident, edges, missing, reservable);
}

int crossingReserveCase(const Row& adj, const std::array<Mask, 9>& incident,
                        const std::array<std::pair<int, int>, 36>& edges, Mask missing,
                        bool thirtyCrossings) {
    if (findPacking(adj, 15)) return 1;
    const int cross = thirtyCrossings ? 30 : 29;
    const int badY = thirtyCrossings ? 11 : 10;
    const int swapConstant = thirtyCrossings ? 70 : 71;
    std::array<int, 9> upper{};
    int goodCapacity = 0, badUpper = 0;
    for (int x = 0; x < 9; ++x) {
        const int d = std::popcount(incident[x] & missing);
        upper[x] = std::min(8, (swapConstant - 8 * d) / 6);
        Row available = adj;
        available[9] ^= 1u << x;
        available[x] ^= 1u << 9;
        if (findPacking(available, 14)) goodCapacity += d;
        else badUpper += upper[x];
    }
    if (std::max(goodCapacity, cross - badUpper) > badY) return 2;

    Mask reservable = 0;
    for (int i = 0; i < 36; ++i) {
        if (missing & (Mask{1} << i)) continue;
        const auto [x, z] = edges[i];
        Row withoutBase = adj;
        withoutBase[x] ^= 1u << z;
        withoutBase[z] ^= 1u << x;
        int blockedCapacity = thirtyCrossings ? 0 : upper[x] + upper[z];
        for (int w = 0; w < 9; ++w) {
            const bool endpoint = w == x || w == z;
            if (endpoint && !thirtyCrossings) continue;
            Row available = withoutBase;
            available[9] ^= 1u << w;
            available[w] ^= 1u << 9;
            if (!findPacking(available, 13)) blockedCapacity += upper[w];
            else if (endpoint) ++blockedCapacity;
        }
        if (blockedCapacity < 19) reservable |= Mask{1} << i;
    }
    if (thirtyCrossings) return balancedNeighborhoodBound(incident, edges, missing, reservable);
    int independentFour = 0, lastBoundary = 0;
    for (unsigned side = 0; side < 512; ++side) {
        if (std::popcount(side) != 4) continue;
        int boundary = 0;
        bool independent = true;
        for (int i = 0; i < 36; ++i) {
            const auto [x, z] = edges[i];
            const int ends = ((side >> x) & 1u) + ((side >> z) & 1u);
            if (ends == 2 && (reservable & (Mask{1} << i))) { independent = false; break; }
            if (ends == 1 && !(missing & (Mask{1} << i))) ++boundary;
        }
        if (independent) { ++independentFour; lastBoundary = boundary; }
    }
    if (!independentFour) return 3;
    if (independentFour == 1 && lastBoundary >= 17) return 4;
    return 0;
}

void writeTileReservations(const Row& graph, int part, int target, bool includePairs) {
    std::vector<std::pair<int, int>> edges;
    for (int u = 0; u < 11; ++u) for (int v = u + 1; v < 11; ++v) {
        if (graph[u] & (1u << v)) edges.emplace_back(u, v);
    }
    auto key = [part](std::pair<int, int> e) {
        const auto translate = [part](int v) { return part ? v + 9 : v < 9 ? v : v + 8; };
        return 19 * translate(e.first) + translate(e.second);
    };
    auto without = [](Row graph, std::pair<int, int> e) {
        graph[e.first] &= ~(1u << e.second);
        graph[e.second] &= ~(1u << e.first);
        return graph;
    };
    for (std::size_t i = 0; i < edges.size(); ++i) {
        const Row available = without(graph, edges[i]);
        if (!findPacking(available, target)) continue;
        std::cout << part << ' ' << target << ' ' << key(edges[i]) << " -1\n";
        if (!includePairs) continue;
        for (std::size_t j = i + 1; j < edges.size(); ++j) {
            if (findPacking(without(available, edges[j]), target)) {
                std::cout << part << ' ' << target << ' ' << key(edges[i]) << ' ' << key(edges[j]) << '\n';
            }
        }
    }
}

int checkTwoCrossTiles(Mask missing, Mask onY) {
    if (std::popcount(missing) != 10 || std::popcount(onY) != 18 || missing >= (Mask{1} << 36) || onY >= (Mask{1} << 28)) return 2;
    Row x{}, y{};
    auto insert = [](Row& graph, int u, int v) {
        graph[u] |= 1u << v;
        graph[v] |= 1u << u;
    };
    int bit = 0;
    for (int u = 0; u < 9; ++u) for (int v = u + 1; v < 9; ++v, ++bit) if (!(missing >> bit & 1)) insert(x, u, v);
    bit = 0;
    for (int u = 0; u < 8; ++u) for (int v = u + 1; v < 8; ++v, ++bit) if (onY >> bit & 1) insert(y, u, v);
    for (int u = 0; u < 9; ++u) { insert(x, u, 9); insert(x, u, 10); }
    insert(x, 9, 10);
    for (int u = 0; u < 8; ++u) { insert(y, u, 8); insert(y, u, 9); }
    if (!findPacking(x, 13) || !findPacking(y, 9)) return 2;
    std::cout << "sizes " << bool(findPacking(x, 14)) << ' ' << bool(findPacking(y, 10)) << '\n';
    writeTileReservations(x, 0, 13, true);
    writeTileReservations(x, 0, 14, false);
    writeTileReservations(y, 1, 9, true);
    writeTileReservations(y, 1, 10, false);
    return 0;
}

// A fully joined independent four-set with at most one exceptional
// outside vertex in the graph of reservable bases.
bool fourSetReserve(const Row& adj, const std::array<Mask, 9>& incident, Mask usable) {
    for (unsigned side = 0; side < 512; ++side) {
        if (std::popcount(side) != 4) continue;
        int full = 0, complete = 0;
        for (int v = 0; v < 9; ++v) {
            if (side >> v & 1u) {
                if ((adj[v] & 511u) == (511u ^ side)) ++full;
            } else {
                int count = 0;
                for (unsigned s = side; s; s &= s - 1) {
                    if (incident[v] & incident[std::countr_zero(s)] & usable) ++count;
                }
                if (count == 4) ++complete;
            }
        }
        if (full == 4 && complete >= 4) return true;
    }
    return false;
}

int main(int argc, char** argv) {
    if (argc == 4 && std::string_view(argv[1]) == "--two-cross-tiles") {
        return checkTwoCrossTiles(std::strtoull(argv[2], nullptr, 10), std::strtoull(argv[3], nullptr, 10));
    }
    if (argc != 3 && argc != 4 && argc != 5) return 2;
    const int holes = std::atoi(argv[1]), target = std::atoi(argv[2]);
    const int reserve = argc >= 4 ? std::atoi(argv[3]) : 0;
    const bool finalSplit = reserve == 4;
    const bool compareCutCapacities = reserve == 6;
    const bool withNineHoles = reserve == 7;
    const bool thirtyCrossings = reserve == 8;
    const bool withElevenHoles = reserve == 9;
    const bool opposite = argc == 5 && std::string_view(argv[4]) == "--opposite-bases";
    const bool readTypes = finalSplit || compareCutCapacities || withNineHoles || thirtyCrossings || withElevenHoles || opposite;
    if (opposite) {
        if (reserve != 0 || !((holes == 9 && target == 15) || (holes == 12 && target == 13) ||
                              (holes == 13 && target == 12))) return 2;
    } else if (readTypes) {
        if (argc != 5 || std::string_view(argv[4]) != "--types") return 2;
        const int expectedHoles = finalSplit ? 14 : withNineHoles ? 9 : withElevenHoles ? 11 : 10;
        if (holes != expectedHoles || target != (finalSplit ? 12 : 13)) return 2;
    } else if (holes < 1 || holes > 13 || target < 1 || reserve < 0 || reserve > 5 || argc == 5) return 2;
    const bool countCapacity = reserve == 3 || reserve == 5 || compareCutCapacities;
    const int spokes = countCapacity ? 1 : finalSplit ? 2 : reserve;
    std::array<Mask, 9> incident{};
    std::array<std::pair<int, int>, 36> edge{};
    int ix = 0;
    for (int u = 0; u < 9; ++u) for (int v = u + 1; v < 9; ++v, ++ix) {
        incident[u] |= Mask{1} << ix;
        incident[v] |= Mask{1} << ix;
        edge[ix] = {u, v};
    }
    long long masks = 0, tested = 0;
    std::array<int, 5> nineHoleCases{};
    long long unreserved = 0, withTwoSpokes = 0, withCutReserve = 0;
    int attempts = 0, minimumGoodCapacity = 2 * holes;
    const auto next = [&](Mask mask) {
        if (!readTypes) return nextMask(mask);
        Mask input = 0;
        return (std::cin >> input) ? input : Mask{1} << 36;
    };
    for (Mask missing = readTypes ? next(0) : (Mask{1} << holes) - 1;
         missing < (Mask{1} << 36); missing = next(missing)) {
        if (std::popcount(missing) != holes) return 2;
        ++masks;
        bool sorted = true;
        for (int u = 1, last = std::popcount(missing & incident[0]); u < 9; ++u) {
            const int degree = std::popcount(missing & incident[u]);
            if (degree > last) { sorted = false; break; }
            last = degree;
        }
        if (!sorted && opposite) return 2;
        if (!sorted) continue;
        if (opposite && std::popcount(missing & incident[0]) > 4) continue;
        if ((reserve == 5 || (readTypes && !finalSplit)) && std::popcount(missing & incident[0]) > 5) continue;
        if (finalSplit && std::popcount(missing & incident[0]) > 6) continue;
        ++tested;
        Row adj{};
        for (int u = 0; u < 11; ++u) adj[u] = 2047u ^ (1u << u);
        for (Mask s = missing; s; s &= s - 1) {
            const auto [u, v] = edge[std::countr_zero(s)];
            adj[u] ^= 1u << v;
            adj[v] ^= 1u << u;
        }
        if (opposite) {
            if (findPacking(adj, target)) { ++unreserved; continue; }
            if (holes == 13) return 1;
            Mask usable = 0;
            for (int i = 0; i < 36; ++i) {
                if (missing >> i & 1) continue;
                const auto [x,z] = edge[i];
                Row available = adj;
                available[x] ^= 1u << z;
                available[z] ^= 1u << x;
                if (findPacking(available, target - 1)) usable |= Mask{1} << i;
            }
            const int kind = balancedNeighborhoodBound(incident, edge, missing, usable);
            if (kind) ++nineHoleCases[kind];
            else if (fourSetReserve(adj, incident, usable)) ++withCutReserve;
            else { std::cout << "OPEN " << missing << '\n'; return 1; }
            continue;
        }
        if (withNineHoles || thirtyCrossings || withElevenHoles) {
            const int category = withElevenHoles ? elevenHoleCase(adj, incident, edge, missing)
                                                : crossingReserveCase(adj, incident, edge, missing, thirtyCrossings);
            if (!category) {
                if (thirtyCrossings) {
                    std::cout << "RESIDUAL " << missing << '\n';
                    continue;
                }
                std::cout << "FAIL " << holes << ' ' << target << ' ' << missing << ' ' << tested << '\n';
                return 1;
            }
            ++nineHoleCases[category];
            continue;
        }
        if ((finalSplit && findPacking(adj, 12)) || (compareCutCapacities && findPacking(adj, 14))) {
            ++unreserved;
            continue;
        }
        bool packed = false;
        int goodCapacity = 0;
        Mask reservable = 0;
        for (Mask anchors = (Mask{1} << spokes) - 1; anchors < 512;) {
            Row available = adj;
            int strong = 0, usable = 0, weight = 0;
            for (Mask s = anchors; s; s &= s - 1) {
                const int v = std::countr_zero(s);
                const int d = std::popcount(missing & incident[v]);
                usable += d >= 1;
                strong += d >= 2;
                weight += d;
                available[v] ^= 1u << 9;
                available[9] ^= 1u << v;
            }
            if (usable == spokes && (spokes < 2 || strong)) {
                const int p = findPacking(available, finalSplit ? 11 : target);
                if (p) {
                    packed = true;
                    if (p > attempts) attempts = p;
                    goodCapacity += weight;
                    reservable |= anchors;
                    if (!countCapacity) break;
                }
            }
            if (!anchors) break;
            anchors = nextMask(anchors);
        }
        if (finalSplit) {
            if (packed) ++withTwoSpokes;
            else if (cutReserve(adj, incident, edge, missing)) { packed = true; ++withCutReserve; }
        }
        if (compareCutCapacities) {
            int badUpper = 0;
            for (int x = 0; x < 9; ++x) {
                if (reservable & (Mask{1} << x)) continue;
                const int d = std::popcount(missing & incident[x]);
                badUpper += std::min(8, (73 - 8 * d) / 6);
            }
            goodCapacity = std::max(goodCapacity, 29 - badUpper);
        }
        if ((reserve == 5 && goodCapacity <= 9) || (compareCutCapacities && goodCapacity <= 17) || (!countCapacity && !packed)) {
            std::cout << "FAIL " << holes << ' ' << target << ' ' << missing << ' ' << tested << '\n';
            return 1;
        }
        if (countCapacity && goodCapacity < minimumGoodCapacity) minimumGoodCapacity = goodCapacity;
    }
    long long expected = 1;
    for (int i = 1; i <= holes; ++i) expected = expected * (37 - i) / i;
    const int expectedTypes = opposite ? (holes == 9 ? 771 : holes == 12 ? 5995 : 10120)
                                      : finalSplit ? 15615 : withNineHoles ? 771 : withElevenHoles ? 3252 : 1637;
    if (readTypes ? (masks != expectedTypes || !std::cin.eof()) : masks != expected) return 2;
    std::cout << "PASS " << holes << ' ' << target << ' ' << masks << ' ' << tested << ' ' << attempts;
    if (reserve) std::cout << ' ' << reserve;
    std::cout << '\n';
    if (opposite) std::cout << "Direct " << unreserved << ", independence " << nineHoleCases[3]
                            << ", support cut " << nineHoleCases[4] << ", four-set " << withCutReserve << '\n';
    if (countCapacity) std::cout << "Minimum good capacity " << minimumGoodCapacity << '\n';
    if (finalSplit) std::cout << "Unreserved " << unreserved << ", two spokes " << withTwoSpokes
                              << ", cut-forced base " << withCutReserve << '\n';
    if (compareCutCapacities) std::cout << "Larger packing " << unreserved << ", capacity comparison "
                                       << tested - unreserved << '\n';
    if (withNineHoles || thirtyCrossings) std::cout << "Larger packing " << nineHoleCases[1] << ", one spoke " << nineHoleCases[2]
                                                    << ", two reservations " << nineHoleCases[3] << ", cut comparison " << nineHoleCases[4] << '\n';
    if (withElevenHoles) std::cout << "Larger packing " << nineHoleCases[1] << ", one spoke " << nineHoleCases[2]
                                 << ", one base " << nineHoleCases[3] << ", cut comparison " << nineHoleCases[4] << '\n';
}
