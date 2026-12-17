class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1

        leftMax, rightMax = height[0], height[-1]

        trappedWater = 0

        while left < right:
            if height[left] <= height[right]:
                left += 1
                leftMax = max(leftMax, height[left])
                trappedWater += leftMax - height[left]
            else:
                right -= 1
                rightMax = max(rightMax, height[right])
                trappedWater += rightMax - height[right]
            
        return trappedWater