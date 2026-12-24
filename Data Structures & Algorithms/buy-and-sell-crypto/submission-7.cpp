class Solution {
public:
    int maxProfit(const std::vector<int>& prices) {
        const size_t n = prices.size();
        if (n < 2) return 0;

        int prefix_min = prices[0];
        int best = 0;

        size_t i = 0;
        const int* p = prices.data();

        const size_t unroll_end = (n >= 4) ? (n - 3) : 0;
        for (; i < unroll_end; i += 4) {
            int p0 = p[i];
            int p1 = p[i + 1];
            int p2 = p[i + 2];
            int p3 = p[i + 3];

            int d0 = p0 - prefix_min;
            int m01 = (p0 < prefix_min) ? p0 : prefix_min;
            int d1 = p1 - m01;
            int m02 = (p1 < m01) ? p1 : m01;
            int d2 = p2 - m02;
            int m03 = (p2 < m02) ? p2 : m02;
            int d3 = p3 - m03;

            int block_best = std::max({d0, d1, d2, d3});
            if (block_best > best) best = block_best;

            prefix_min = (p3 < m03) ? p3 : m03;
        }

        for (; i < n; ++i) {
            int price = p[i];
            int diff = price - prefix_min;
            if (diff > best) best = diff;
            if (price < prefix_min) prefix_min = price;
        }

        return best;
    }
};