class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for current in strs:
            sorted_str = "".join(sorted(current))

            if sorted_str not in map:
                map[sorted_str] = []
            
            map.get(sorted_str).append(current)
        
        result = list(map.values())

        return result
            

