import ast
import operator
from datetime import datetime

from database import save_history, get_history


# Safe arithmetic operations
ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}


def evaluate_node(node):

    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value

    elif isinstance(node, ast.BinOp):
        if type(node.op) in ALLOWED_OPERATORS:
            left = evaluate_node(node.left)
            right = evaluate_node(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 10:
                raise ValueError("Exponent is too large.")

            return ALLOWED_OPERATORS[type(node.op)](
                left, right
            )

    elif isinstance(node, ast.UnaryOp):
        if type(node.op) in ALLOWED_OPERATORS:
            return ALLOWED_OPERATORS[type(node.op)](
                evaluate_node(node.operand)
            )

    raise ValueError("Unsupported mathematical expression.")


# Tool 1: Calculator
def calculate(expression):

    tree = ast.parse(expression, mode="eval")

    result = evaluate_node(tree.body)

    return result


# Tool 2: Unit Converter
def convert_units(value, unit_from, unit_to):

    conversions = {

        ("km", "m"): lambda x: x * 1000,
        ("m", "km"): lambda x: x / 1000,

        ("kg", "g"): lambda x: x * 1000,
        ("g", "kg"): lambda x: x / 1000,

        ("miles", "km"): lambda x: x * 1.60934,
        ("km", "miles"): lambda x: x / 1.60934,

        ("cm", "m"): lambda x: x / 100,
        ("m", "cm"): lambda x: x * 100,

        ("lb", "kg"): lambda x: x * 0.453592,
        ("kg", "lb"): lambda x: x / 0.453592,

        ("bytes", "kb"): lambda x: x / 1024,
        ("kb", "bytes"): lambda x: x * 1024,

        ("kb", "mb"): lambda x: x / 1024,
        ("mb", "kb"): lambda x: x * 1024,

        ("mb", "gb"): lambda x: x / 1024,
        ("gb", "mb"): lambda x: x * 1024
    }

    unit_from = unit_from.lower()
    unit_to = unit_to.lower()

    key = (unit_from, unit_to)

    if key in conversions:
        result = conversions[key](float(value))
        return f"{value} {unit_from} = {result} {unit_to}"

    # Temperature conversions
    if unit_from == "celsius" and unit_to == "fahrenheit":
        return (float(value) * 9 / 5) + 32

    if unit_from == "fahrenheit" and unit_to == "celsius":
        return (float(value) - 32) * 5 / 9

    if unit_from == "celsius" and unit_to == "kelvin":
        return float(value) + 273.15

    if unit_from == "kelvin" and unit_to == "celsius":
        return float(value) - 273.15

    raise ValueError("Unsupported unit conversion.")


# Tool 3: Text Analyzer
def analyze_text(text):

    words = text.split()

    sentences = [
        sentence for sentence in text.split(".")
        if sentence.strip()
    ]

    return {
        "characters": len(text),
        "words": len(words),
        "sentences": len(sentences)
    }


# Tool 4: Save Interaction
def save_interaction(instruction, tool, result):

    save_history(
        instruction,
        tool,
        result
    )

    return "Interaction saved successfully."


# Tool 5: Retrieve History
def retrieve_history():

    return get_history()


# Tool 6: Search History
def search_history(keyword):

    history = get_history()

    results = []

    for record in history:

        if keyword.lower() in str(
            record["user_instruction"]
        ).lower():

            results.append(record)

    return results


# Tool 7: System Time
def get_system_time():

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


# Available tools dictionary
AVAILABLE_TOOLS = {

    "calculator": calculate,
    "unit_converter": convert_units,
    "text_analyzer": analyze_text,
    "save_interaction": save_interaction,
    "retrieve_history": retrieve_history,
    "search_history": search_history,
    "system_time": get_system_time
}