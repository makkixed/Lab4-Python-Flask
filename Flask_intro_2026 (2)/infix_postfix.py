class InfixPostfixConverter:
    def __init__(self, expression):
        self.expression = expression
        self.steps = []

    def get_precedence(self, op):
        if op in ('+', '-'):
            return 1
        if op in ('*', '/'):
            return 2
        if op == '^':
            return 3
        return 0

    def is_operand(self, char):
        return char.isalnum()

    def convert(self):
        expression = self.expression.replace(" ", "")
        ops_stack = []
        output = []
        
        self.steps.append(f"Input Expression: {expression}")

        for i, char in enumerate(expression):
            if self.is_operand(char):
                output.append(char)
                self.steps.append(f"Token '{char}' is an operand. Output: {' '.join(output)}")
            elif char == '(':
                ops_stack.append(char)
                self.steps.append(f"Token '(' (opening bracket). Pushed to ops stack.")
            elif char == ')':
                self.steps.append(f"Token ')' (closing bracket). Pop until '(' found.")
                while ops_stack and ops_stack[-1] != '(':
                    popped = ops_stack.pop()
                    output.append(popped)
                    self.steps.append(f"Popped '{popped}' to output. Output: {' '.join(output)}")
                if ops_stack and ops_stack[-1] == '(':
                    ops_stack.pop()
                    self.steps.append(f"Popped '(' from ops stack.")
            else: # Operator (+, -, *, /, ^)
                self.steps.append(f"Token '{char}' is an operator.")
                while (ops_stack and ops_stack[-1] != '(' and 
                       self.get_precedence(ops_stack[-1]) >= self.get_precedence(char)):
                    popped = ops_stack.pop()
                    output.append(popped)
                    self.steps.append(f"Higher/Equal precedence. Popped '{popped}' to output.")
                ops_stack.append(char)
                self.steps.append(f"Pushed '{char}' onto ops stack.")

        # Pop remaining operators
        while ops_stack:
            popped = ops_stack.pop()
            output.append(popped)
            self.steps.append(f"End of expression. Popped remaining '{popped}' to output.")

        postfix_result = "".join(output)
        self.steps.append(f"Final Postfix Expression: {postfix_result}")
        return postfix_result, self.steps