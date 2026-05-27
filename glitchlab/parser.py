"""Input parsing helpers for PreCalc GlitchLab.

This file turns student-friendly math input into SymPy-friendly expressions.
The goal is not to understand every possible handwritten notation, but to make
common precalculus typing mistakes easier to survive.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import re
from typing import Optional

import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
    function_exponentiation,
)

x, y = sp.symbols("x y")

# Names students are likely to type. SymPy needs these in local_dict.
LOCAL_DICT = {
    "x": x,
    "y": y,
    "pi": sp.pi,
    "e": sp.E,
    "E": sp.E,
    "sqrt": sp.sqrt,
    "sin": sp.sin,
    "cos": sp.cos,
    "tan": sp.tan,
    "sec": sp.sec,
    "csc": sp.csc,
    "cot": sp.cot,
    "asin": sp.asin,
    "acos": sp.acos,
    "atan": sp.atan,
    "ln": sp.log,
    "log": sp.log,
    "exp": sp.exp,
    "abs": sp.Abs,
}

TRANSFORMATIONS = standard_transformations + (
    implicit_multiplication_application,
    convert_xor,
    function_exponentiation,
)


@dataclass
class ParsedInput:
    original: str
    normalized: str
    kind: str
    expression: Optional[sp.Expr] = None
    lhs: Optional[sp.Expr] = None
    rhs: Optional[sp.Expr] = None
    equation_expr: Optional[sp.Expr] = None
    variable: sp.Symbol = x
    warnings: list[str] = field(default_factory=list)


def normalize_math_text(text: str) -> str:
    """Normalize casual student input into something closer to Python/SymPy.

    Examples:
        x^2 - 4  -> x**2 - 4
        x2 - 5x  -> x**2 - 5*x  (handled partly here and partly by SymPy parser)
        √(x+4)   -> sqrt(x+4)
    """
    s = text.strip()
    s = s.replace("−", "-").replace("–", "-").replace("—", "-")
    s = s.replace("^", "**")
    s = s.replace("√", "sqrt")
    s = s.replace("π", "pi")

    # Convert a common student shorthand like x2 into x**2.
    # This is intentionally conservative: only one letter followed by one digit.
    s = re.sub(r"\b([a-zA-Z])([2-9])\b", r"\1**\2", s)

    # Convert y = ... spacing variants to a normal equals sign.
    s = re.sub(r"\s+", " ", s)
    return s


def _parse_expr_safe(text: str) -> sp.Expr:
    return parse_expr(
        text,
        local_dict=LOCAL_DICT,
        transformations=TRANSFORMATIONS,
        evaluate=True,
    )


def parse_user_input(text: str) -> ParsedInput:
    """Parse input and classify it as an expression, equation, or function."""
    original = text
    normalized = normalize_math_text(text)
    warnings: list[str] = []

    if not normalized:
        raise ValueError("Type a math expression or equation first.")

    # Streamlit users often type f(x)=... Treat it as y=... for graphing/analysis.
    normalized_for_split = re.sub(r"^f\s*\(\s*x\s*\)\s*=", "y=", normalized, flags=re.I)

    if "=" in normalized_for_split:
        parts = normalized_for_split.split("=")
        if len(parts) != 2:
            raise ValueError("I found more than one equals sign. Try entering one equation at a time.")
        left_text, right_text = parts[0].strip(), parts[1].strip()
        lhs = _parse_expr_safe(left_text)
        rhs = _parse_expr_safe(right_text)
        eq_expr = sp.simplify(lhs - rhs)

        if str(lhs) == "y":
            kind = "function"
            expression = rhs
        else:
            kind = "equation"
            expression = eq_expr

        return ParsedInput(
            original=original,
            normalized=normalized,
            kind=kind,
            expression=expression,
            lhs=lhs,
            rhs=rhs,
            equation_expr=eq_expr,
            variable=x,
            warnings=warnings,
        )

    expr = _parse_expr_safe(normalized)
    return ParsedInput(
        original=original,
        normalized=normalized,
        kind="expression",
        expression=expr,
        variable=x,
        warnings=warnings,
    )


def classify_expression(expr: sp.Expr) -> list[str]:
    """Return simple tags that help the UI decide what to show."""
    tags: list[str] = []
    variable = x

    try:
        if expr.is_polynomial(variable):
            degree = sp.Poly(expr, variable).degree()
            if degree == 1:
                tags.append("linear")
            elif degree == 2:
                tags.append("quadratic")
            elif degree > 2:
                tags.append("polynomial")
    except Exception:
        pass

    if any(expr.has(fn) for fn in (sp.sin, sp.cos, sp.tan, sp.sec, sp.csc, sp.cot)):
        tags.append("trig")
    if expr.has(sp.log):
        tags.append("logarithmic")
    if expr.has(sp.exp) or expr.has(sp.E):
        tags.append("exponential")
    if expr.has(sp.sqrt) or any(isinstance(p, sp.Pow) and p.exp == sp.Rational(1, 2) for p in expr.atoms(sp.Pow)):
        tags.append("radical")

    num, den = sp.fraction(sp.together(expr))
    if den != 1:
        tags.append("rational")

    if not tags:
        tags.append("general")
    return tags


def latex_or_text(obj) -> str:
    """Return a readable string for Streamlit."""
    try:
        return sp.latex(obj)
    except Exception:
        return str(obj)
