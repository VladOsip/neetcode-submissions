class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        if not heights or not heights[0]:
            return []

        rows, cols = len(heights), len(heights[0])
        pac: set[tuple[int, int]] = set()
        atl: set[tuple[int, int]] = set()

        def dfs(r: int, c: int, visit: set[tuple[int, int]], prev_height: int) -> None:
            if (
                r < 0
                or r >= rows
                or c < 0
                or c >= cols
                or (r, c) in visit
                or heights[r][c] < prev_height
            ):
                return

            visit.add((r, c))
            h = heights[r][c]
            dfs(r, c + 1, visit, h)
            dfs(r, c - 1, visit, h)
            dfs(r + 1, c, visit, h)
            dfs(r - 1, c, visit, h)

        for r in range(rows):
            dfs(r, 0, pac, heights[r][0])
            dfs(r, cols - 1, atl, heights[r][cols - 1])

        for c in range(cols):
            dfs(0, c, pac, heights[0][c])
            dfs(rows - 1, c, atl, heights[rows - 1][c])

        return [
            [r, c]
            for r in range(rows)
            for c in range(cols)
            if (r, c) in pac and (r, c) in atl
        ]
