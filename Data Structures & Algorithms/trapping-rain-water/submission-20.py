class Solution:
    def trap(self, height: List[int]) -> int:
        left = [0] * len(height)
        right = [0] * len(height)

        max_value = 0
        for index in range(len(left)):
            max_value = max(max_value, height[index])
            left[index] = max_value
        
        max_value = 0 
        for index in range(len(right) - 1, -1, -1):
            max_value = max(max_value, height[index])
            right[index] = max_value
        
        current_sum = 0
        for index in range(len(height)):
            current_sum += min(left[index], right[index]) - height[index]

        return current_sum