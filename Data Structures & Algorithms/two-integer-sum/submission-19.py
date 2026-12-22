class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}

        for index in range(len(nums)):
            result = target - nums[index]

            if result in map:
                return [map.get(result), index]
            else:
                map[nums[index]] = index
        
        return [-1, -1]
