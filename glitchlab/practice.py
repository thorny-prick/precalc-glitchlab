"""Practice problem generator for PreCalc GlitchLab."""

from __future__ import annotations

import random
from dataclasses import dataclass

import sympy as sp

x = sp.symbols("x")


@dataclass
class PracticeProblem:
    topic: str
    difficulty: str
    question: str
    answer: str
    hint: str
    steps: list[str]


def linear_equation(difficulty: str) -> PracticeProblem:
    a = random.choice([2, 3, 4, 5, 6, -2, -3, -4])
    b = random.randint(-12, 12)
    sol = random.randint(-8, 8)
    c = a * sol + b
    question = f"Solve: {a}x + ({b}) = {c}"
    return PracticeProblem(
        "Linear Equations",
        difficulty,
        question,
        f"x = {sol}",
        "Undo addition/subtraction first, then divide by the coefficient of x.",
        [
            f"Start with {a}x + ({b}) = {c}.",
            f"Subtract {b} from both sides: {a}x = {c - b}.",
            f"Divide both sides by {a}: x = {sol}.",
        ],
    )


def quadratic_factoring(difficulty: str) -> PracticeProblem:
    r1 = random.randint(-8, 8)
    r2 = random.randint(-8, 8)
    while r2 == r1:
        r2 = random.randint(-8, 8)
    expr = sp.expand((x - r1) * (x - r2))
    question = f"Solve by factoring: {expr} = 0"
    return PracticeProblem(
        "Quadratics",
        difficulty,
        question,
        f"x = {r1} or x = {r2}",
        "Find two numbers that multiply to c and add to b.",
        [
            f"Factor the quadratic: {expr} = (x - ({r1}))(x - ({r2})).",
            "Use the zero product property: if two factors multiply to 0, one factor must be 0.",
            f"x - ({r1}) = 0 gives x = {r1}; x - ({r2}) = 0 gives x = {r2}.",
        ],
    )


def domain_rational(difficulty: str) -> PracticeProblem:
    bad = random.randint(-6, 6)
    expr = f"(x + {random.randint(1, 5)}) / (x - ({bad}))"
    return PracticeProblem(
        "Domain and Range",
        difficulty,
        f"Find the domain restriction for: {expr}",
        f"x ≠ {bad}",
        "A rational function cannot have 0 in the denominator.",
        [
            f"Look at the denominator: x - ({bad}).",
            f"Set it equal to zero: x - ({bad}) = 0.",
            f"That gives x = {bad}, so exclude it from the domain.",
        ],
    )


def transformations(difficulty: str) -> PracticeProblem:
    h = random.randint(-5, 5)
    k = random.randint(-5, 5)
    a = random.choice([1, 2, -1, -2])
    return PracticeProblem(
        "Function Transformations",
        difficulty,
        f"Describe the transformations of y = {a}(x - ({h}))² + ({k}).",
        f"Vertical stretch/reflection by a={a}; shift right {h}; shift up {k}; vertex ({h}, {k}).",
        "Use y=a(x-h)²+k. The vertex is (h,k).",
        [
            "Compare the function to vertex form: y=a(x-h)²+k.",
            f"a={a}, so it may stretch and reflect if negative.",
            f"h={h}, so the graph shifts horizontally to x={h}.",
            f"k={k}, so the graph shifts vertically to y={k}.",
        ],
    )


def logarithms(difficulty: str) -> PracticeProblem:
    base = random.choice([2, 3, 5])
    exponent = random.randint(2, 5)
    value = base**exponent
    return PracticeProblem(
        "Logs and Exponentials",
        difficulty,
        f"Rewrite and solve: log base {base} of {value} = x",
        f"x = {exponent}",
        "A logarithm asks: what exponent gives this value?",
        [
            f"log base {base} of {value} = x means {base}^x = {value}.",
            f"Since {base}^{exponent} = {value}, x = {exponent}.",
        ],
    )


def trig_basics(difficulty: str) -> PracticeProblem:
    angle, sin_val, cos_val = random.choice([
        ("0", "0", "1"),
        ("π/6", "1/2", "√3/2"),
        ("π/4", "√2/2", "√2/2"),
        ("π/3", "√3/2", "1/2"),
        ("π/2", "1", "0"),
    ])
    ask = random.choice(["sin", "cos"])
    answer = sin_val if ask == "sin" else cos_val
    return PracticeProblem(
        "Trig Basics",
        difficulty,
        f"Find the exact value: {ask}({angle})",
        answer,
        "Use the unit circle special angles.",
        [
            "Remember: unit circle point = (cos θ, sin θ).",
            f"At θ = {angle}, sin θ = {sin_val} and cos θ = {cos_val}.",
            f"So {ask}({angle}) = {answer}.",
        ],
    )


def systems(difficulty: str) -> PracticeProblem:
    solx = random.randint(-5, 5)
    soly = random.randint(-5, 5)
    a, b, c, d = random.choice([(1, 1, 2, -1), (2, 1, 1, -1), (3, -1, 1, 2)])
    e = a * solx + b * soly
    f = c * solx + d * soly
    return PracticeProblem(
        "Systems",
        difficulty,
        f"Solve the system: {a}x + {b}y = {e}; {c}x + {d}y = {f}",
        f"x = {solx}, y = {soly}",
        "Use substitution or elimination. Try eliminating one variable first.",
        [
            "Line up the equations and choose a variable to eliminate.",
            "After one variable is eliminated, solve for the other variable.",
            f"The solution point is ({solx}, {soly}).",
        ],
    )


GENERATORS = {
    "Linear Equations": linear_equation,
    "Quadratics": quadratic_factoring,
    "Domain and Range": domain_rational,
    "Function Transformations": transformations,
    "Logs and Exponentials": logarithms,
    "Trig Basics": trig_basics,
    "Systems": systems,
}


def generate_problem(topic: str, difficulty: str = "Medium") -> PracticeProblem:
    if topic == "Random Mix":
        topic = random.choice(list(GENERATORS.keys()))
    return GENERATORS[topic](difficulty)
