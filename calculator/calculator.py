class Calculator:
    def evaluate(self, expression):
        try:
            return eval(expression)
        except (SyntaxError, TypeError) as e:
            raise ValueError("Invalid expression") from e