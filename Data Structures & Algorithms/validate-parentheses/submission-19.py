class Solution:
    def isValid(self, s: str) -> bool:
        my_stack = []
        my_map = {}

        my_map[")"] = "("
        my_map["}"] = "{"
        my_map["]"] = "["

        for current in s:
            if current == "(" or current == "{" or current == "[":
               
                my_stack.append(current)
            elif not my_stack:
                return False
            elif my_stack and my_map.get(current) != my_stack[-1]:
                return False
            else:
                my_stack.pop()
        
        return len(my_stack) == 0







        