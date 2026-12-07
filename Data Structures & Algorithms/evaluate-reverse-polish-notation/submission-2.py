class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # most recent numbers always the one used next
        # as scan the tokens:
        # when see a number push it onto stack
        # see a operator, pop the top two numbers apply the operation and 
        # push the results (number) back
        # this way stack alwasy holds the intermediate results 
        # final remaining value is the answer
        stack = []
        for c in tokens:
            if c == "+":
                stack.append(stack.pop() + stack.pop())
            elif c == "-":
                a = stack.pop()
                b = stack.pop()
                stack.append(b - a)
            elif c == "*":
                stack.append(stack.pop() * stack.pop())
            elif c == "/":
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b / a))
            else:
                stack.append(int(c))
        return stack[0]

            


        