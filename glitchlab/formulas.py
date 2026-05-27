"""Formula Vault content.

Keep this as plain Python data so it is easy for a beginner to edit.
"""

FORMULAS = [
    {
        "topic": "Lines",
        "name": "Slope",
        "formula": "m = (y₂ - y₁) / (x₂ - x₁)",
        "meaning": "Measures how steep a line is.",
        "when": "Use when you have two points and need the line's steepness.",
        "example": "Through (1,2) and (3,6): m=(6-2)/(3-1)=2.",
        "mistake": "Do not mix the order. If you start y₂-y₁, use x₂-x₁ underneath.",
    },
    {
        "topic": "Lines",
        "name": "Slope-intercept form",
        "formula": "y = mx + b",
        "meaning": "m is slope, b is where the line crosses the y-axis.",
        "when": "Use for quick graphing of a line.",
        "example": "y=2x+3 has slope 2 and y-intercept 3.",
        "mistake": "The b value is not the x-intercept.",
    },
    {
        "topic": "Lines",
        "name": "Point-slope form",
        "formula": "y - y₁ = m(x - x₁)",
        "meaning": "Builds a line from one point and a slope.",
        "when": "Use when you know a point on the line and the slope.",
        "example": "Point (4,7), slope 3: y-7=3(x-4).",
        "mistake": "Keep the minus signs from the formula. A negative coordinate becomes plus.",
    },
    {
        "topic": "Coordinate Geometry",
        "name": "Distance formula",
        "formula": "d = √((x₂-x₁)² + (y₂-y₁)²)",
        "meaning": "Finds the distance between two points.",
        "when": "Use when a problem asks for length between coordinate points.",
        "example": "(0,0) to (3,4) gives d=5.",
        "mistake": "Do not forget the square root at the end.",
    },
    {
        "topic": "Coordinate Geometry",
        "name": "Midpoint formula",
        "formula": "M = ((x₁+x₂)/2, (y₁+y₂)/2)",
        "meaning": "Finds the point exactly halfway between two points.",
        "when": "Use for segment midpoint problems.",
        "example": "Between (2,8) and (6,10): M=(4,9).",
        "mistake": "Average x-values with x-values and y-values with y-values.",
    },
    {
        "topic": "Quadratics",
        "name": "Quadratic formula",
        "formula": "x = (-b ± √(b² - 4ac)) / (2a)",
        "meaning": "Solves any quadratic ax²+bx+c=0.",
        "when": "Use when factoring is annoying or impossible.",
        "example": "x²-5x+6=0 gives x=2 or x=3.",
        "mistake": "The entire numerator is divided by 2a, not just the square-root part.",
    },
    {
        "topic": "Quadratics",
        "name": "Vertex form",
        "formula": "y = a(x-h)² + k",
        "meaning": "Shows the vertex of a parabola at (h,k).",
        "when": "Use to graph transformations of quadratics quickly.",
        "example": "y=2(x-3)²+5 has vertex (3,5).",
        "mistake": "x-h means the graph moves right h, not left h.",
    },
    {
        "topic": "Functions",
        "name": "Function composition",
        "formula": "(f ∘ g)(x) = f(g(x))",
        "meaning": "Put one function inside another.",
        "when": "Use when a problem asks for f(g(x)) or g(f(x)).",
        "example": "If f(x)=x² and g(x)=x+1, then f(g(x))=(x+1)².",
        "mistake": "f(g(x)) and g(f(x)) are usually not the same.",
    },
    {
        "topic": "Functions",
        "name": "Inverse function idea",
        "formula": "f⁻¹(f(x)) = x",
        "meaning": "An inverse undoes the original function.",
        "when": "Use when solving for the reverse relationship.",
        "example": "f(x)=x+3 has inverse f⁻¹(x)=x-3.",
        "mistake": "f⁻¹(x) does not mean 1/f(x) in this context.",
    },
    {
        "topic": "Transformations",
        "name": "Parent function transformation",
        "formula": "y = a·f(x-h)+k",
        "meaning": "a stretches/flips, h shifts left/right, k shifts up/down.",
        "when": "Use for graph transformation problems.",
        "example": "y=-2(x-4)²+1 flips, stretches, moves right 4, up 1.",
        "mistake": "Horizontal shifts feel backwards: x-4 means right 4.",
    },
    {
        "topic": "Exponents",
        "name": "Product rule",
        "formula": "aᵐ · aⁿ = aᵐ⁺ⁿ",
        "meaning": "Same base multiplied means add exponents.",
        "when": "Use when multiplying powers with the same base.",
        "example": "x³·x⁵=x⁸.",
        "mistake": "Only add exponents when the bases match.",
    },
    {
        "topic": "Exponents",
        "name": "Power rule",
        "formula": "(aᵐ)ⁿ = aᵐⁿ",
        "meaning": "A power raised to a power multiplies exponents.",
        "when": "Use when an exponent expression is inside parentheses.",
        "example": "(x³)²=x⁶.",
        "mistake": "Do not add the exponents here; multiply them.",
    },
    {
        "topic": "Logarithms",
        "name": "Product log rule",
        "formula": "log(ab) = log(a) + log(b)",
        "meaning": "A product inside a log can split into addition.",
        "when": "Use to expand or condense logarithms.",
        "example": "log(2x)=log(2)+log(x).",
        "mistake": "log(a+b) is not log(a)+log(b).",
    },
    {
        "topic": "Logarithms",
        "name": "Power log rule",
        "formula": "log(aⁿ) = n·log(a)",
        "meaning": "An exponent inside a log can move to the front.",
        "when": "Use when solving exponential/log equations.",
        "example": "log(x³)=3log(x).",
        "mistake": "The log input must stay positive in real-number precalc.",
    },
    {
        "topic": "Trigonometry",
        "name": "SOH-CAH-TOA",
        "formula": "sinθ=opp/hyp, cosθ=adj/hyp, tanθ=opp/adj",
        "meaning": "Basic right-triangle trig ratios.",
        "when": "Use with right triangles.",
        "example": "If opposite=3 and hypotenuse=5, sinθ=3/5.",
        "mistake": "Tangent does not use the hypotenuse.",
    },
    {
        "topic": "Trigonometry",
        "name": "Pythagorean trig identity",
        "formula": "sin²θ + cos²θ = 1",
        "meaning": "Connects sine and cosine on the unit circle.",
        "when": "Use for trig simplification and identities.",
        "example": "If sinθ=3/5, then cos²θ=1-9/25=16/25.",
        "mistake": "sin²θ means (sinθ)², not sin(θ²).",
    },
    {
        "topic": "Trigonometry",
        "name": "Unit circle coordinates",
        "formula": "point = (cosθ, sinθ)",
        "meaning": "On the unit circle, x is cosine and y is sine.",
        "when": "Use for exact trig values.",
        "example": "At π/2, the point is (0,1), so cos=0 and sin=1.",
        "mistake": "Do not swap sine and cosine coordinates.",
    },
    {
        "topic": "Triangles",
        "name": "Law of sines",
        "formula": "a/sin(A) = b/sin(B) = c/sin(C)",
        "meaning": "Relates sides and opposite angles in any triangle.",
        "when": "Use for non-right triangles with angle-side pairs.",
        "example": "If A and a are known plus B, solve for b.",
        "mistake": "Use opposite side-angle pairs.",
    },
    {
        "topic": "Triangles",
        "name": "Law of cosines",
        "formula": "c² = a² + b² - 2ab cos(C)",
        "meaning": "Generalizes the Pythagorean theorem.",
        "when": "Use for SAS or SSS triangle problems.",
        "example": "Find a missing side when two sides and included angle are known.",
        "mistake": "C must be the angle across from side c.",
    },
    {
        "topic": "Sequences",
        "name": "Arithmetic sequence",
        "formula": "aₙ = a₁ + (n-1)d",
        "meaning": "Each term changes by a constant difference d.",
        "when": "Use when a pattern adds/subtracts the same amount.",
        "example": "3,7,11,... has aₙ=3+(n-1)4.",
        "mistake": "n starts at 1 in this formula, not 0.",
    },
    {
        "topic": "Sequences",
        "name": "Geometric sequence",
        "formula": "aₙ = a₁·rⁿ⁻¹",
        "meaning": "Each term multiplies by a constant ratio r.",
        "when": "Use when a pattern multiplies/divides each step.",
        "example": "2,6,18,... has aₙ=2·3ⁿ⁻¹.",
        "mistake": "Do not use the arithmetic formula for multiplicative patterns.",
    },
    {
        "topic": "Conics",
        "name": "Circle equation",
        "formula": "(x-h)² + (y-k)² = r²",
        "meaning": "Circle centered at (h,k) with radius r.",
        "when": "Use for circle graphing and conic problems.",
        "example": "(x-2)²+(y+1)²=9 has center (2,-1), radius 3.",
        "mistake": "Radius is sqrt(r²), not always the number on the right.",
    },
    {
        "topic": "Conics",
        "name": "Ellipse equation",
        "formula": "(x-h)²/a² + (y-k)²/b² = 1",
        "meaning": "Oval centered at (h,k).",
        "when": "Use when both squared terms are positive and divided by constants.",
        "example": "x²/9+y²/4=1 has semi-axes 3 and 2.",
        "mistake": "The larger denominator tells the major axis direction.",
    },
    {
        "topic": "Vectors",
        "name": "Vector magnitude",
        "formula": "|v| = √(a²+b²)",
        "meaning": "Length of vector <a,b>.",
        "when": "Use for vector length or speed magnitude.",
        "example": "|<3,4>|=5.",
        "mistake": "Magnitude is always nonnegative.",
    },
]


def topics() -> list[str]:
    return sorted({item["topic"] for item in FORMULAS})


def search_formulas(query: str = "", topic: str = "All") -> list[dict]:
    query = query.lower().strip()
    results = []
    for item in FORMULAS:
        haystack = " ".join(str(v).lower() for v in item.values())
        topic_ok = topic == "All" or item["topic"] == topic
        query_ok = not query or query in haystack
        if topic_ok and query_ok:
            results.append(item)
    return results
