class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        fleet_times: list[float] = []

        for pos, spd in sorted(zip(position, speed), reverse=True):
            arrival = (target - pos) / spd
            if not fleet_times or arrival > fleet_times[-1]:
                fleet_times.append(arrival)

        return len(fleet_times)
