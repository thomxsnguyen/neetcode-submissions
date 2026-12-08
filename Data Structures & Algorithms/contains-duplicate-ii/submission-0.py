class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        left = 0
        ht = {}

        for i in range(len(nums)):
            if nums[i] in ht and abs(ht[nums[i]] - i) <= k:
                return True
            ht[nums[i]] = i
            
        
        return False