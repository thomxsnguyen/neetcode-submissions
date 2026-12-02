class Solution:
    def trap(self, height: List[int]) -> int:
        # observations:

        # -in the image the water trapped equals to min(2, 3) - the value between them
        # formula trapped water at index i is given by : min(height[l], height[r]) - height[i]

        #brute force
        l, r = 0, len(height) - 1
        leftMax, rightMax, trapped = height[l], height[r], 0

        while l < r:
            if leftMax < rightMax:
                l += 1
                leftMax = max(leftMax, height[l])
                trapped += leftMax - height[l]
            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                trapped += rightMax - height[r]
            
        return trapped

                