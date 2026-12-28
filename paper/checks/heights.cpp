// Enumerate two-block heights by the four partial sums of their residues.
// See heights.py for the search parameters and the endpoint checks.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <tuple>
#include <vector>

using U = std::uint64_t;
using W = unsigned __int128;
using Limb = std::array<U, 4>;  // Little endian, mod 2^256.

[[noreturn]] void fail(const char* message) {
    std::cerr << message << "\n";
    std::exit(1);
}

Limb add(Limb x, Limb y) {
    W a = W(x[0]) + y[0];
    W b = W(x[1]) + y[1] + (a >> 64);
    W c = W(x[2]) + y[2] + (b >> 64);
    return {U(a), U(b), U(c), x[3] + y[3] + U(c >> 64)};
}

bool less(Limb x, Limb y) {
    return std::tie(x[3], x[2], x[1], x[0]) < std::tie(y[3], y[2], y[1], y[0]);
}

Limb mask(unsigned bits) {
    Limb m{};
    for (unsigned i = 0; i < bits; ++i) m[i / 64] |= U(1) << (i % 64);
    return m;
}

U top(Limb x, unsigned bits) {
    unsigned i = bits / 64, r = bits % 64;
    U u = x[i] >> r;
    if (r && i < 3) u |= x[i + 1] << (64 - r);
    return u;
}

bool advance(Limb& x) {
    U digit = x[0] & 7;
    if (digit != 0 && digit != 7) return false;
    // (9x+b)/8 = x + floor(x/8) + b at either legal residue.
    Limb y = {(x[0] >> 3) | (x[1] << 61), (x[1] >> 3) | (x[2] << 61),
              (x[2] >> 3) | (x[3] << 61), x[3] >> 3};
    x = add(x, y);
    if (digit) x = add(x, {1, 0, 0, 0});
    return true;
}

struct Entry {
    U value;
    unsigned id;
};

struct Node {
    unsigned key, a, b;
    int next;
};

// Stream every pair with sum mod period in the interval [lo,hi),
// read cyclically, using three consecutive copies of the second list.
template<class Sink>
void window(const std::vector<Entry>& first, const std::vector<Entry>& second,
            U period, U lo, U hi, Sink sink) {
    auto begin = second.begin();
    for (auto it = first.rbegin(); it != first.rend(); ++it) {
        U cut = lo + period - it->value;
        while (begin->value < cut) ++begin;
        for (auto pos = begin; pos->value < cut + hi - lo; ++pos)
            sink(unsigned(pos->value - cut), it->id, pos->id);
    }
}

int main() {
    unsigned n, b, end;
    if (!(std::cin >> n >> b >> end) || n > 72 || b > 172 || b < 4 ||
        b + 4 > 3 * n || 3 * n - b > 50 || end > 86 || end < n)
        fail("unsupported search");
    const unsigned d = 3 * n - b;
    const U period = U(1) << d;
    const Limb full = mask(3 * n);
    const Limb cutoff = mask(b);
    const Limb inner = mask(b - 4);
    std::array<std::vector<Limb>, 4> values;
    for (auto& list : values) list.push_back({});
    for (unsigned i = 0; i < n; ++i) {
        Limb weight;
        for (U& w : weight) if (!(std::cin >> w)) fail("missing input");
        auto& list = values[i % 4];
        unsigned size = list.size();
        for (unsigned k = 0; k < size; ++k) list.push_back(add(list[k], weight));
    }
    std::array<std::vector<Entry>, 4> keys;
    for (int j = 0; j < 4; ++j) {
        auto& list = keys[j];
        for (unsigned i = 0; i < values[j].size(); ++i) {
            // Quotient of the exact group sum by 2^b. The discarded four
            // remainders have a combined carry in {0,1,2,3}.
            U u = top(values[j][i], b);
            list.push_back({(j < 2 ? u : -u) & (period - 1), i});
        }
        std::sort(list.begin(), list.end(), [](auto a, auto b) { return a.value < b.value; });
        if (j % 2) {
            unsigned size = list.size();
            for (unsigned i = 0; i < 2 * size; ++i)
                list.push_back({list[i].value + period, list[i].id});
            list.push_back({~U(0), 0});
        }
    }
    std::array<Limb, 87> best{}, limits{};
    std::array<U, 87> total{}, interior{}, population{};
    for (unsigned i = n; i <= end; ++i) limits[i] = add(mask(2 * i), {1, 0, 0, 0});
    // The first two lists use the positions 0 and 1 mod 4.
    unsigned leftBits = (n + 3) / 4 + (n + 2) / 4;
    unsigned blocks = std::max({int(leftBits) - 18, int(d) - 28, 0});
    if (blocks > d) fail("partition too narrow");
    const U width = period >> blocks;
    U left = 0, right = 0;
    std::vector<Node> nodes;
    std::vector<int> head(1 << 19);
    for (U lo = 0; lo < period; lo += width) {
        nodes.clear();
        std::fill(head.begin(), head.end(), -1);
        window(keys[0], keys[1], period, lo, lo + width, [&](unsigned key, unsigned a, unsigned b) {
            int& h = head[(key >> 4) & (head.size() - 1)];
            if (nodes.size() >= INT32_MAX) fail("too many entries");
            nodes.push_back({key, a, b, h});
            h = int(nodes.size()) - 1;
        });
        left += nodes.size();
        // Second range extends three places past the first, including
        // around zero. Each full word belongs to one first range.
        window(keys[2], keys[3], period, lo, lo + width + 3, [&](unsigned key, unsigned c, unsigned f) {
            right += key < width;
            unsigned start = key > 3 ? key - 3 : 0;
            for (unsigned cell = start >> 4; cell <= key >> 4; ++cell) {
                for (int i = head[cell & (head.size() - 1)]; i >= 0; i = nodes[i].next) {
                    const Node& node = nodes[i];
                    if (key - node.key > 3) continue;
                    Limb x = add(add(values[0][node.a], values[1][node.b]),
                                 add(values[2][c], values[3][f]));
                    for (unsigned j = 0; j < 4; ++j) x[j] &= full[j];
                    if (less(cutoff, x) || less(x, {3, 0, 0, 0})) continue;
                    // h+1 grows by at most 9/8, so 256 bits suffice through step 87.
                    Limb y = x;
                    for (unsigned j = 0; j < n; ++j)
                        if (!advance(y)) fail("invalid word");
                    for (unsigned j = n; j <= end; ++j) {
                        if (!total[j] || less(x, best[j])) best[j] = x;
                        ++total[j];
                        interior[j] += !less(inner, x);
                        population[j] += !less(limits[j], x);
                        if (!advance(y)) break;
                    }
                }
            }
        });
    }
    if (left != U(1) << leftBits || right != U(1) << (n - leftBits)) fail("incomplete ranges");
    for (unsigned j = n; j <= end; ++j) {
        std::cout << j << ' ' << total[j] << ' ' << interior[j] << ' ' << population[j];
        for (U w : best[j]) std::cout << ' ' << w;
        std::cout << '\n';
    }
}
