class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = collections.deque()

        for i in range(len(tokens)):

            # If current token is a number
            if tokens[i] not in ["+", "-", "*", "/"]:
                stack.append(int(tokens[i]))

            # If current token is an operator
            else:
                num1 = stack.pop()
                num2 = stack.pop()
                if tokens[i] == "+":
                    answer = num2 + num1
                elif tokens[i] == "-":
                    answer = num2 - num1
                elif tokens[i] == "*":
                    answer = num2 * num1
                elif tokens[i] == "/":
                    answer = int(num2 / num1)
                stack.append(answer)

        return stack.pop()