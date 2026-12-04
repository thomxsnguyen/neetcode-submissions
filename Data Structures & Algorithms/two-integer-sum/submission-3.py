class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ht = {}

        for i, v in enumerate(nums):
            complement = target - v
            if complement in ht:
                return [ht[complement], i]
            ht[v] = i
        return []