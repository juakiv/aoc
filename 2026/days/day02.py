from collections import Counter

from solution.base import SolutionBase


class Solution(SolutionBase):
    def __init__(self):
        super().__init__()
        self.data: list[str] = self.load_data("day02", 2026)[0]

    def part1(self) -> int:
        distance = 0
        pattern = "roygbv"
        current_waypoint = "r"

        for next_position in self.data:
            distance += (pattern.index(next_position) - pattern.index(current_waypoint) - 1) % len(pattern) + 1
            current_waypoint = next_position

        return distance

    def part2(self) -> int:
        distance = sum(6 * appearances - 1 for appearances in Counter(self.data).values())
        return distance


if __name__ == '__main__':
    Solution().run()
