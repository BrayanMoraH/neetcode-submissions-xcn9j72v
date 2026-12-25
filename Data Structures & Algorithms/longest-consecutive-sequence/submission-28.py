class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        my_set = set(nums)
        max_value = 0

        for num in my_set:
            if num - 1 in my_set:
                continue
            
            end = num + 1

            while end in my_set:
                end += 1
            
            max_value = max(max_value, end - num)
        
        return max_value