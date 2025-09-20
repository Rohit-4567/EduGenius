# Math solver code here
import re
import math
import sympy as sp

x = sp.symbols('x')  # Variable for algebra

def solve_math(message: str) -> str:
    try:
        msg = message.lower().strip()
        msg = msg.replace("^", "**")  # Convert ^ to ** for powers
        msg_eval = re.sub(r"sqrt\((.*?)\)", r"math.sqrt(\1)", msg)

        # ---------------- Arithmetic & Power & Sqrt ----------------
        if re.fullmatch(r"[0-9\+\-\*/\(\)\.\s\w]*", msg_eval):
            steps = []

            # Handle sqrt explicitly
            sqrt_matches = re.findall(r'math\.sqrt\((.*?)\)', msg_eval)
            for s in sqrt_matches:
                try:
                    val = eval(f"math.sqrt({s})", {"math": math})
                    msg_eval = msg_eval.replace(f"math.sqrt({s})", str(val))
                    steps.append(f"sqrt({s}) = {val}")
                except Exception:
                    pass

            try:
                answer = eval(msg_eval, {"math": math})
                steps.append(f"Evaluate: {msg_eval} = {answer}")
                return "\n".join(steps) + f"\n✅ Answer: {answer}"
            except Exception:
                pass

        # ---------------- Algebra with x ----------------
        if "x" in msg:
            steps = []
            if "=" in msg:  # Equation form
                lhs_str, rhs_str = map(str.strip, msg.split("="))
                lhs, rhs = sp.sympify(lhs_str), sp.sympify(rhs_str)
                eq = lhs - rhs
                steps.append(f"The equation: {lhs_str} = {rhs_str}")
                solutions = sp.solve(eq, x)
                if solutions:
                    steps.append(f"Solution(s): x = {solutions}")
                    return "\n".join(steps) + f"\n✅ Final Answer: {solutions}"
            else:  # Expression like "2*x + 5"
                eq = sp.sympify(msg)
                solutions = sp.solve(eq, x)
                if solutions:
                    return f"Solve: {msg} = 0\n✅ x = {solutions}"

        return "Sorry, I cannot solve this."
    except Exception as e:
        return f"Error in solving: {e}"
