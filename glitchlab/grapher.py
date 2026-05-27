"""Plotly graphing helpers for PreCalc GlitchLab."""

from __future__ import annotations

from typing import Iterable

import numpy as np
import plotly.graph_objects as go
import sympy as sp

from .parser import parse_user_input, x
from .solver import analyze_key_features


def _numeric_roots(expr: sp.Expr, x_min: float, x_max: float) -> list[float]:
    roots: list[float] = []
    try:
        raw = sp.solve(sp.Eq(expr, 0), x)
        for root in raw:
            val = complex(sp.N(root))
            if abs(val.imag) < 1e-8 and x_min <= val.real <= x_max:
                roots.append(float(val.real))
    except Exception:
        pass
    return sorted(set(round(r, 8) for r in roots))


def _break_discontinuities(xs: np.ndarray, ys: np.ndarray) -> np.ndarray:
    """Replace suspicious jumps with NaN so Plotly does not connect asymptotes."""
    ys = ys.astype(float)
    invalid = ~np.isfinite(ys)
    ys[invalid] = np.nan

    finite = np.isfinite(ys)
    if finite.sum() > 3:
        jumps = np.abs(np.diff(ys))
        threshold = max(50, np.nanmedian(jumps) * 30 if np.isfinite(np.nanmedian(jumps)) else 50)
        jump_indexes = np.where(jumps > threshold)[0]
        ys[jump_indexes] = np.nan
        ys[jump_indexes + 1] = np.nan
    return ys


def build_function_figure(
    function_texts: Iterable[str],
    x_min: float = -10,
    x_max: float = 10,
    y_min: float | None = None,
    y_max: float | None = None,
    show_features: bool = True,
) -> tuple[go.Figure, list[str]]:
    """Build an interactive Plotly figure from one or more function strings."""
    fig = go.Figure()
    messages: list[str] = []
    xs = np.linspace(x_min, x_max, 1400)

    for raw_text in function_texts:
        text = raw_text.strip()
        if not text:
            continue
        try:
            parsed = parse_user_input(text)
            expr = parsed.rhs if parsed.kind == "function" and parsed.rhs is not None else parsed.expression
            expr = sp.simplify(expr)
            func = sp.lambdify(x, expr, modules=["numpy"])
            with np.errstate(all="ignore"):
                ys = np.array(func(xs), dtype=float)
            ys = _break_discontinuities(xs, ys)

            fig.add_trace(
                go.Scatter(
                    x=xs,
                    y=ys,
                    mode="lines",
                    name=f"y = {expr}",
                    hovertemplate="x=%{x:.3f}<br>y=%{y:.3f}<extra></extra>",
                )
            )

            if show_features:
                # Roots / x-intercepts
                roots = _numeric_roots(expr, x_min, x_max)
                if roots:
                    fig.add_trace(
                        go.Scatter(
                            x=roots,
                            y=[0] * len(roots),
                            mode="markers",
                            name=f"roots for {expr}",
                            marker=dict(size=9, symbol="x"),
                        )
                    )

                # y-intercept
                try:
                    y0 = float(sp.N(expr.subs(x, 0)))
                    if np.isfinite(y0) and (y_min is None or y_min <= y0) and (y_max is None or y0 <= y_max):
                        fig.add_trace(
                            go.Scatter(
                                x=[0],
                                y=[y0],
                                mode="markers",
                                name=f"y-intercept for {expr}",
                                marker=dict(size=9, symbol="circle"),
                            )
                        )
                except Exception:
                    pass

                # Vertex / asymptote hints where available.
                features = analyze_key_features(expr)
                if "vertex" in features:
                    h, k = features["vertex"]
                    try:
                        fig.add_trace(
                            go.Scatter(
                                x=[float(sp.N(h))],
                                y=[float(sp.N(k))],
                                mode="markers",
                                name=f"vertex for {expr}",
                                marker=dict(size=11, symbol="diamond"),
                            )
                        )
                    except Exception:
                        pass
                if "vertical_asymptotes" in features:
                    for asym in features["vertical_asymptotes"]:
                        try:
                            aval = float(sp.N(asym))
                            if x_min <= aval <= x_max:
                                fig.add_vline(x=aval, line_dash="dash", opacity=0.5)
                        except Exception:
                            pass
                if "horizontal_asymptote" in features:
                    try:
                        yval = float(str(features["horizontal_asymptote"].split("=")[1]).strip())
                        fig.add_hline(y=yval, line_dash="dash", opacity=0.5)
                    except Exception:
                        pass

            messages.append(f"Graphed: y = {expr}")
        except Exception as exc:
            messages.append(f"Could not graph `{text}`: {exc}")

    fig.update_layout(
        template="plotly_dark",
        height=560,
        margin=dict(l=20, r=20, t=40, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(8, 10, 24, 0.92)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        xaxis=dict(title="x", zeroline=True, showgrid=True),
        yaxis=dict(title="y", zeroline=True, showgrid=True),
    )
    fig.update_xaxes(range=[x_min, x_max])
    if y_min is not None and y_max is not None:
        fig.update_yaxes(range=[y_min, y_max])
    return fig, messages


def transformation_family(parent: str, a: float, h: float, k: float) -> str:
    """Return a transformed parent-function string."""
    inside = f"(x - ({h}))"
    if parent == "quadratic":
        return f"{a}*{inside}**2 + ({k})"
    if parent == "absolute value":
        return f"{a}*abs({inside}) + ({k})"
    if parent == "square root":
        return f"{a}*sqrt({inside}) + ({k})"
    if parent == "sine":
        return f"{a}*sin({inside}) + ({k})"
    if parent == "exponential":
        return f"{a}*2**{inside} + ({k})"
    return f"{a}*{inside} + ({k})"
