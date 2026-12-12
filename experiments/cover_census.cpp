// Read connected graph6 supports from nauty's geng. See the paper README for the commands.
#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

extern "C" {
#include <nauty/nauty.h>
}

namespace {
constexpr int max_order = 12;
constexpr int path_slots = max_order / 2 + 1;  // Each nonempty open path uses at least two vertices.
using Rows = std::array<unsigned, max_order>;
using Profile = std::array<unsigned, (max_order + 1) * path_slots>;
using Deck = std::vector<Profile>;
enum class Mode { simple, oriented, parallel };

// In the parallel case a source with one neighbour has two arcs to it.
Profile arc_counts(const Rows& rows, int n, Mode mode, int deleted = -1) {
    Profile counts{};
    unsigned available = (1U << n) - 1;
    if (deleted >= 0) available ^= 1U << deleted;
    auto visit = [&](auto& self, int row, unsigned tails, unsigned heads, unsigned weight) -> void {
        if (row == n) {
            const int arcs = std::popcount(tails);
            const int paths = std::popcount(tails & ~heads);
            counts[arcs * path_slots + paths] += weight;
            return;
        }
        self(self, row + 1, tails, heads, weight);
        if (row == deleted) return;
        const int multiplicity = mode == Mode::parallel && std::popcount(rows[row]) == 1 ? 2 : 1;
        for (unsigned choices = rows[row] & available & ~heads; choices; choices &= choices - 1) {
            const unsigned head = choices & -choices;
            self(self, row + 1, tails | (1U << row), heads | head, weight * multiplicity);
        }
    };
    visit(visit, 0, 0, 0, 1);
    return counts;
}

bool hamiltonian(const Rows& rows, int n, int last = 0, unsigned visited = 1) {
    if (std::popcount(visited) == n) return rows[last] & 1U;
    for (unsigned next = rows[last] & ~visited; next; next &= next - 1) {
        const unsigned bit = next & -next;
        if (hamiltonian(rows, n, std::countr_zero(bit), visited | bit)) return true;
    }
    return false;
}

Rows canonical_rows(const Rows& arcs, int n, statsblk& stats) {
    graph input[max_order]{}, canonical[max_order]{};
    int labels[max_order], partition[max_order], orbits[max_order];
    DEFAULTOPTIONS_GRAPH(options);
    options.digraph = TRUE;
    options.getcanon = TRUE;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j)
            if (arcs[i] & (1U << j)) ADDONEARC(input, i, j, 1);
    densenauty(input, labels, partition, orbits, &options, &stats, 1, n, canonical);
    Rows rows{};
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j)
            if (ISELEMENT(GRAPHROW(canonical, i, 1), j)) rows[i] |= 1U << j;
    return rows;
}

Rows transpose(const Rows& rows, int n) {
    Rows result{};
    for (int i = 0; i < n; ++i)
        for (unsigned bits = rows[i]; bits; bits &= bits - 1)
            result[std::countr_zero(bits)] |= 1U << i;
    return result;
}

// Input rows already have canonical labels. Compare the two global directions.
Rows up_to_converse(const Rows& rows, int n) {
    statsblk stats;
    return std::min(rows, canonical_rows(transpose(rows, n), n, stats));
}

std::set<Rows> partial_converses(const Rows& rows, int n) {
    std::set<Rows> results;
    const Rows reversed = transpose(rows, n);
    const unsigned full = (1U << n) - 1;
    // Reversing the complementary part differs only by global converse.
    for (unsigned part = 1; part < full; part += 2) {
        int entry = -1, exit = -1, predecessor = -1, successor = -1;
        unsigned incoming = 0, outgoing = 0;
        for (unsigned bits = part; bits; bits &= bits - 1) {
            int v = std::countr_zero(bits);
            unsigned from = reversed[v] & ~part, to = rows[v] & ~part;
            // All arcs on either side of a vertex count twice in total, even if parallel.
            incoming += from == reversed[v] ? 2 : std::popcount(from);
            outgoing += to == rows[v] ? 2 : std::popcount(to);
            if (from) { entry = v; predecessor = std::countr_zero(from); }
            if (to) { exit = v; successor = std::countr_zero(to); }
        }
        if (incoming != 1 || outgoing != 1) continue;
        Rows changed = rows;
        for (unsigned bits = part; bits; bits &= bits - 1) {
            int v = std::countr_zero(bits);
            changed[v] = reversed[v] & part;
        }
        changed[predecessor] &= ~(1U << entry);
        changed[predecessor] |= 1U << exit;
        changed[entry] |= 1U << successor;
        statsblk stats;
        results.insert(up_to_converse(canonical_rows(changed, n, stats), n));
    }
    return results;
}

struct Census {
    int n;
    Mode mode;
    std::vector<std::pair<int, int>> edges;
    Rows arcs{};
    std::array<int, max_order> in{}, out{}, undecided{};
    std::set<Rows> seen;
    std::map<Profile, std::vector<std::pair<Rows, bool>>> groups;
    std::uint64_t labelled = 0;

    Census(int order, Mode arc_mode) : n(order), mode(arc_mode) {}

    void record() {
        statsblk stats;
        Rows rows = canonical_rows(arcs, n, stats);
        if (!seen.insert(rows).second) return;
        const auto automorphisms = std::llround(stats.grpsize1 * std::pow(10., stats.grpsize2));
        std::uint64_t permutations = 1;
        for (int i = 2; i <= n; ++i) permutations *= i;
        labelled += permutations / automorphisms;
        groups[arc_counts(rows, n, mode)].emplace_back(rows, hamiltonian(rows, n));
    }

