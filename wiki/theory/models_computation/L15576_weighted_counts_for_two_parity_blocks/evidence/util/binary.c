/* The integer x represents x / S. Every power is rounded upward. */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef uint64_t U;
typedef __uint128_t Wide;
#define S (UINT64_C(1) << 50)
#define ONE (UINT64_C(1) << 40)
enum { CAP = 65, MAXR = 5, MAXD = 11 };

static int profile;
static U calls;

/* Structural recursion policy (depends ONLY on profile, n, r, right, depth):
   - min_rho[profile][right]: leaf cutoff in rho = floor(1000 * r / n).
   - P[profile][right][0..3]: cut-size coefficients (c0, c1, c2, c3) for a.
   - P[profile][right][4..12]: pointwise witness coefficients (t0, t1, t2, t3,
     tq, tz, tl, td, ts) producing a feasible factorization V^a b^(n-a) >= w^n. */
static const int64_t min_rho[2][MAXR] = {
    {0, 0, 0, 95, 100},  /* profile 0: r = 862 at n = 2000 */
    {0, 0, 0, 115, 105}  /* profile 1: r = 919, 992 or 1102 at n = 2000 */
};

static const int64_t P[2][MAXR][13] = {
    { /* profile 0: r = 862 at n = 2000 */
        {455, -150,   -3,  50, 580,  50, -120,   80,  220,  50,  -10,    0, -15},
        {510, -227, -103, 115, 550, 120,  -90,   90, -660, 120,  110,    0,  15},
        {670, -330, -176, 120, 500, 330, -120,  -90, -480, -40,   40, -237,  20},
        {660, -216, -340, 110, 503, 323,  -79, -220, -388, -44, -103, -248,  20},
        {673, -130,  -57, 155, 507, 190, -180,  -80,  614,   0, -180, -260,   0}
    },
    { /* profile 1: r = 919, 992 or 1102 at n = 2000 */
        {465,  -90,    0,   0, 580, -30,  -50,   10,   55, 215,  -40,    0,  45},
        {515, -275, -190, 125, 550, 120, -103,    0, -539, 112,  110,    0,   2},
        {670, -465, -228, 155, 500, 220, -130,   20, -560, -75,   75, -187,  20},
        {660, -320, -148, 158, 501, 325, -155, -225, -131, -44, -120, -254,   6},
        {666, -140,  -85, 160, 513, 235, -245, -130,  720, -10, -325, -220,   0}
    }
};

static const int lcap[MAXR] = {11, 8, 5, 2, 1};

static void need(int yes) {
  if (!yes) {
    fputs("certificate check failed\n", stderr);
    exit(EXIT_FAILURE);
  }
}

static U small(Wide a) {
  need(a <= UINT64_MAX);
  return (U)a;
}

static U times(U a, U b) {
  Wide p = (Wide)a * b;
  return small((p >> 50) + ((p & (S - 1)) != 0));
}

static U root(U x) {
  if (!x)
    return 0;
  Wide z = (Wide)x * S;
  unsigned bits = 64U - (unsigned)__builtin_clzll(x) + 50U;
  need(bits <= 122U);
  U a = UINT64_C(1) << ((bits + 1U) / 2U);
  for (;;) {
    U b = small(((Wide)a + z / a) / 2);
    if (b >= a)
      break;
    a = b;
  }
  need(a > 0 && a < UINT64_MAX && (Wide)a * a <= z &&
       (Wide)(a + 1) * (a + 1) > z);
  return a + ((Wide)a * a < z);
}

/* Round the exponent toward the end giving the larger power. */
static U power(U x, int p, int q) {
  need(p > 0 && p <= 4000000 && q > 0 && q <= 4000000);
  if (x == 0 || x == S || p == q)
    return x;
  U k = ((U)p * ONE + (x > S ? (U)q - 1 : 0)) / (U)q;
  U y = S;
  for (U i = 0; i < k / ONE; ++i)
    y = times(y, x);
  U f = k % ONE;
  for (U bit = ONE / 2; bit && f; bit >>= 1) {
    x = root(x);
    if (f & bit) {
      y = times(y, x);
      f -= bit;
    }
  }
  return y;
}

static U folded(const U *w, int size, int n, int r) {
  U bins[9] = {0}, total = 0, peak = 0;
  for (int j = 0; j < size; ++j)
    bins[j % 9] = small((Wide)bins[j % 9] + w[j]);
  for (int j = 0; j < 9; ++j)
    if (bins[j] > peak)
      peak = bins[j];
  if (!peak)
    return 0;
  for (int j = 0; j < 9; ++j) {
    if (!bins[j])
      continue;
    U z = small(((Wide)bins[j] * S + peak - 1) / peak);
    total = small((Wide)total +
                  (n == 2 && r == 1 ? times(z, z) : power(z, n, r)));
  }
  return times(peak, (n == 2 && r == 1 ? root(total) : power(total, r, n)));
}

