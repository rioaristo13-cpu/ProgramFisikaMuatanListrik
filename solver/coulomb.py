from sympy import symbols, Eq, solve, sqrt, latex

def solve_equilibrium(q1, q3, distance):
    x = symbols('x')

    steps = []

    # Equation:
    # q1/x² = q3/(d-x)²

    equation = Eq(q1 / x**2, q3 / (distance - x)**2)

    steps.append({
        "title": "Gunakan kondisi ΣF = 0",
        "latex": r"\frac{q_1}{x^2} = \frac{q_3}{(d-x)^2}"
    })

    steps.append({
        "title": "Substitusi nilai",
        "latex": latex(equation)
    })

    # Solve equation
    solutions = solve(equation, x)

    valid_solution = None

    for s in solutions:
        if s.is_real:
            try:
                val = float(s)
                if 0 < val < distance:
                    valid_solution = round(val, 2)
            except:
                pass

    steps.append({
        "title": "Hasil penyelesaian",
        "latex": f"x = {valid_solution} \\text{{ cm}}"
    })

    return {
        "steps": steps,
        "answer": valid_solution
    }