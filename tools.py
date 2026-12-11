import ast
import operator


# فقط این عملگرها مجاز هستند
ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
}


def calculator(expression):
    try:
        tree = ast.parse(expression, mode="eval")

        def calculate(node):

            # عدد
            if isinstance(node, ast.Constant) and isinstance(
                node.value, (int, float)
            ):
                return node.value

            # عملیات ریاضی مجاز
            if isinstance(node, ast.BinOp):
                if type(node.op) not in ALLOWED_OPERATORS:
                    raise ValueError("Operator not allowed")

                left = calculate(node.left)
                right = calculate(node.right)

                return ALLOWED_OPERATORS[type(node.op)](
                    left, right
                )

            raise ValueError("Operation not allowed")

        return calculate(tree.body)

    except Exception:
        return "Invalid calculation"


if __name__ == "__main__":

    print("Allowed:")
    print(calculator("125 * 48"))

    print("\nNot allowed:")
    print(calculator("2 ** 10"))