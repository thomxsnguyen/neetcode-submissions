class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort() # O(nlogn)


        # first loop to solve the first value O(n)
        # second loop to solve the second and third value O(n)
        # total time complexity is O(n^2)
        
        # each number in the sorted array as a possible first value
        for i, a in enumerate(nums):
            if i > 0 and a == nums[i - 1]: #same value as before
                continue
            
            # use two pointers to solve rest of the array
            l, r = i + 1, len(nums) - 1
            while l < r:
                threeSum = a + nums[l] + nums[r]
                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l += 1
                else:
                    result.append([a, nums[l], nums[r]])
                    l += 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
            
        return result
        


        # brute force solution:

        # 
                

    
    
  

    