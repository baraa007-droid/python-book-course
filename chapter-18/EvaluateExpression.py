"""Chapter 18 case study (18.8): evaluate an infix expression.

Two stacks (values and operators), precedence, and parentheses.
Also a postfix (reverse Polish) evaluator with a single stack.
"""

precedence = {"+": 1, "-": 1, "*": 2, "/": 2}


def tokens(expr):
    """Yield integer and operator/parenthesis tokens (generator, 18.4)."""
    i = 0
    while i < len(expr):
        ch = expr[i]
        if ch.isdigit():
            j = i
            while j < len(expr) and expr[j].isdigit():
                j += 1
            yield int(expr[i:j])
            i = j
        elif ch in "+-*/()":
            yield ch
            i += 1
        else:
            i += 1


def apply_top(values, operators):
    op = operators.pop()
    b = values.pop()
    a = values.pop()
    if op == "+":
        values.append(a + b)
    elif op == "-":
        values.append(a - b)
    elif op == "*":
        values.append(a * b)
    elif op == "/":
        values.append(a / b)


def evaluate(expr):
    values, operators = [], []
    for tok in tokens(expr):
        if isinstance(tok, int):
            values.append(tok)
        elif tok == "(":
            operators.append(tok)
        elif tok == ")":
            while operators[-1] != "(":
                apply_top(values, operators)
            operators.pop()
        else:
            while (operators and operators[-1] != "("
                   and precedence[operators[-1]] >= precedence[tok]):
                apply_top(values, operators)
            operators.append(tok)
    while operators:
        apply_top(values, operators)
    return values.pop()


def postfix(expr):
    stack = []
    for tok in expr.split():
        if tok.isdigit():
            stack.append(int(tok))
        else:
            b, a = stack.pop(), stack.pop()
            stack.append({"+": a + b, "-": a - b,
                          "*": a * b, "/": a / b}[tok])
    return stack.pop()


if __name__ == "__main__":
    print(evaluate("(1 + 2) * 3"))        # 9
    print(evaluate("1 + 2 * 3"))          # 7
    print(evaluate("12 + 3 * (4 - 1)"))   # 21
    print(evaluate("2 + 3 * 4"))          # 14
    print(postfix("2 3 4 * +"))           # 14
