/* Ternary transfer for pairs of pairs of reader states. */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef uint64_t U;
typedef __uint128_t W;
enum { D = 256, MAX = 15, M_MOD = 6561, M3 = 2187, M23 = 4374, BOUND = 48 };
#define UNIT (UINT64_C(1) << 32)

static void test(int ok) {
  if (!ok) {
    fputs("operator check failed\n", stderr);
    exit(1);
  }
}

static U hi[D + 1][D + 1];

static inline void order(U *p, U *q) {
  if (*p < *q) {
    U tmp = *p;
    *p = *q;
    *q = tmp;
  }
}

/* Upper chords on the two triangles of a ratio cell [0, 1]^2. */
static inline U combine(U x, U y, U z) {
  order(&x, &y);
  order(&y, &z);
  order(&x, &y);
  if (!x)
    return 0;
  test(x < ((U)1 << 50));
  if (!y && !z)
    return x;
  U yd = y * D, zd = z * D;
  unsigned i = (unsigned)(yd / x), j = (unsigned)(zd / x);
  U a = yd % x, b = zd % x;
  /* Normalized barycentric weights sum to x. Every product, sum, and
     ceiling increment lies below 2^85. */
  unsigned I = i + (a != 0), J = j + (b != 0);
  test(I <= D && J <= D && a < x && b < x);
  W high = a >= b
               ? (W)(x - a) * hi[i][j] + (W)(a - b) * hi[I][j] +
                     (W)b * hi[I][J]
               : (W)(x - b) * hi[i][j] + (W)(b - a) * hi[i][J] +
                     (W)a * hi[I][J];
  test(high <= ((W)1 << 85));
  return (U)((high + UNIT - 1) / UNIT);
}

static int id[MAX][MAX];
static int pair[128][2], tr[MAX][2];

typedef struct {
  size_t off;
  unsigned neg, delta;
} Step;

typedef struct {
  unsigned size[3];
  Step next[3][16];
} Row;

static unsigned rowno(unsigned a, unsigned b) { return b * (b + 1U) / 2U + a; }

/* Nonnegative canonical decimal, bounded before every accumulation. */
static U field(int delim, U limit) {
  int c = getchar();
  test(c >= '0' && c <= '9');
  U x = (unsigned)(c - '0');
  c = getchar();
  if (x) {
    while (c >= '0' && c <= '9') {
      test(x <= limit / 10);
      x = x * 10 + (unsigned)(c - '0');
      c = getchar();
    }
  }
  test(c == delim && x <= limit);
  return x;
}

