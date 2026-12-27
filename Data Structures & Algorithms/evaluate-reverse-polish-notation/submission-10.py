class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []

        for num in tokens:

            if num not in ["+", "-", "*", "/"]:
                stack.append(int(num))

            else:
                second_num = stack.pop()
                first_num = stack.pop()

                if num == "+":
                    stack.append(first_num + second_num)

                elif num == "-":
                    stack.append(first_num - second_num)

                elif num == "*":
                    stack.append(first_num * second_num)

                else:
                    stack.append(int(first_num / second_num))

        return stack.pop()
