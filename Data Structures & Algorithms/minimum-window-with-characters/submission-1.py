class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        need_map = Counter(t)
        window = defaultdict(int)
        have, need = 0, len(need_map)
        best = (-1, -1)
        best_len = float("inf")

        l = 0
        for r, c in enumerate(s):
            window[c] += 1
            if c in need_map and window[c] == need_map[c]:
                have += 1

            while have == need:
                length = r - l + 1
                if length < best_len:
                    best_len = length
                    best = (l, r)

                left_char = s[l]
                window[left_char] -= 1
                if left_char in need_map and window[left_char] < need_map[left_char]:
                    have -= 1
                l += 1

        return "" if best_len == float("inf") else s[best[0] : best[1] + 1]
