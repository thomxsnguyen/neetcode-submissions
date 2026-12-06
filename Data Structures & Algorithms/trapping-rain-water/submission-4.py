class Solution:
    def trap(self, height: List[int]) -> int:
        
        maxLeft, maxRight, trappedAmount = height[0], height[-1], 0
        l, r = 0, len(height) - 1

        while l < r:
            if maxLeft <= maxRight:
                l += 1
                maxLeft = max(maxLeft, height[l])
                trappedAmount += maxLeft - height[l]
            elif maxLeft > maxRight:
                r -= 1
                maxRight = max(maxRight, height[r])
                trappedAmount += maxRight - height[r]
            
        return trappedAmount

