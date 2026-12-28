/* Read the scaled weights. Report both extrema for each group of 1000. */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { B = 200000, D = 85001, H = B + 2 - D, SIZE = 250000 };
static int32_t weight[B + 1], change[SIZE];

int main(void) {
    int stop;
    if (scanf("%d", &stop) != 1 || stop <= D || stop > 80000000)
        return EXIT_FAILURE;
    for (int d = 1; d <= B; ++d) {
        if (scanf("%" SCNd32, &weight[d]) != 1 || weight[d] < -H || weight[d] > H)
            return EXIT_FAILURE;
    }

    int64_t sum = 0, low = INT64_MAX, high = INT64_MIN;
    for (int first = 1; first < stop; first += SIZE) {
        int end = first + SIZE < stop ? first + SIZE : stop;
        for (int d = 1; d <= B; ++d) {
            if (!weight[d])
                continue;
            for (int i = ((first + d - 1) / d) * d; i < end; i += d)
                change[i - first] += weight[d];
        }
        for (int i = first; i < end; ++i) {
            sum += change[i - first];
            change[i - first] = 0;
            if (i < D) {
                if (sum != H)
                    return EXIT_FAILURE;
                continue;
            }
            int64_t value = 5 * (sum - H) - INT64_C(11) * H * (i / D);
            if (value < low)
                low = value;
            if (value > high)
                high = value;
            if ((i + 1 - D) % 1000 == 0 || i + 1 == stop) {
                printf("%d %" PRId64 " %" PRId64 "\n", i, low, high);
                low = INT64_MAX;
                high = INT64_MIN;
            }
        }
    }
    return EXIT_SUCCESS;
}
