class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for ch in tokens:
            if ch in "+-/*":
                b = int(stack.pop())
                a = int(stack.pop())

                if ch == "+":
                    stack.append(a + b)
                elif ch == "-":
                    stack.append(a - b)
                elif ch == "*":
                    stack.append(a * b)
                else:
                    division = a / b
                    if division < 0:
                        stack.append(ceil(division))
                    else:
                        stack.append(floor(division))
            else:
                stack.append(int(ch))
        
        return stack[0]