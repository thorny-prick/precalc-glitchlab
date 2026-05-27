"""Educational solving and analysis logic for PreCalc GlitchLab."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import sympy as sp
from sympy.calculus.util import continuous_domain, function_range

from .parser import ParsedInput, x, classify_expression


@dataclass
class SolutionResult:
    title: str
    interpreted_as: str
    final_answer: str
    method: str
    steps: list[str] = field(default_factory=list)
    formula_used: str = ""
    quick_check: str = ""
    common_mistake: str = ""
    key_features: dict[str, Any] = field(default_factory=dict)
    tags: list[str] = field(default_factory=list)
    raw: Any = None


def _fmt(value: Any) -> str:
    try:
        return str(sp.simplify(value))
    except Exception:
        return str(value)


def _safe_solve(expr: sp.Expr, variable: sp.Symbol = x):
    try:
        return sp.solve(sp.Eq(expr, 0), variable)
    except Exception:
        try:
            return list(sp.solveset(sp.Eq(expr, 0), variable, domain=sp.S.Reals))
        except Exception:
            return []


def _domain(expr: sp.Expr) -> str:
    try:
        return str(continuous_domain(expr, x, sp.S.Reals))
    except Exception:
        return "Could not determine automatically. Check denominators, even roots, and logs."


def _range(expr: sp.Expr) -> str:
    try:
        return str(function_range(expr, x, sp.S.Reals))
    except Exception:
        return "Could not determine automatically. Use the graph and transformations to reason it out."


def analyze_key_features(expr: sp.Expr) -> dict[str, Any]:
    """Find useful precalc features when SymPy can do it safely."""
    features: dict[str, Any] = {}
    simplified = sp.simplify(expr)

    features["simplified"] = simplified
    features["domain"] = _domain(simplified)
    features["range"] = _range(simplified)

    try:
        y_intercept = simplified.subs(x, 0)
        if y_intercept.is_real or y_intercept.is_number:
            features["y_intercept"] = (0, sp.simplify(y_intercept))
    except Exception:
        pass

    roots = _safe_solve(simplified, x)
    if roots:
        features["roots_or_zeros"] = roots

    try:
        if simplified.is_polynomial(x):
            poly = sp.Poly(simplified, x)
            degree = poly.degree()
            features["degree"] = degree
            features["leading_coefficient"] = poly.LC()
            if degree == 2:
                a, b, c = poly.all_coeffs()
                h = sp.simplify(-b / (2 * a))
                k = sp.simplify(simplified.subs(x, h))
                features["vertex"] = (h, k)
                features["axis_of_symmetry"] = f"x = {h}"
    except Exception:
        pass

    try:
        num, den = sp.fraction(sp.together(simplified))
        if den != 1:
            vertical = sp.solve(sp.Eq(den, 0), x)
            if vertical:
                features["vertical_asymptotes"] = vertical
            # Horizontal asymptote by limit at infinity, when it exists.
            lim_pos = sp.limit(simplified, x, sp.oo)
            lim_neg = sp.limit(simplified, x, -sp.oo)
            if lim_pos == lim_neg and lim_pos not in (sp.oo, -sp.oo, sp.zoo):
                features["horizontal_asymptote"] = f"y = {lim_pos}"
    except Exception:
        pass

    return features


def solve_parsed(parsed: ParsedInput, eli13: bool = False) -> SolutionResult:
    """Solve or analyze a parsed expression/equation with student-friendly notes."""
    expr = sp.simplify(parsed.equation_expr if parsed.kind == "equation" else parsed.expression)
    tags = classify_expression(expr)

    if parsed.kind == "equation":
        return _solve_equation(parsed, expr, tags, eli13)
    if parsed.kind == "function":
        return _analyze_function(parsed, tags, eli13)
    return _analyze_expression(parsed, tags, eli13)


def _solve_equation(parsed: ParsedInput, expr: sp.Expr, tags: list[str], eli13: bool) -> SolutionResult:
    solutions = _safe_solve(expr, parsed.variable)
    features = analyze_key_features(expr)

    interpreted = f"{parsed.lhs} = {parsed.rhs}  →  solve {sp.simplify(expr)} = 0"
    final = ", ".join([f"x = {_fmt(s)}" for s in solutions]) if solutions else "No exact solution found automatically."

    steps: list[str] = [
        f"Move everything to one side: {parsed.lhs} - ({parsed.rhs}) = 0.",
        f"Simplify that expression: {sp.simplify(expr)} = 0.",
    ]
    formula = ""
    method = "SymPy solve with custom precalculus explanation"
    mistake = "Do not forget that whatever you do to one side of an equation must also happen to the other side."
    check = "Plug each answer back into the original equation and make sure the left side equals the right side."

    if "linear" in tags:
        method = "Linear equation solving"
        steps.append("For a linear equation, isolate x by undoing addition/subtraction first, then multiplication/division.")
        if solutions:
            steps.append(f"The value that balances the equation is x = {_fmt(solutions[0])}.")
        if eli13:
            steps = [
                "The goal is to get x by itself.",
                "I moved all the number stuff away from x using opposite operations.",
                f"That leaves: {final}.",
            ]
    elif "quadratic" in tags:
        method = "Quadratic solving"
        try:
            poly = sp.Poly(expr, x)
            a, b, c = poly.all_coeffs()
            formula = "Quadratic formula: x = (-b ± sqrt(b² - 4ac)) / 2a"
            factored = sp.factor(expr)
            steps.extend([
                f"This is quadratic because the highest power is x².",
                f"Standard form is ax² + bx + c = 0, so a={a}, b={b}, c={c}.",
                f"Factored form, when possible: {factored} = 0.",
                f"Solutions: {final}.",
            ])
            mistake = "A common mistake is losing the ± in the quadratic formula or using b instead of -b."
            check = "On the graph, the solutions are the x-intercepts where the curve crosses or touches the x-axis."
        except Exception:
            pass
        if eli13:
            steps = [
                "A quadratic makes a U-shaped graph called a parabola.",
                "Solving it means finding where that graph hits the x-axis.",
                f"For this one, the answer is: {final}.",
            ]
    elif "trig" in tags:
        method = "Trigonometric equation solving"
        formula = "Trig solutions often repeat every 2π or π depending on the function."
        steps.append("Trig equations can have repeating answers because sine, cosine, and tangent cycle forever.")
        steps.append("The exact answer shown may be a principal answer. Use the unit circle to find related angles.")
        mistake = "Do not forget periodic solutions. sin(x)=0 is not only x=0; it repeats every π."
    elif "logarithmic" in tags:
        method = "Logarithmic equation solving"
        formula = "log rules: log(a)+log(b)=log(ab), and log(a)-log(b)=log(a/b)"
        steps.append("Before solving logs, check the domain: log inputs must be positive.")
        mistake = "Never take log of zero or a negative number in real-number precalc."
    elif "exponential" in tags:
        method = "Exponential equation solving"
        formula = "If a^u = a^v, then u = v. Otherwise logs can help isolate the exponent."
        steps.append("Exponential equations often need matching bases or logarithms.")
        mistake = "Do not divide exponents like normal coefficients. Use exponent rules or logs."

    return SolutionResult(
        title="Equation Solve Result",
        interpreted_as=interpreted,
        final_answer=final,
        method=method,
        steps=steps,
        formula_used=formula,
        quick_check=check,
        common_mistake=mistake,
        key_features=features,
        tags=tags,
        raw=solutions,
    )


def _analyze_function(parsed: ParsedInput, tags: list[str], eli13: bool) -> SolutionResult:
    expr = sp.simplify(parsed.expression)
    features = analyze_key_features(expr)
    final = f"f(x) = {expr}"

    steps = [
        f"I interpreted this as a function: y = {expr}.",
        "For functions, the most useful precalc move is to inspect the graph features.",
        "I checked for domain, range, intercepts, roots/zeros, and special features like vertex or asymptotes.",
    ]
    if eli13:
        steps = [
            "Think of this as a machine: you put in x, and it gives back y.",
            "The graph shows what the machine does visually.",
            "Important places are where it crosses the axes, turns around, or breaks.",
        ]

    return SolutionResult(
        title="Function Analysis Result",
        interpreted_as=f"y = {expr}",
        final_answer=final,
        method="Function feature analysis",
        steps=steps,
        formula_used="Depends on the function family: polynomial, rational, radical, log, exponential, or trig.",
        quick_check="Compare the algebraic features with the graph. Roots should appear where the graph crosses y=0.",
        common_mistake="Do not assume every function has all real numbers as its domain. Denominators, square roots, and logs can restrict x.",
        key_features=features,
        tags=tags,
        raw=expr,
    )


def _analyze_expression(parsed: ParsedInput, tags: list[str], eli13: bool) -> SolutionResult:
    expr = sp.simplify(parsed.expression)
    features = analyze_key_features(expr)
    factored = None
    expanded = None
    try:
        factored = sp.factor(expr)
        expanded = sp.expand(expr)
    except Exception:
        pass

    steps = [
        f"I treated this as an expression: {expr}.",
        "Since there is no equals sign, there may not be a single value of x to solve for.",
        "Instead, I simplified it and looked for graph/features that help you understand it.",
    ]
    if factored is not None and factored != expr:
        steps.append(f"Factored form: {factored}.")
    if expanded is not None and expanded != expr:
        steps.append(f"Expanded form: {expanded}.")

    if eli13:
        steps = [
            "This is not asking x to equal something yet, so it is more like a math object than a question.",
            "I simplified it and checked what its graph would do.",
            "To solve it, you could set it equal to 0 or another number.",
        ]

    return SolutionResult(
        title="Expression Analysis Result",
        interpreted_as=str(expr),
        final_answer=f"Simplified: {expr}",
        method="Expression simplification and feature scan",
        steps=steps,
        formula_used="Simplification rules, factoring, and function feature analysis.",
        quick_check="Pick an x-value, evaluate the original expression and the simplified expression, and confirm they match.",
        common_mistake="An expression is not the same thing as an equation. You can simplify an expression, but you solve an equation.",
        key_features=features,
        tags=tags,
        raw=expr,
    )


def result_to_markdown(result: SolutionResult) -> str:
    """Convert a result to Markdown for saving/exporting."""
    lines = [
        f"# {result.title}",
        f"**Interpreted as:** {result.interpreted_as}",
        f"**Final answer:** {result.final_answer}",
        f"**Method:** {result.method}",
        "",
        "## Steps",
    ]
    for i, step in enumerate(result.steps, start=1):
        lines.append(f"{i}. {step}")
    if result.formula_used:
        lines += ["", f"**Formula used:** {result.formula_used}"]
    if result.quick_check:
        lines += ["", f"**Quick check:** {result.quick_check}"]
    if result.common_mistake:
        lines += ["", f"**Common mistake:** {result.common_mistake}"]
    if result.key_features:
        lines += ["", "## Key features"]
        for key, value in result.key_features.items():
            lines.append(f"- **{key.replace('_', ' ').title()}:** {value}")
    return "\n".join(lines)
