class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        import heapq
        output = []

        heapq.heapify(nums)

        length = len(nums)

        for i in range(length):
            num = heapq.heappop(nums)
            output.append(num)
        
        return output

