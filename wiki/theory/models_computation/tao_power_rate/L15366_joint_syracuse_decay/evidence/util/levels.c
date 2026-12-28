/* Integer recurrences for L15366. Python supplies enclosed phases, then
   checks the unrounded totals and the two largest squared moduli. */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { RADIX = 512, WARM = 100 };
typedef __int128 wide;
typedef struct { int64_t re, im; } point;
static const int64_t scale = INT64_C(1) << 60;
static const wide density = (wide)1 << 64;

static void require(int ok, const char *message) {
    if (!ok) {
        fprintf(stderr, "%s\n", message);
        exit(EXIT_FAILURE);
    }
}

static void print_integer(wide x) {
    require(x >= 0, "negative magnitude");
    if (x >= 10) print_integer(x / 10);
    putchar('0' + (int)(x % 10));
}

static wide absolute(wide x) {
    return x < 0 ? -x : x;
}

/* Save only the chart b. Invert the chart on input to the next level. */
static wide read_shell(const wide *b, int n, int z) {
    if (n == 3) return (z - 1) * density;
    if (z % 3 == 0) return 0;
    if (z % 3 == 2) return b[((2*z - 1) % n) / 3];
    return b[((4*z - 1) % n) / 3] / 2;
}

static wide digit_sum(int n, const wide *previous, wide *current) {
    wide total = 0, value = 0;
    int z = 0, start = -1;
    for (int i = -WARM; i < n; ++i) {
        if (i == 0) start = z;
        /* Solve 4z' + 1 = z modulo n by halving twice. */
        z = (z + n - 1) % n;
        z = (z + (z % 2) * n) / 2;
        z = (z + (z % 2) * n) / 2;
        value = (value + 6 * read_shell(previous, n, z)) / 4;
        if (i < 0) continue;
        require((z == start) == (i == n-1), "short or open chart orbit");
        if (current) current[z] = value;
        total += absolute(value) + absolute(value / 2);
    }
    return total;
}

static point multiply(point u, point v) {
    wide x = ((wide)u.re * v.re - (wide)u.im * v.im) / scale;
    wide y = ((wide)u.re * v.im + (wide)u.im * v.re) / scale;
    require(absolute(x) < 2*scale && absolute(y) < 2*scale, "product range");
    return (point){(int64_t)x, (int64_t)y};
}

static void peaks(int q, const point *previous, point *current) {
    point phase[3][RADIX];
    for (int j = 0; j < 3; ++j) {
        for (int i = 0; i < RADIX; ++i) {
            point *p = &phase[j][i];
            require(scanf("%" SCNd64 " %" SCNd64, &p->re, &p->im) == 2,
                    "missing phase");
            require(absolute(p->re) < 2*scale && absolute(p->im) < 2*scale,
                    "phase range");
        }
    }

    /* At i=0 the frequency is 1. Powers i and i+q/3 are negatives. */
    int a = 1, winner = 0;
    for (int j = 0; j < WARM; ++j) a = (a + (a % 2) * q) / 2;
    point value = {0, 0};
    wide first = 0, second = 0;
    for (int i = -WARM; i < q/3; ++i) {
        if (i >= 0) {
            require(i == 0 ? a == 1 : a != 1 && a != q-1, "short unit orbit");
            if (current) current[i] = value;
            wide square = (wide)value.re * value.re + (wide)value.im * value.im;
            if (square > first) {
                second = first;
                first = square;
                winner = a <= q/2 ? a : q-a;
            } else if (square > second) {
                second = square;
            }
        }
        point factor = {scale, 0};
        if (q > 3) {
            int half = q/9;
            int j = (i % (2*half) + 2*half) % (2*half);
            factor = previous[j % half];
            if (j >= half) factor.im = -factor.im;
        }
        for (int j = 0, u = a; j < 3; ++j, u /= RADIX) {
            factor = multiply(factor, phase[j][u % RADIX]);
        }
        value.re = (value.re + factor.re) / 2;
        value.im = (value.im + factor.im) / 2;
        a = (2*a) % q;
    }
    require(a == q-1 && winner > 0, "half-period endpoint");
    printf(" %d ", winner);
    print_integer(first);
    putchar(' ');
    print_integer(second);
    putchar('\n');
}

int main(void) {
    int last;
    require(scanf("%d", &last) == 1 && last >= 1 && last <= 16, "depth");
    wide sums[17] = {0, 2*density};
    wide *chart = NULL;
    for (int k = 2, n = 3; k <= last; ++k, n *= 3) {
        wide *next = k == last ? NULL : malloc((size_t)n * sizeof(*next));
        require(k == last || next != NULL, "chart allocation");
        sums[k] = digit_sum(n, chart, next);
        free(chart);
        chart = next;
    }
    point *coefficients = NULL;
    for (int k = 1, q = 3; k <= last; ++k, q *= 3) {
        point *next = k == last ? NULL : malloc((size_t)(q/3) * sizeof(*next));
        require(k == last || next != NULL, "coefficient allocation");
        printf("%d ", q);
        print_integer(sums[k]);
        peaks(q, coefficients, next);
        free(coefficients);
        coefficients = next;
    }
    return EXIT_SUCCESS;
}
