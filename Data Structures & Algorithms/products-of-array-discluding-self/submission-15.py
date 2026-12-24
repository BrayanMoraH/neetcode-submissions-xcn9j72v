class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [0] * len(nums)
        right = [0] * len(nums) 
        result = [0] * len(nums)
        value = 1

        for index in range(len(nums)):
            left[index] = value
            value *= nums[index]
        
        value = 1
        for index in range(len(nums) -1, -1, -1):
            right[index] = value
            value *= nums[index]
        

        for index in range(len(nums)):
            result[index] = left[index] * right[index]
        
        return result






        