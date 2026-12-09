class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [(p, s) for p, s in zip(position, speed)]
        carFleets = []

        for p, s in sorted(pairs)[::-1]:
            time = (target - p) / s
        
            if not carFleets or carFleets[-1] < time:
                carFleets.append(time)

        return len(carFleets)