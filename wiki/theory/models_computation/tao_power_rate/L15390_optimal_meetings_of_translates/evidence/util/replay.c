/* Count synchronized pairs by prefix length. See main.py for the row tests. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef __int128 Integer;
typedef unsigned __int128 Mass;

typedef struct {
    Mass mass;
    int64_t carry;
    int gap;
} State;

static void require(int ok, const char *message) {
    if (!ok) {
        fprintf(stderr, "%s\n", message);
        exit(EXIT_FAILURE);
    }
}

static void decimal(Mass n) {
    if (n >= 10)
        decimal(n / 10);
    putchar('0' + (int)(n % 10));
}

/* The two signed fixed points represent the two parities of the lower
   site. Changing the representative by 2k translates the two new sites
   by multiples of k with ratio exactly 3 to the new signed gap. */
static State child(State parent, int x, const Integer *power) {
    Integer y = power[parent.gap] * x + parent.carry;
    int odd = y % 2 != 0;
    Integer next = (odd ? 3 * y + 1 : y) / 2;
    int h = parent.gap + odd - (x != 0);
    Integer b;
    if (h < 0) {
        h = 1;
        b = x - 3 * next;
    } else {
        require(h <= 24, "gap outside power table");
        b = next - power[h] * x;
        if (!h && b < 0)
            b = -b;
    }
    require(INT64_MIN <= b && b <= INT64_MAX, "carry outside signed range");
    return (State){parent.mass, (int64_t)b, h};
}

/* Unsigned wraparound chooses the initial bucket only. Index zero means
   empty. At most half the buckets are occupied, so probing terminates. */
static void pool(State p, State *out, uint32_t *used, uint32_t *buckets,
                 uint32_t capacity) {
    uint64_t hash = (uint64_t)p.carry * UINT64_C(0x9e3779b97f4a7c15);
    hash ^= (uint64_t)p.gap * UINT64_C(0xd6e8feb86659fd93);
    uint32_t mask = 2 * capacity - 1;
    uint32_t i = (hash ^ (hash >> 32)) & mask;
    while (buckets[i]) {
        State *q = out + (buckets[i] - 1);
        if (q->gap == p.gap && q->carry == p.carry) {
            q->mass += p.mass;
            return;
        }
        i = (i + 1) & mask;
    }
    require(*used < capacity, "state table full");
    out[*used] = p;
    *used += 1;
    buckets[i] = *used;
}

static void census(int depth, int restricted, uint32_t capacity) {
    Integer power[25] = {1};
    for (int i = 1; i <= 24; ++i)
        power[i] = 3 * power[i - 1];

    State *in = malloc(capacity * sizeof(State));
    State *out = malloc(capacity * sizeof(State));
    uint32_t *buckets = malloc(2 * capacity * sizeof(uint32_t));
    require(in && out && buckets, "cannot allocate tables");
    in[0] = (State){1, 1, 0};
    uint32_t count = 1;
    Mass merged = 0, discarded = 0;

    for (int t = 1; t <= depth; ++t) {
        uint32_t used = 0;
        memset(buckets, 0, 2 * capacity * sizeof(uint32_t));
        merged *= 2;
        discarded *= 2;
        for (uint32_t i = 0; i < count; ++i) {
            for (int x = -1; x <= 0; ++x) {
                State p = child(in[i], x, power);
                Integer limit = 16 * power[p.gap];
                int drop = restricted
                    ? p.gap > 9 || p.carry < -limit || p.carry > limit
                    : p.gap > depth - t;
                if (!p.gap && !p.carry)
                    merged += p.mass;
                else if (drop)
                    discarded += p.mass;
                else
                    pool(p, out, &used, buckets, capacity);
            }
        }

        Mass live = 0;
        for (uint32_t i = 0; i < used; ++i)
            live += out[i].mass;
        require(merged + discarded + live == ((Mass)1 << t), "mass mismatch");
        printf("%d %d ", !restricted, t);
        decimal(merged);
        putchar(' ');
        decimal(discarded);
        putchar(' ');
        decimal(live);
        printf(" %u\n", used);

        State *swap = in;
        in = out;
        out = swap;
        count = used;
    }
    free(in);
    free(out);
    free(buckets);
}

int main(int argc, char **argv) {
    int quick = argc == 2 && strcmp(argv[1], "--quick") == 0;
    require(argc == 1 || quick, "expected no arguments or --quick");
    require(sizeof(State) <= 32, "unexpected record size");
    census(quick ? 16 : 47, 0, quick ? 1u << 16 : 1u << 22);
    census(quick ? 16 : 126, 1, 1u << 17);
    return EXIT_SUCCESS;
}
