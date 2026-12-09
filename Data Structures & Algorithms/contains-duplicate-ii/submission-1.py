class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        left = 0
        charSet = set()

        for right in range(len(nums)):
            if right - left > k:
                charSet.remove(nums[left])
                left += 1
            
            if nums[right] in charSet:
                return True
            
            charSet.add(nums[right])
        
        return False
