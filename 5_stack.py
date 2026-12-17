class Stack:

    def __init__(self):
        self.stack = []

    def push(self, value):
        self.stack.append(value)

    def postfix_eval(self, char):
        self.stack = []

        for x in range(len(char)):

            if char[x].isdigit():
                self.stack.append(int(char[x]))

            elif char[x] == "+":
                a = self.stack.pop()
                b = self.stack.pop()
                result = a + b
                self.stack.append(result)

            elif char[x] == "-":
                a = self.stack.pop()
                b = self.stack.pop()
                result = b - a
                self.stack.append(result)

            elif char[x] == "*":
                a = self.stack.pop()
                b = self.stack.pop()
                result = a * b
                self.stack.append(result)

            elif char[x] == "/":
                a = self.stack.pop()
                b = self.stack.pop()
                result = b / a
                self.stack.append(result)

        return self.stack[-1]


s = Stack()
print(s.postfix_eval("23*54*+"))