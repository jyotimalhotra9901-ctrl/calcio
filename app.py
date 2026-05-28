"""
Calculator web app — entry point.

Flask is a small Python library for building websites. This file:
  1. Creates the web server (app)
  2. Serves the calculator page (GET /)
  3. Runs math when the user clicks "=" (POST /calculate)
"""

from flask import Flask, render_template, request

app = Flask(__name__)


def safe_eval(expression: str) -> float:
    """
    Evaluate a math expression safely.

    We only allow digits, + - * / . ( ) and spaces — no letters or code.
    That way someone cannot run dangerous Python on your computer.
    """
    allowed = set("0123456789+-*/(). ")
    if not expression or not all(c in allowed for c in expression):
        raise ValueError("Only numbers and + - * / ( ) are allowed.")

    # eval() is normally unsafe; here the character whitelist limits what can run.
    result = eval(expression, {"__builtins__": {}}, {})
    return float(result)


@app.route("/")
def index():
    """Show the calculator page."""
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    """
    Receive the expression from the browser, compute, return the page again
    with the result filled in.
    """
    expression = request.form.get("expression", "").strip()
    result = None
    error = None

    try:
        result = safe_eval(expression)
        # Show whole numbers without ".0" when possible
        if result == int(result):
            result = int(result)
    except ZeroDivisionError:
        error = "Cannot divide by zero."
    except (ValueError, SyntaxError, TypeError, NameError):
        error = "Invalid expression. Use numbers and + - * / only."
    except Exception:
        error = "Something went wrong. Check your expression."

    return render_template(
        "index.html",
        expression=expression,
        result=result,
        error=error,
    )


if __name__ == "__main__":
    # debug=True reloads the server when you edit files (handy while learning).
    app.run(debug=True, port=5000)
