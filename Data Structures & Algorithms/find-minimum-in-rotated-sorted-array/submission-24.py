class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        min_value = float('inf')

        while left < right:

            if(nums[left] < nums[right]):
                min_value = min(min_value, nums[left])
            
            middle = (left + right) // 2
            
            min_value = min(nums[middle], min_value)

            if(nums[left] <= nums[middle]):
                left = middle + 1
            else:
                right = middle - 1
        
        min_value = min(min_value, nums[left])
        return min_value
        


