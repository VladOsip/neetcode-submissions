class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups: defaultdict[tuple[int, ...], list[str]] = defaultdict(list)
        base = ord("a")

        for word in strs:
            counts = [0] * 26
            for ch in word:
                counts[ord(ch) - base] += 1
            groups[tuple(counts)].append(word)

        return list(groups.values())