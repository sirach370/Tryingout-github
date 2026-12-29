import ast
import operator
from flask import Flask, jsonify, render_template, request


app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static",
)

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
}
UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def safe_evaluate(node):
    if isinstance(node, ast.Expression):
        return safe_evaluate(node.body)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise ValueError("Only numbers are allowed")
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        left = safe_evaluate(node.left)
        right = safe_evaluate(node.right)
        return OPERATORS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY_OPERATORS:
        return UNARY_OPERATORS[type(node.op)](safe_evaluate(node.operand))
    raise ValueError("Invalid expression")


def calculate(expression):
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("Expression is required")
    if len(expression) > 500:
        raise ValueError("Expression is too long")
    tree = ast.parse(expression, mode="eval")
    return safe_evaluate(tree)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate_route():
    data = request.get_json(silent=True)
    expression = data.get("expression") if isinstance(data, dict) else None
    try:
        result = calculate(expression)
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        return jsonify({"result": str(result)})
    except ZeroDivisionError:
        return jsonify({"error": "Cannot divide by zero"}), 400
    except (SyntaxError, TypeError, ValueError, OverflowError):
        return jsonify({"error": "Invalid expression"}), 400


if __name__ == "__main__":
    app.run(debug=True)