/* The digit list starts at an arbitrary integer. Its origin is immaterial.
   Every split/leaf decision and cut size a depends ONLY on the fixed
   structural node state (profile, n, r, right, depth). */
static U bound(const U *w, int size, int n, int r, int right, int depth) {
  need(0 < r && r <= n && n <= 2000 && size > 0 && size <= CAP);
  need(right >= 0 && right <= MAXR && depth >= 0 && depth <= MAXD);
  calls = small((Wide)calls + 1);
  if (size == 1)
    return w[0];
  int64_t rho = ((int64_t)r * 1000) / n;
  if (!depth || right == MAXR || n == r || r == 1 ||
      rho < min_rho[profile][right])
    return folded(w, size, n, r);

  U peak = 0;
  int pidx = 0;
  for (int j = 0; j < size; ++j) {
    if (w[j] > peak) {
      peak = w[j];
      pidx = j;
    }
  }
  if (!peak)
    return 0;

  const int64_t *par = P[profile][right];
  int64_t a_frac = par[0] +
                   (par[1] * rho + (par[2] * rho * rho) / 1000 +
                    par[3] * (int64_t)depth * 100) /
                       1000;
  int a = (int)(((int64_t)r * a_frac + 500) / 1000);
  if (a < 1)
    a = 1;
  if (a > n - r)
    a = n - r;
  if (a >= r)
    a = r - 1;
  need(a > 0 && a < r && r <= n - a && 2 * size - 1 <= CAP);

  U zn[CAP];
  Wide zsum = 0;
  for (int j = 0; j < size; ++j) {
    zn[j] = small(((Wide)w[j] * S + peak - 1) / peak);
    zsum += zn[j];
  }
  need(zsum >= S);
  int64_t flat = (int64_t)(((zsum - S) * 1000) / ((Wide)(size - 1) * S));
  int64_t tb = par[4] +
               (par[5] * rho + par[6] * flat + (par[7] * rho * rho) / 1000 +
                par[12] * (int64_t)size * 100) /
                   1000;

  U v[CAP], b[CAP], pair[CAP], g[CAP];
  int ti_arr[CAP];
  for (int j = 0; j < size; ++j) {
    if (!zn[j]) {
      v[j] = 0;
      b[j] = 0;
      ti_arr[j] = 0;
      continue;
    }
    int dist = j >= pidx ? j - pidx : pidx - j;
    int64_t u = ((int64_t)dist * 1000) / size;
    int64_t zdrop = (int64_t)__builtin_clzll(zn[j]) - 13;
    if (zdrop < 0)
      zdrop = 0;
    if (zdrop > 30)
      zdrop = 30;
    int64_t tau = tb + (par[8] * u * u) / 1000000 + (par[9] * zdrop) / 10 +
                  (par[10] * u) / 1000 + (dist >= 4 ? par[11] : 0);
    int64_t ti = ((int64_t)a * tau + r / 2) / r;
    if (ti < 2)
      ti = 2;
    if (ti > 980)
      ti = 980;
    ti_arr[j] = (int)ti;
    int mirror = size - 1 - j;
    if (mirror < j && zn[mirror] == zn[j] && ti_arr[mirror] == ti_arr[j]) {
      v[j] = v[mirror];
      b[j] = b[mirror];
    } else {
      v[j] = power(zn[j], (int)ti * n, 1000 * a);
      b[j] = power(zn[j], (int)(1000 - ti) * n, 1000 * (n - a));
    }
  }
  U left = folded(v, size, 2, 1);
  int ld = depth - 1;
  if (ld > lcap[right])
    ld = lcap[right];
  for (int d = 0; d < size; ++d) {
    for (int j = 0; j < size - d; ++j)
      pair[j] = times(b[j], b[j + d]);
    U z = bound(pair, size - d, n - a, r, right, ld);
    g[size - 1 - d] = z;
    g[size - 1 + d] = z;
  }
  U tail = bound(g, 2 * size - 1, n - a, r - a, right + 1, depth - 1);
  return times(peak, times(power(left, a, n), power(tail, n - a, 2 * n)));
}

int main(void) {
  const U w[3] = {S / 4, S / 2, S / 4};
  int candidates[] = {862, 919, 992, 1102};
  for (int i = 0; i < 4; ++i) {
    int r = candidates[i];
    profile = i != 0;
    calls = 0;
    U result = bound(w, 3, 2000, r, 0, MAXD);
    printf("%d %" PRIu64 " %" PRIu64 "\n", r, result, calls);
  }
  return 0;
}
