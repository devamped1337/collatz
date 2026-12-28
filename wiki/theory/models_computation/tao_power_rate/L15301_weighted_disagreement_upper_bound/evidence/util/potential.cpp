// Search nonnegative potentials with explicit savings for pairs that merge.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <vector>
using I = long long;
static_assert(sizeof(I) == 8);
using V = std::vector<I>;
constexpr I scale = 100000000, unit = 10000000;
constexpr int height = 13, last = 26, extra = 22;
I pow3[height + 2], W[height + 1][last + extra], classes;
V cost;

void require(bool x) {
    if (!x)
        std::abort();
}
I next(I x) { return x % 2 == 0 ? x / 2 : (3 * x + 1) / 2; }

// Both tracks are affine in k on starts a + 2^t k.
void explore(int t, int i, int j, I x, I y, I a) {
    if (i > height || j > height)
        return;
    if (i == j && x == y) {
        ++classes;
        // For starts a + 2^t k the trit condition fixes k modulo three.
        I q = pow3[i + 1];
        I k = ((2 - a % 3) * ((t % 2) ? 2 : 1) + 6) % 3;
        I b = (x + pow3[i] * k) % q;
        require(b >= 0);
        for (int g = t; g < t + extra; ++g) {
            for (I z = b; z < (I)cost.size(); z += q) {
                require(cost[z] < 10000000000000000LL);
                cost[z] += W[i][g];
            }
            b = (b + (b % 2) * q) / 2;
        }
        return;
    }
    if (t == last)
        return;
    for (int bit = 0; bit < 2; ++bit) {
        I l = x + bit * pow3[i], r = y + bit * pow3[j];
        explore(t + 1, i + (l % 2 != 0), j + (r % 2 != 0), next(l), next(r),
                a + (I(bit) << t));
    }
}

void apply(const V &h, V &w, V &out) {
    const I m = h.size();
    I run = 0, z = 0;
    // Inverse sibling traversal uses the inverse of four modulo m.
    I inv = (3 * m + 1) / 4;
    if (m % 4 == 3)
        inv = (m + 1) / 4;
    require(4 * inv % m == 1);
    // Two circuits keep a longer finite lower sum at every residue.
    for (int pass = 0; pass < 2; ++pass) {
        for (I j = 0; j < m; ++j) {
            z = ((z + m - 1) * inv) % m;
            require((z == 0) == (j == m - 1));
            run = h[z] + W[0][2] * run / scale;
            require(0 <= run && run <= 300 * unit);
            w[z] = run;
        }
    }
    for (I i = 0; i < m; ++i) {
        out[3 * i] = 0;
        out[3 * i + 1] = W[1][2] * w[(4 * i + 1) % m] / scale;
        out[3 * i + 2] = W[1][1] * w[(2 * i + 1) % m] / scale;
    }
}

int main(int argc, char **argv) {
    require(argc == 2);
    pow3[0] = 1;
    for (int i = 1; i <= height + 1; ++i)
        pow3[i] = 3 * pow3[i - 1];
    for (auto &row : W)
        for (auto &x : row)
            require(scanf("%lld", &x) == 1 && x >= 0 && x <= 500 * scale);
    const I m = pow3[height - 1];
    cost.resize(9 * m);
    explore(1, 1, 1, 2, -1, 1);
    require(classes == 247921);
    for (I z = 0; z < 9 * m; ++z)
        cost[z] = cost[z] / (scale / unit) - (z % 3 == 2 ? unit : 0);
    V shallow(3 * m);
    for (I z = 0; z < 3 * m; ++z)
        shallow[z] = std::min({cost[z], cost[z + 3 * m], cost[z + 6 * m]});
    V w(3 * m), v(3 * m), full(9 * m), p(m);
    // h lives on 12 trits, v on 13. Only the final sum is used in the proof.
    constexpr I cap = 4083000;
    V h(m, 80 * unit);
    for (int it = 0; it < 250; ++it) {
        apply(h, w, v);
        for (I z = 0; z < 3 * m; ++z)
            v[z] += shallow[z] + cap;
        I low = *std::min_element(v.begin(), v.end());
        require(low >= 0);
        apply(v, w, full);
        std::fill(p.begin(), p.end(), 1000 * unit);
        for (I z = 0; z < 9 * m; ++z)
            p[z % m] = std::min(p[z % m], full[z] + cost[z] + cap);
        I residual = 1000 * unit;
        for (I z = 0; z < m; ++z)
            residual = std::min(residual, p[z] - h[z]);
        I bottom = *std::min_element(p.begin(), p.end());
        if (bottom < 100 || residual > 0 || it == 249) {
            printf("cap %lld steps %d min v %lld max v %lld min p %lld residual %lld\n",
                   cap, it, low, *std::max_element(v.begin(), v.end()), bottom,
                   residual);
            fflush(stdout);
            require(residual >= 11);
            auto file = std::fopen(argv[1], "wb");
            require(file != nullptr);
            for (I z = 0; z < 3 * m; ++z) {
                I value = h[z % m] + v[z];
                require(std::fwrite(&value, sizeof(I), 1, file) == 1);
            }
            require(std::fclose(file) == 0);
            return 0;
        }
        for (I z = 0; z < m; ++z)
            h[z] = std::min(h[z], p[z] - 100);
    }
    return 1;
}
