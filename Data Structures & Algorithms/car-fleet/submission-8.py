class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = [(p, s) for p, s in zip(position, speed)]
        stack = []
        for pos, s in sorted(cars)[::-1]:
            time = (target - pos) / s
            if not stack or time > stack[-1]:
                stack.append(time)

        return len(stack)