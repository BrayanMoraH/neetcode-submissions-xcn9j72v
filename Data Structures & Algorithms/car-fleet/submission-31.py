class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        groups = [[0, 0] for _ in range(len(position))]
        stack = []

        for index in range(len(position)):
            groups[index][0] = position[index]
            groups[index][1] = speed[index]

        groups_sorted = sorted(groups, key=lambda x: x[0], reverse=True)

        for index in range(len(groups_sorted)):
            current = groups_sorted[index]
            result = (target - current[0]) / current[1]

            if not stack:
                stack.append(result)
                continue
            
            if result > stack[-1]:
                stack.append(result)

        
        
        return len(stack)
        