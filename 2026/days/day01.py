from collections import Counter

from solution.base import SolutionBase


class Solution(SolutionBase):
    def __init__(self):
        super().__init__()
        self.data = self.load_data("day01", 2026)
        self.ints: Counter[int] = Counter([int(x) for x in self.data])

    def part1(self) -> int:
        counts = self.ints.most_common(3)
        return counts[0][0] * counts[1][0] * counts[2][0]

    def part2(self) -> int:
        counts = self.ints.most_common()[-3:]
        return counts[0][0] * counts[1][0] * counts[2][0]


if __name__ == '__main__':
    Solution().run()
