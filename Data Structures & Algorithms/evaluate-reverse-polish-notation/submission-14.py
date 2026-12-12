class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        op = ["+", "-", "*", "/"]
        for token in tokens:
            if token not in op:
                stack.append(int(token))
            else:
                lastn = int(stack.pop())
                if token == op[0]:
                    stack[-1] += lastn
                elif token == op[1]:
                    stack[-1] -= lastn
                elif token == op[2]:
                    stack[-1] *= lastn
                elif token == op[3]:
                    if stack[-1] == 0 or lastn == 0:
                        stack[-1] = 0
                    else:
                        stack[-1] = int(stack[-1] / lastn)
        return int(stack[-1])