class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sorting the nums cost nlogn
        output = []
        nums.sort()

        # iterate i through nums, since the array is sorted we can use two pointers to find the sum
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            j, k = i + 1, len(nums) - 1
            while j < k:
                threeSum = nums[i] + nums[j] + nums[k]
                if threeSum < 0:
                    j += 1
                elif threeSum > 0:
                    k -= 1
                elif threeSum == 0:
                    output.append([nums[i], nums[j], nums[k]])
                    j += 1

                    while nums[j] == nums[j-1] and j < k:
                        j += 1

                
        return output
            

        # is greater than 0 and i equal to i-1 we continue the loop
        # mean while we initalize three sum (i + j + k)
        