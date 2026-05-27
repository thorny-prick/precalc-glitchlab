"""Small student-friendly calculators for the Toolbox page."""

from __future__ import annotations

import sympy as sp

x, y = sp.symbols("x y")


def quadratic_solver(a: float, b: float, c: float) -> dict:
    disc = b**2 - 4 * a * c
    if a == 0:
        raise ValueError("a cannot be 0 for a quadratic.")
    roots = sp.solve(sp.Eq(a * x**2 + b * x + c, 0), x)
    vertex_x = -b / (2 * a)
    vertex_y = a * vertex_x**2 + b * vertex_x + c
    return {"discriminant": disc, "roots": roots, "vertex": (vertex_x, vertex_y)}


def slope(x1: float, y1: float, x2: float, y2: float):
    if x2 == x1:
        return "undefined vertical slope"
    return (y2 - y1) / (x2 - x1)


def distance(x1: float, y1: float, x2: float, y2: float):
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5


def midpoint(x1: float, y1: float, x2: float, y2: float):
    return ((x1 + x2) / 2, (y1 + y2) / 2)


def compose_functions(f_expr: str, g_expr: str):
    from .parser import parse_user_input
    f = parse_user_input(f_expr).expression
    g = parse_user_input(g_expr).expression
    return sp.simplify(f.subs(x, g))


def inverse_function(expr_text: str):
    from .parser import parse_user_input
    expr = parse_user_input(expr_text).expression
    solution = sp.solve(sp.Eq(y, expr), x)
    return solution[0] if solution else None


def solve_system(eq1_text: str, eq2_text: str):
    from .parser import parse_user_input
    p1 = parse_user_input(eq1_text)
    p2 = parse_user_input(eq2_text)
    if p1.equation_expr is None or p2.equation_expr is None:
        raise ValueError("Enter both equations with equals signs.")
    return sp.solve([sp.Eq(p1.equation_expr, 0), sp.Eq(p2.equation_expr, 0)], (x, y), dict=True)
