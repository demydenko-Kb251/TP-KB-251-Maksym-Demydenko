import re
import operator

NUMBER = re.compile(r"(?:\d+(?:\.\d*)?|\.\d+)")
PRIORITY = {"+": 1, "-": 1, "*": 2, "/": 2, "u+": 3, "u-": 3, "^": 4}
RIGHT = {"^", "u+", "u-"}
OPERATIONS = {"+": operator.add, "-": operator.sub, "*": operator.mul,
              "/": operator.truediv, "^": operator.pow}


def tokenize(expression):
    tokens = []
    i = 0
    while i < len(expression):
        if expression[i].isspace():
            i += 1
            continue
        match = NUMBER.match(expression, i)
        if match:
            tokens.append(match.group())
            i = match.end()
        elif expression[i] in "+-*/^()":
            tokens.append(expression[i])
            i += 1
        else:
            raise ValueError("Invalid symbol: " + expression[i])
    return tokens


def to_rpn(expression):
    output, stack = [], []
    expect_operand = True
    for token in tokenize(expression):
        if NUMBER.fullmatch(token):
            if not expect_operand:
                raise ValueError("Missing operator")
            output.append(token)
            expect_operand = False
        elif token == "(":
            if not expect_operand:
                raise ValueError("Missing operator before (")
            stack.append(token)
        elif token == ")":
            if expect_operand:
                raise ValueError("Missing operand")
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            if not stack:
                raise ValueError("Unmatched parentheses")
            stack.pop()
            expect_operand = False
        elif expect_operand:
            if token not in ("+", "-"):
                raise ValueError("Missing operand")
            stack.append("u" + token)
        else:
            while stack and stack[-1] != "(":
                top = stack[-1]
                if PRIORITY[top] > PRIORITY[token] or (PRIORITY[top] == PRIORITY[token] and token not in RIGHT):
                    output.append(stack.pop())
                else:
                    break
            stack.append(token)
            expect_operand = True
    if expect_operand:
        raise ValueError("Missing operand or empty expression")
    while stack:
        token = stack.pop()
        if token == "(":
            raise ValueError("Unmatched parentheses")
        output.append(token)
    return output


def evaluate_rpn(tokens):
    stack = []
    for token in tokens:
        if NUMBER.fullmatch(token):
            stack.append(float(token))
        elif token in ("u+", "u-"):
            if not stack:
                raise ValueError("Missing operand")
            value = stack.pop()
            stack.append(-value if token == "u-" else value)
        elif token in OPERATIONS:
            if len(stack) < 2:
                raise ValueError("Missing operands")
            b = stack.pop()
            a = stack.pop()
            stack.append(OPERATIONS[token](a, b))
        else:
            raise ValueError("Invalid token")
    if len(stack) != 1:
        raise ValueError("Invalid expression")
    return stack[0]


def main():
    while True:
        expression = input("Expression (or exit): ").strip()
        if expression.lower() == "exit":
            break
        try:
            rpn = to_rpn(expression)
            print("RPN:", " ".join(rpn))
            print("Result:", evaluate_rpn(rpn))
        except (ValueError, ArithmeticError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
