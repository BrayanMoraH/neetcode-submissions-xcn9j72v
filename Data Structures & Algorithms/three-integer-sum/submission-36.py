class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums_sorted = sorted(nums)
        print(nums_sorted)
        result = []

        for index in range(len(nums_sorted)):
            if index > 0 and nums_sorted[index] == nums_sorted[index - 1]:
                continue
            
            left = index + 1
            right = len(nums_sorted) - 1

            while(left < right):
                current_sum = nums_sorted[left] + nums_sorted[right] + nums_sorted[index]

                if current_sum > 0:
                    right -= 1
                elif current_sum < 0:
                    left += 1
                else:
                    result.append([nums_sorted[left], nums_sorted[right], nums_sorted[index]])
                    left += 1
                    right -= 1

                    while left < len(nums_sorted) and nums_sorted[left] == nums_sorted[left -1]:
                        left += 1
            
        return result


