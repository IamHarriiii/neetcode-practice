class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brackets_map = {
            "(" : ")",
            "{" : "}",
            "[" : "]"
        }

        for ch in s:
            if ch in brackets_map:
                stack.append(brackets_map[ch])
            elif ch in brackets_map.values():
                if not stack:
                    return False
                top_element = stack.pop()
                if top_element != ch:
                    return False
        
        return len(stack) == 0