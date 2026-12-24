class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        frequency = [[] for i in range(len(nums) + 1)]

        for num in nums:
            map[num] = map.get(num, 0) + 1
        
        for key, item in map.items():
            frequency[item].append(key)
        
        result = []

        for index in range(len(frequency) - 1, 0, -1):
            for current in frequency[index]:
                result.append(current)

                if len(result) == k:
                    return result
        return result