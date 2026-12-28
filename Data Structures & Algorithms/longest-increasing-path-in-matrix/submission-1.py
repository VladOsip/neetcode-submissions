class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0

        rows, cols = len(matrix), len(matrix[0])
        dirs = ((-1, 0), (1, 0), (0, -1), (0, 1))
        indegree = [[0] * cols for _ in range(rows)]

        for r, row in enumerate(matrix):
            for c, val in enumerate(row):
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] < val:
                        indegree[r][c] += 1

        queue: deque[tuple[int, int]] = deque(
            (r, c)
            for r in range(rows)
            for c in range(cols)
            if indegree[r][c] == 0
        )

        depth = 0
        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                val = matrix[r][c]
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > val:
                        indegree[nr][nc] -= 1
                        if indegree[nr][nc] == 0:
                            queue.append((nr, nc))
            depth += 1

        return depth