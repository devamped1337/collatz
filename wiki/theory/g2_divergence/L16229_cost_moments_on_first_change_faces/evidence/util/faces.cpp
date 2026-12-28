// Costs of first-change faces for f(x) = floor(9x/8).
// Standard C++17 and unsigned __int128. Six digits per table lookup.
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <thread>
#include <vector>

using U = std::uint64_t;
using W = unsigned __int128;
constexpr unsigned digits = 6;
constexpr unsigned bits = 3 * digits;
constexpr U factor = 531441;  // 9^6
constexpr U mask = (U(1) << bits) - 1;
constexpr unsigned max_horizon = 1 << 17;

[[noreturn]] void fail(const char* s) {
    std::cerr << s << "\n";
    std::exit(1);
}

struct Entry {
    unsigned end, cost;
};

std::array<Entry, 1 << bits> block;

void tabulate() {
    for (unsigned r = 0; r <= mask; ++r) {
        unsigned x = r, cost = 0;
        for (unsigned j = 0; j < digits; ++j) {
            unsigned d = x % 8;
            cost += d * (d - 1);
            x += x / 8;
        }
        block[r] = {x, cost};
    }
}

struct Orbit {
    // Little endian. The first k digits give x < 9^k < 2^58.
    // Each further step grows by less than a factor of two.
    U data[2 + max_horizon / 64];
    unsigned size = 1;
    unsigned step;
    unsigned cost = 0;

    Orbit(unsigned word, unsigned k) : step(k) {
        // Lift the prefix one digit at a time, updating f^i(r).
        U x = 0, p = 1;
        for (unsigned i = 0; i < k; ++i) {
            unsigned d = (word >> i) & 1;
            U lift = (d - x) & 7;
            x += lift * p;
            if ((x & 7) != d) fail("digit lift");
            x += x / 8;
            p *= 9;
        }
        data[0] = x;
    }

    // Replace x by a * floor(x / 2^shift) + end in place.
    template<unsigned shift, U a>
    void advance(U end) {
        U carry = end;
        for (unsigned j = 0; j < size; ++j) {
            U q = data[j] >> shift;
            if (j + 1 < size) q |= data[j + 1] << (64 - shift);
            W product = W(q) * a + carry;
            data[j] = U(product);
            carry = U(product >> 64);
        }
        if (carry) data[size++] = carry;
    }

    unsigned until(unsigned n) {
        while (step + digits <= n) {
            Entry e = block[data[0] & mask];
            advance<bits, factor>(e.end);
            cost += e.cost;
            step += digits;
        }
        while (step < n) {
            unsigned d = data[0] & 7;
            advance<3, 9>(d);
            cost += d * (d - 1);
            ++step;
        }
        return cost;
    }
};

int main(int argc, char** argv) {
    if (argc != 2) fail("supply k");
    const unsigned k = std::atoi(argv[1]);
    if (k < 11 || k > 18) fail("k out of range");
    constexpr unsigned jobs = 4;
    tabulate();
    const unsigned n = 1U << (k - 1);
    std::vector<unsigned> horizons = {256, 512, 1024, n / 2, n * 11 / 20,
                                     n * 3 / 5, n};
    std::sort(horizons.begin(), horizons.end());
    horizons.erase(std::unique(horizons.begin(), horizons.end()), horizons.end());
    std::vector<std::vector<unsigned>> costs(horizons.size(),
                                             std::vector<unsigned>(1U << k));
    std::atomic<unsigned> next{1};
    auto work = [&]() {
        for (;;) {
            unsigned first = next.fetch_add(32);
            if (first >= (1U << k) - 1) break;
            for (unsigned w = first; w < std::min(first + 32, (1U << k) - 1); ++w) {
                Orbit orbit(w, k);
                for (unsigned j = 0; j < horizons.size(); ++j) {
                    costs[j][w] = orbit.until(horizons[j]);
                }
            }
        }
    };
    std::vector<std::thread> pool;
    for (unsigned i = 0; i < jobs; ++i) pool.emplace_back(work);
    for (auto& t : pool) t.join();
    for (unsigned j = 0; j < horizons.size(); ++j) {
        std::cout << k << " " << horizons[j];
        for (unsigned w = 1; w < (1U << k) - 1; ++w) std::cout << " " << costs[j][w];
        std::cout << "\n";
    }
}
