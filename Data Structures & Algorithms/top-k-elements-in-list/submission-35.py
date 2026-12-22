class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            map[num] = 1 + map.get(num, 0)
        
        for key, value in map.items():
            freq[value].append(key)
        
        result = []

        for index in range(len(freq) -1, 0, -1):
            for current in freq[index]:
                result.append(current)

                if len(result) == k:
                    return result
                
        return result
