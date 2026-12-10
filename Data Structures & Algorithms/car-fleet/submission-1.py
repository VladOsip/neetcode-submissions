class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        fleets = 0
        slowest_time = float("-inf")

        for pos, spd in sorted(zip(position, speed), reverse=True):
            time_to_target = (target - pos) / spd
            if time_to_target > slowest_time:
                slowest_time = time_to_target
                fleets += 1

        return fleets
