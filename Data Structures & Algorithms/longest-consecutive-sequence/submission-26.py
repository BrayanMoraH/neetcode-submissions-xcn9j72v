class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        my_set = set()
        max_value = 0

        for num in nums:
            my_set.add(num)

        for num in my_set:
            current_sum = 1

            if num -1 not in my_set:
                value = num + 1

                while value in my_set:
                    current_sum += 1
                    value += 1
            
            max_value = max(max_value, current_sum)
        
        return max_value


