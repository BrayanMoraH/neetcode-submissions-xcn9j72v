class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}

        for current in strs:
            sorted_current = "".join(sorted(current))

            if sorted_current not in map:
                map[sorted_current] = []
            
            map[sorted_current].append(current)
        
        result = list(map.values())

        return result