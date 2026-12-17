
class Stack:

    def __init__(self):
        self.stack = []

    def isBalance(self):
        closing = [")", "]", "}"]
        symbol = input("Enter the symbols: ")

        for char in symbol:

            if char not in closing:
                self.stack.append(char)

            else:
                if len(self.stack) == 0:
                    print("Not Balanced")
                    return

                if char == ")" and self.stack[-1] == "(":
                    self.stack.pop()
                elif char == "]" and self.stack[-1] == "[":
                    self.stack.pop()
                elif char == "}" and self.stack[-1] == "{":
                    self.stack.pop()

                else:
                    print("Not Balanced")
                    return

        if len(self.stack) == 0:
            print("Balanced")
        else:
            print("Not Balanced")


s = Stack()
s.isBalance()
