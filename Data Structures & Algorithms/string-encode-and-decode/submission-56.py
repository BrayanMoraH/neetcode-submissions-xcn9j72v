class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for current in strs:
            result += str(len(current)) + "#" + current
        
        return result

    def decode(self, s: str) -> List[str]:
        result = []

        print(s)
        index = 0
        while index < len(s):
            j = index
            value = ""

            while s[j] != "#":
                value += s[j]
                j += 1
            
            
            value_int = int(value)

            index = j + 1
            j = index + value_int

            print(s[index:j])
            result.append(s[index:j])

            index = j
        
        return result