int main(void) {
  for (int i = 0; i < MAX; ++i) {
    tr[i][0] = (int)field(' ', MAX) - 1;
    tr[i][1] = (int)field('\n', MAX) - 1;
    test(tr[i][0] >= 0);
  }
  for (unsigned i = 0; i <= D; ++i) {
    for (unsigned j = 0; j <= i; ++j) {
      U h = field('\n', 4 * UNIT);
      test(h >= UNIT);
      hi[i][j] = hi[j][i] = h;
    }
  }
  test(getchar() == EOF && feof(stdin) && !ferror(stdin));

  /* Encode unordered pairs, then unordered pairs of pairs. */
  unsigned np = 0;
  for (int i = 0; i < MAX; ++i) {
    for (int j = 0; j <= i; ++j) {
      id[i][j] = id[j][i] = (int)np;
      pair[np][0] = j;
      pair[np++][1] = i;
    }
  }
  unsigned nr = rowno(np - 1U, np - 1U) + 1U;
  size_t total_slots = (size_t)nr * M_MOD;
  test(nr == 7260U && total_slots == 47632860U);
  Row *rows = calloc(nr, sizeof(Row));
  U *v = calloc(total_slots, sizeof(U));
  U *w = calloc(total_slots, sizeof(U));
  test(rows && v && w);

  for (unsigned b = 0; b < np; ++b) {
    for (unsigned a = 0; a <= b; ++a) {
      Row *p = &rows[rowno(a, b)];
      for (int mask = 0; mask < 16; ++mask) {
        int s = 0, r[4], k;
        for (k = 0; k < 4; ++k) {
          int bit = (mask >> k) & 1;
          r[k] = tr[pair[k < 2 ? a : b][k % 2]][bit];
          if (r[k] < 0)
            break;
          s += (k < 2 ? bit : -bit);
        }
        if (k < 4)
          continue;
        unsigned j = (unsigned)id[r[0]][r[1]];
        unsigned l = (unsigned)id[r[2]][r[3]];
        unsigned neg = 0U;
        if (j > l) {
          unsigned tmp = j;
          j = l;
          l = tmp;
          neg = 1U;
        }
        unsigned rem = (unsigned)((s + 3) % 3);
        int dval = 2 * (((int)rem - s) / 3);
        test(dval == 0 || dval == 2);
        test(p->size[rem] < 16U);
        p->next[rem][p->size[rem]++] =
            (Step){(size_t)rowno(j, l) * M_MOD, neg, (unsigned)dval};
      }
    }
  }

  for (size_t i = 0; i < total_slots; ++i)
    v[i] = ((U)1 << 40);

  for (unsigned it = 1U; it <= BOUND; ++it) {
    U ratio = 0;
    uint64_t live = 0;
    for (unsigned i = 0; i < nr; ++i) {
      const Row *p = &rows[i];
      size_t base = (size_t)i * M_MOD;
      for (unsigned r = 0; r < 3U; ++r) {
        unsigned sz = p->size[r];
        const Step *st = p->next[r];
        for (unsigned t = 0; t < M3; ++t) {
          /* At most 16 terms below 2^44 by the rescaling guard. */
          U z0 = 0, z1 = 0, z2 = 0;
          unsigned t2 = 2U * t;
          for (unsigned j = 0; j < sz; ++j) {
            Step u = st[j];
            /* Exchanging the two pairs negates the entire child residue. */
            unsigned a = t2 + u.delta;
            unsigned b, c;
            if (u.neg) {
              a = a ? (M_MOD - a) : 0U;
              b = a + M3;
              if (b >= M_MOD)
                b -= M_MOD;
              c = a + M23;
              if (c >= M_MOD)
                c -= M_MOD;
            } else {
              b = a + M23;
              if (b >= M_MOD)
                b -= M_MOD;
              c = a + M3;
              if (c >= M_MOD)
                c -= M_MOD;
            }
            const U *q = v + u.off;
            z0 += q[a];
            z1 += q[b];
            z2 += q[c];
          }
          U value = combine(z0, z1, z2);
          size_t ix = base + 3U * t + r;
          if (it >= 9U)
            test((v[ix] > 0) == (value > 0));
          if (!v[ix])
            test(!value);
          else if (it == BOUND) {
            test((W)value * 1000000000 <= (W)UINT64_MAX * v[ix]);
            U upper = (U)(((W)value * 1000000000 + v[ix] - 1) / v[ix]);
            if (upper > ratio)
              ratio = upper;
          }
          if (value)
            live++;
          w[ix] = value;
        }
      }
    }
    if (it == BOUND) {
      test(live > 0 && v[0] > 0);
      printf("%u %" PRIu64 " %" PRIu64 "\n", it, live, ratio);
    }
    test(w[0] > 0 && w[0] < ((U)1 << 52));
    unsigned shift = 0;
    while ((w[0] >> shift) >= ((U)1 << 41))
      shift++;
    test(shift <= 12U);
    U add = ((U)1 << shift) - 1;
    for (size_t i = 0; i < total_slots; ++i) {
      test(w[i] <= 4 * w[0]);
      v[i] = (w[i] + add) >> shift;
      test(v[i] < ((U)1 << 44));
    }
  }
  free(rows);
  free(w);
  free(v);
  return 0;
}