    // Every unused incident edge can still supply up to capacity arcs in either direction.
    bool feasible(int v, int outgoing, int incoming, int capacity) const {
        const int left = capacity * undecided[v];
        return outgoing <= 2 && incoming <= 2 && outgoing + left >= 2 && incoming + left >= 2;
    }

    void orient(std::size_t index) {
        if (index == edges.size()) {
            record();
            return;
        }
        const auto [u, v] = edges[index];
        const int capacity = mode == Mode::parallel ? 2 : 1;
        --undecided[u];
        --undecided[v];
        for (int uv = 0; uv <= capacity; ++uv) {
            for (int vu = 0; vu <= capacity; ++vu) {
                if (uv + vu == 0 || (mode == Mode::oriented && uv + vu != 1)) continue;
                if (!feasible(u, out[u] + uv, in[u] + vu, capacity) ||
                    !feasible(v, out[v] + vu, in[v] + uv, capacity)) continue;
                out[u] += uv; in[v] += uv;
                out[v] += vu; in[u] += vu;
                if (uv) arcs[u] ^= 1U << v;
                if (vu) arcs[v] ^= 1U << u;
                orient(index + 1);
                if (uv) arcs[u] ^= 1U << v;
                if (vu) arcs[v] ^= 1U << u;
                out[u] -= uv; in[v] -= uv;
                out[v] -= vu; in[u] -= vu;
            }
        }
        ++undecided[u];
        ++undecided[v];
    }

    void support(const std::string& line) {
        if (line.size() != 1U + (n * (n - 1) / 2 + 5) / 6 || line[0] - 63 != n)
            throw std::runtime_error("expected a graph6 support of the requested order");
        edges.clear();
        undecided.fill(0);
        int bit = 0;
        for (int v = 1; v < n; ++v) {
            for (int u = 0; u < v; ++u, ++bit) {
                if (((line[1 + bit / 6] - 63) >> (5 - bit % 6)) & 1) {
                    edges.emplace_back(u, v);
                    ++undecided[u];
                    ++undecided[v];
                }
            }
        }
        if (std::all_of(undecided.begin(), undecided.begin() + n, [](int d) { return d > 0; }))
            orient(0);
    }

    void report() const {
        int mixed = 0, mixed_single = 0, mixed_decks = 0;
        for (const auto& [profile, graphs] : groups) {
            if (std::all_of(graphs.begin(), graphs.end(), [&](const auto& item) {
                    return item.second == graphs.front().second;
                })) continue;
            ++mixed;
            std::map<Profile, bool> single_answers;
            std::map<Deck, bool> answers;
            bool shares_single = false;
            for (const auto& [rows, h] : graphs) {
                Deck deck;
                for (int v = 0; v < n; ++v) {
                    deck.push_back(arc_counts(rows, n, mode, v));
                    auto [entry, inserted] = single_answers.emplace(deck.back(), h);
                    if (!inserted && entry->second != h) shares_single = true;
                }
                std::sort(deck.begin(), deck.end());
                auto [entry, inserted] = answers.emplace(std::move(deck), h);
                if (!inserted && entry->second != h) {
                    ++mixed_decks;
                    break;
                }
            }
            if (shares_single) ++mixed_single;
        }
        std::cout << "n=" << n << " graphs=" << seen.size() << " labelled=" << labelled
                  << " polynomials=" << groups.size() << " mixed=" << mixed
                  << " mixed sharing one deletion polynomial=" << mixed_single
                  << " mixed also sharing a deletion deck=" << mixed_decks << '\n';
    }

    void classify_decks() const {
        std::size_t profiles = 0, coincidences = 0, unexplained = 0;
        for (const auto& [profile, graphs] : groups) {
            std::set<Rows> representatives;
            for (const auto& [rows, h] : graphs) representatives.insert(up_to_converse(rows, n));
            if (representatives.size() == 1) { ++profiles; continue; }
            std::map<Deck, std::set<Rows>> decks;
            for (const Rows& rows : representatives) {
                Deck deck;
                for (int v = 0; v < n; ++v) deck.push_back(arc_counts(rows, n, mode, v));
                std::sort(deck.begin(), deck.end());
                decks[std::move(deck)].insert(rows);
            }
            profiles += decks.size();
            for (auto& [deck, remaining] : decks) {
                if (remaining.size() < 2) continue;
                ++coincidences;
                std::vector<Rows> queue{*remaining.begin()};
                remaining.erase(remaining.begin());
                for (std::size_t i = 0; i < queue.size() && !remaining.empty(); ++i)
                    for (const Rows& other : partial_converses(queue[i], n))
                        if (remaining.erase(other)) queue.push_back(other);
                if (!remaining.empty()) ++unexplained;
            }
        }
        std::cout << "R plus deck values=" << profiles
                  << " with multiple global-converse classes=" << coincidences
                  << " disconnected under partial converse=" << unexplained << '\n';
    }
};
}  // namespace

int main(int argc, char** argv) {
    const bool classify = argc == 4 && std::string(argv[3]) == "converses";
    if (argc != 3 && !classify) {
        std::cerr << "usage: cover_census order simple|oriented|parallel [converses] < supports.g6\n";
        return 1;
    }
    const int n = std::stoi(argv[1]);
    const std::map<std::string, Mode> modes{{"simple", Mode::simple}, {"oriented", Mode::oriented},
                                           {"parallel", Mode::parallel}};
    if (n < 2 || n > max_order || !modes.contains(argv[2])) return 1;
    Census census{n, modes.at(argv[2])};
    for (std::string line; std::getline(std::cin, line);) census.support(line);
    census.report();
    if (classify) census.classify_decks();
}
