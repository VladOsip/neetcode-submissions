class Solution {
    struct DSU {
        vector<int> par, rank;

        explicit DSU(int n) : par(n + 1), rank(n + 1, 0) {
            for (int i = 0; i <= n; i++) {
                par[i] = i;
            }
        }

        int find(int x) {
            if (par[x] == x) {
                return x;
            }
            return par[x] = find(par[x]);
        }

        bool unite(int a, int b) {
            int parA = find(a);
            int parB = find(b);

            if (parA == parB) {
                return false;
            }
            if (rank[parA] == rank[parB]) {
                par[parB] = parA;
                rank[parA]++;
            } else if (rank[parA] > rank[parB]) {
                par[parB] = parA;
            } else {
                par[parA] = parB;
            }
            return true;
        }
    };

public:
    vector<int> findRedundantConnection(vector<vector<int>>& edges) {
        int n = static_cast<int>(edges.size());
        DSU dsu(n);

        for (const auto& edge : edges) {
            int u = edge[0];
            int v = edge[1];

            if (!dsu.unite(u, v)) {
                return {u, v};
            }
        }
        return {};
    }
};
