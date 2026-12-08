class CountSquares:

    def __init__(self):
        self.freq = defaultdict(int)
        self.points = []

    def add(self, point: list[int]) -> None:
        x, y = point
        self.freq[(x, y)] += 1
        self.points.append((x, y))

    def count(self, point: list[int]) -> int:
        x1, y1 = point
        total = 0
        for x2, y2 in self.points:
            if x1 == x2 or abs(x1 - x2) != abs(y1 - y2):
                continue
            total += self.freq[(x1, y2)] * self.freq[(x2, y1)]
        return total