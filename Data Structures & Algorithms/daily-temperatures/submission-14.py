class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)

        for index in range(len(temperatures)):
            if not stack:
                stack.append(index)
                continue
            
            while stack and temperatures[index] > temperatures[stack[-1]]:
                current_index = stack.pop()
                result[current_index] = index - current_index
            
            stack.append(index)
        
        return result




        