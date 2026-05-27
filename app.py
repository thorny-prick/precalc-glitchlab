"""PreCalc GlitchLab

Run with:
    streamlit run app.py
"""

from __future__ import annotations

import pandas as pd
import streamlit as st
import sympy as sp

from glitchlab.ui import inject_css, glitch_header, card, terminal, tags
from glitchlab.parser import parse_user_input
from glitchlab.solver import solve_parsed, result_to_markdown
from glitchlab.grapher import build_function_figure, transformation_family
from glitchlab.formulas import search_formulas, topics
from glitchlab.practice import generate_problem, GENERATORS
from glitchlab.storage import (
    init_db,
    save_history,
    add_note,
    favorite_formula,
    save_practice,
    fetch_table,
    mastery_summary,
)
from glitchlab.toolbox import (
    quadratic_solver,
    slope,
    distance,
    midpoint,
    compose_functions,
    inverse_function,
    solve_system,
)


st.set_page_config(
    page_title="PreCalc GlitchLab",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()
init_db()


PAGES = [
    "Dashboard",
    "Solve Lab",
    "Graph Lab",
    "Formula Vault",
    "Practice Mode",
    "Calculator Toolbox",
    "Notebook/History",
    "Settings/About",
]


with st.sidebar:
    st.markdown("## 🧪 PreCalc GlitchLab")
    page = st.radio("Navigation", PAGES, label_visibility="collapsed")
    st.divider()
    eli13 = st.toggle("Explain Like I’m 13", value=False)
    st.caption("Local-first. No paid APIs. Built for learning, not just answers.")
    with st.expander("Syntax guide", expanded=False):
        st.markdown(
            """
            - Exponents: `x^2` or `x**2`
            - Multiplication: `5x` usually works
            - Square root: `sqrt(x+4)`
            - Trig: `sin(x)`, `cos(x)`, `tan(x)`
            - Pi: `pi`
            - Natural log: `log(x)` or `ln(x)`
            - Function: `y = x^2 - 4`
            - Equation: `x^2 - 5x + 6 = 0`
            """
        )


# ----------------------------- Dashboard -----------------------------
if page == "Dashboard":
    glitch_header()
    col1, col2, col3 = st.columns(3)
    summary = mastery_summary()
    attempts = sum(v["attempts"] for v in summary.values()) if summary else 0
    correct = sum(v["correct"] for v in summary.values()) if summary else 0
    confusing = sum(v["confusing"] for v in summary.values()) if summary else 0
    col1.metric("Practice attempts", attempts)
    col2.metric("Marked correct", correct)
    col3.metric("Confusing flags", confusing)

    st.markdown("### Mission Control")
    c1, c2 = st.columns([1.3, 1])
    with c1:
        card(
            "What this app does",
            "Solve equations, graph functions, explain steps, store notes, generate practice, and keep formulas close while you grind through precalc.",
        )
        terminal([
            "booting graph lab dashboard... online",
            "formula vault indexed... ready",
            "practice generator... armed",
            "student mode... no shame, just reps",
        ])
    with c2:
        st.markdown("#### Suggested daily study mission")
        st.info("1 solve problem, 1 graph, 3 practice reps, and 1 note about what confused you.")
        st.markdown("#### Progress tags")
        tag_list = ["Graph Gremlin", "Formula Hunter", "Domain Detective"]
        if attempts >= 5:
            tag_list.append("Practice Streak x5")
        if confusing > 0:
            tag_list.append("Confusion Logged = Growth")
        tags(tag_list)

    st.markdown("### Fast launch")
    st.write("Use the sidebar to jump into Solve Lab, Graph Lab, Formula Vault, Practice Mode, or your Notebook.")


# ----------------------------- Solve Lab -----------------------------
elif page == "Solve Lab":
    glitch_header("Solve Lab", "Type a problem. Get answers, steps, graph clues, mistakes, and checks.")
    default_problem = "x^2 - 5x + 6 = 0"
    user_input = st.text_input("Enter an expression, function, or equation", value=default_problem)

    col_a, col_b, col_c = st.columns([1, 1, 1])
    solve_clicked = col_a.button("Analyze / Solve", use_container_width=True)
    save_clicked = col_b.button("Save last result to history", use_container_width=True)
    note_clicked = col_c.button("Mark as confusing", use_container_width=True)

    if "last_result_md" not in st.session_state:
        st.session_state.last_result_md = ""
        st.session_state.last_input = ""
        st.session_state.last_result_obj = None

    if solve_clicked or user_input != st.session_state.get("last_input_live", ""):
        st.session_state.last_input_live = user_input
        try:
            parsed = parse_user_input(user_input)
            result = solve_parsed(parsed, eli13=eli13)
            st.session_state.last_result_obj = result
            st.session_state.last_input = user_input
            st.session_state.last_result_md = result_to_markdown(result)

            st.success("Analysis complete.")
            st.markdown("### Interpreted input")
            st.code(f"{parsed.normalized}\nKind: {parsed.kind}")
            tags(result.tags)

            st.markdown("### Final answer")
            st.markdown(f"**{result.final_answer}**")

            with st.expander("Step-by-step explanation", expanded=True):
                for i, step in enumerate(result.steps, start=1):
                    st.markdown(f"**Step {i}.** {step}")

            col1, col2 = st.columns(2)
            with col1:
                st.markdown("#### Method / formula")
                st.write(result.method)
                if result.formula_used:
                    st.info(result.formula_used)
            with col2:
                st.markdown("#### Quick check")
                st.write(result.quick_check)
                st.warning(result.common_mistake)

            if result.key_features:
                st.markdown("### Key features")
                feature_rows = [{"Feature": k.replace("_", " ").title(), "Value": str(v)} for k, v in result.key_features.items()]
                st.dataframe(pd.DataFrame(feature_rows), use_container_width=True, hide_index=True)

            with st.expander("Local analysis log", expanded=False):
                terminal([
                    f"input normalized: {parsed.normalized}",
                    f"detected type: {parsed.kind}",
                    f"tags: {', '.join(result.tags)}",
                    "recommendation: graph it if visual meaning matters",
                ])

        except Exception as exc:
            st.error(f"I could not parse or solve that yet: {exc}")
            st.info("Try adding explicit multiplication like `5*x`, or use parentheses around tricky parts.")

    if save_clicked:
        result = st.session_state.get("last_result_obj")
        if result:
            save_history(
                st.session_state.last_input,
                result.interpreted_as,
                result.final_answer,
                result.method,
                result.tags,
                st.session_state.last_result_md,
            )
            st.success("Saved to history.")
        else:
            st.warning("Solve something first, then save it.")

    if note_clicked:
        if st.session_state.get("last_result_md"):
            add_note(
                title=f"Confusing: {st.session_state.last_input}",
                body=st.session_state.last_result_md,
                tag="confusing",
                review_later=True,
                confusing=True,
            )
            st.success("Saved as a confusing/review-later note.")
        else:
            st.warning("Solve something first, then mark it as confusing.")


# ----------------------------- Graph Lab -----------------------------
elif page == "Graph Lab":
    glitch_header("Graph Lab", "Interactive function plotting with roots, intercepts, vertices, and asymptote hints.")

    left, right = st.columns([1, 1.4])
    with left:
        st.markdown("### Functions")
        function_lines = st.text_area(
            "One function per line",
            value="y = x^2 - 4\ny = sin(x)",
            height=140,
        )
        x_min, x_max = st.slider("x-range", -50.0, 50.0, (-10.0, 10.0), step=1.0)
        auto_y = st.checkbox("Auto y-range", value=True)
        if auto_y:
            y_min, y_max = None, None
        else:
            y_min, y_max = st.slider("y-range", -100.0, 100.0, (-10.0, 10.0), step=1.0)
        show_features = st.checkbox("Show intercepts / feature hints", value=True)

        with st.expander("Transformation visualizer", expanded=False):
            parent = st.selectbox("Parent function", ["quadratic", "absolute value", "square root", "sine", "exponential", "linear"])
            a = st.slider("a: stretch / reflection", -5.0, 5.0, 1.0, step=0.5)
            h = st.slider("h: horizontal shift", -10.0, 10.0, 0.0, step=0.5)
            k = st.slider("k: vertical shift", -10.0, 10.0, 0.0, step=0.5)
            transformed = transformation_family(parent, a, h, k)
            st.code(f"y = {transformed}")
            if st.button("Use transformed function"):
                function_lines = f"y = {transformed}"

    with right:
        fig, messages = build_function_figure(
            function_lines.splitlines(),
            x_min=x_min,
            x_max=x_max,
            y_min=y_min,
            y_max=y_max,
            show_features=show_features,
        )
        st.plotly_chart(fig, use_container_width=True)
        for message in messages:
            st.caption(message)

    st.info("Graph meaning tip: roots are x-values where y=0. A y-intercept happens when x=0. Asymptotes are lines the graph approaches but usually does not touch.")


# ----------------------------- Formula Vault -----------------------------
elif page == "Formula Vault":
    glitch_header("Formula Vault", "Searchable precalc reference cards with examples and common mistakes.")
    col1, col2 = st.columns([2, 1])
    query = col1.text_input("Search formulas", placeholder="quadratic, slope, log, unit circle...")
    topic = col2.selectbox("Topic", ["All"] + topics())

    results = search_formulas(query, topic)
    st.caption(f"{len(results)} formula cards found.")

    for item in results:
        with st.container(border=True):
            st.markdown(f"### {item['name']}")
            st.markdown(f"**Topic:** {item['topic']}")
            st.code(item["formula"])
            st.write(item["meaning"])
            c1, c2 = st.columns(2)
            c1.info(f"When to use: {item['when']}")
            c2.success(f"Example: {item['example']}")
            st.warning(f"Common mistake: {item['mistake']}")
            if st.button(f"Favorite {item['name']}", key=f"fav-{item['name']}"):
                favorite_formula(item["name"], item["formula"], item["topic"])
                st.toast("Formula favorited.")


# ----------------------------- Practice Mode -----------------------------
elif page == "Practice Mode":
    glitch_header("Practice Mode", "Generate reps, reveal hints, check solutions, and track confusing topics.")
    col1, col2, col3 = st.columns([1, 1, 1])
    topic = col1.selectbox("Topic", ["Random Mix"] + list(GENERATORS.keys()))
    difficulty = col2.selectbox("Difficulty", ["Easy", "Medium", "Hard"], index=1)
    if col3.button("Generate problem", use_container_width=True) or "practice_problem" not in st.session_state:
        st.session_state.practice_problem = generate_problem(topic, difficulty)
        st.session_state.show_practice_answer = False

    problem = st.session_state.practice_problem
    st.markdown(f"### {problem.topic} · {problem.difficulty}")
    st.markdown(f"## {problem.question}")

    with st.expander("Hint"):
        st.write(problem.hint)

    user_answer = st.text_input("Your answer / attempt", placeholder="Type your answer here before revealing if you want.")
    a1, a2, a3 = st.columns(3)
    if a1.button("Reveal answer", use_container_width=True):
        st.session_state.show_practice_answer = True
    if a2.button("Mark correct", use_container_width=True):
        save_practice(problem.topic, problem.difficulty, problem.question, correct=True)
        st.success("Nice. Progress saved.")
    if a3.button("Mark confusing", use_container_width=True):
        save_practice(problem.topic, problem.difficulty, problem.question, correct=False, marked_confusing=True)
        add_note(problem.question, "\n".join(problem.steps), tag=problem.topic, review_later=True, confusing=True)
        st.warning("Saved to review later.")

    if st.session_state.get("show_practice_answer"):
        st.success(f"Answer: {problem.answer}")
        st.markdown("#### Step-by-step")
        for i, step in enumerate(problem.steps, start=1):
            st.markdown(f"**{i}.** {step}")

    st.markdown("### Mastery meter")
    summary = mastery_summary()
    if summary:
        rows = []
        for t, data in summary.items():
            attempts = data["attempts"]
            pct = int((data["correct"] / attempts) * 100) if attempts else 0
            rows.append({"Topic": t, "Attempts": attempts, "Correct": data["correct"], "Confusing": data["confusing"], "Mastery %": pct})
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
    else:
        st.caption("No practice logged yet.")


# ----------------------------- Calculator Toolbox -----------------------------
elif page == "Calculator Toolbox":
    glitch_header("Calculator Toolbox", "Small focused tools for common precalc moves.")
    tool = st.selectbox(
        "Choose a tool",
        [
            "Quadratic Solver",
            "Slope Calculator",
            "Distance Calculator",
            "Midpoint Calculator",
            "Function Composer",
            "Inverse Function Helper",
            "System Solver",
            "Trig Value Helper",
        ],
    )

    if tool == "Quadratic Solver":
        a = st.number_input("a", value=1.0)
        b = st.number_input("b", value=-5.0)
        c = st.number_input("c", value=6.0)
        if st.button("Solve quadratic"):
            try:
                result = quadratic_solver(a, b, c)
                st.write(f"Discriminant: {result['discriminant']}")
                st.write(f"Roots: {result['roots']}")
                st.write(f"Vertex: {result['vertex']}")
                st.info("Discriminant tells you root type: positive = 2 real, zero = 1 repeated, negative = complex.")
            except Exception as exc:
                st.error(exc)

    elif tool in ["Slope Calculator", "Distance Calculator", "Midpoint Calculator"]:
        x1 = st.number_input("x1", value=0.0)
        y1 = st.number_input("y1", value=0.0)
        x2 = st.number_input("x2", value=3.0)
        y2 = st.number_input("y2", value=4.0)
        if st.button("Calculate"):
            if tool == "Slope Calculator":
                st.success(f"Slope = {slope(x1, y1, x2, y2)}")
            elif tool == "Distance Calculator":
                st.success(f"Distance = {distance(x1, y1, x2, y2)}")
            else:
                st.success(f"Midpoint = {midpoint(x1, y1, x2, y2)}")

    elif tool == "Function Composer":
        f = st.text_input("f(x)", value="x^2")
        g = st.text_input("g(x)", value="x+1")
        if st.button("Find f(g(x))"):
            try:
                st.success(f"f(g(x)) = {compose_functions(f, g)}")
            except Exception as exc:
                st.error(exc)

    elif tool == "Inverse Function Helper":
        expr = st.text_input("f(x)", value="2*x + 3")
        if st.button("Find inverse"):
            try:
                inv = inverse_function(expr)
                if inv is None:
                    st.warning("Could not find an inverse automatically.")
                else:
                    st.success(f"f⁻¹(x) = {inv}")
                    st.caption("Method: replace f(x) with y, solve for x, then swap the variable name back.")
            except Exception as exc:
                st.error(exc)

    elif tool == "System Solver":
        eq1 = st.text_input("Equation 1", value="2x + y = 7")
        eq2 = st.text_input("Equation 2", value="x - y = 2")
        if st.button("Solve system"):
            try:
                st.success(solve_system(eq1, eq2))
            except Exception as exc:
                st.error(exc)

    elif tool == "Trig Value Helper":
        angle = st.selectbox("Angle", ["0", "pi/6", "pi/4", "pi/3", "pi/2", "pi", "3*pi/2", "2*pi"])
        if st.button("Show sin/cos/tan"):
            val = sp.sympify(angle)
            st.write(f"sin({angle}) = {sp.simplify(sp.sin(val))}")
            st.write(f"cos({angle}) = {sp.simplify(sp.cos(val))}")
            st.write(f"tan({angle}) = {sp.simplify(sp.tan(val))}")
            st.info("Unit circle memory: coordinate point = (cos θ, sin θ).")


# ----------------------------- Notebook / History -----------------------------
elif page == "Notebook/History":
    glitch_header("Notebook / History", "Your saved problems, notes, formulas, and review-later list.")

    tab1, tab2, tab3, tab4 = st.tabs(["History", "Notes", "Favorite Formulas", "Practice Log"])
    with tab1:
        rows = fetch_table("history", limit=100)
        if rows:
            df = pd.DataFrame(rows)
            st.dataframe(df[["created_at", "user_input", "final_answer", "method", "tags"]], use_container_width=True, hide_index=True)
            export_md = "\n\n---\n\n".join(row.get("saved_markdown") or "" for row in rows)
            st.download_button("Export history to Markdown", export_md, file_name="glitchlab_history.md")
        else:
            st.caption("No saved history yet.")

    with tab2:
        with st.form("new_note"):
            title = st.text_input("Note title")
            body = st.text_area("Note body")
            tag = st.text_input("Tag", value="general")
            review = st.checkbox("Review later")
            confusing = st.checkbox("This is confusing")
            submitted = st.form_submit_button("Save note")
            if submitted:
                if title and body:
                    add_note(title, body, tag, review, confusing)
                    st.success("Note saved.")
                else:
                    st.warning("A note needs a title and body.")
        rows = fetch_table("notes", limit=100)
        if rows:
            st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    with tab3:
        rows = fetch_table("favorite_formulas", limit=100)
        if rows:
            st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
        else:
            st.caption("No favorite formulas yet.")

    with tab4:
        rows = fetch_table("practice_progress", limit=100)
        if rows:
            st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
        else:
            st.caption("No practice logged yet.")


# ----------------------------- Settings / About -----------------------------
elif page == "Settings/About":
    glitch_header("Settings / About", "Version 1 roadmap, limitations, and design notes.")
    st.markdown("### Version")
    st.write("PreCalc GlitchLab v1.0 local MVP")

    st.markdown("### Design choices")
    st.markdown(
        """
        - **Streamlit** keeps setup easy and lets you build fast.
        - **SymPy** handles symbolic math locally/offline.
        - **Plotly** gives interactive graphs without needing a web API.
        - **SQLite** stores your history and notes in one local file.
        - **Modular files** keep the app easier to upgrade than one giant script.
        """
    )

    st.markdown("### Known limitations")
    st.markdown(
        """
        - Casual math parsing is helpful, but not magic. Some inputs need `*` or parentheses.
        - Trig equations may show principal/exact answers but not every repeated solution pattern yet.
        - Domain/range detection can fail for complicated functions.
        - Graph discontinuity detection is visual and approximate.
        - This is a tutor-style helper, not a replacement for checking your class method.
        """
    )

    st.markdown("### Next upgrade ideas")
    st.markdown(
        """
        1. Add a real command palette for formulas and tools.
        2. Add a boss-battle quiz mode with timed rounds.
        3. Build an interactive unit circle page.
        4. Add conic graphing tools.
        5. Add better step generation for completing the square.
        6. Add graph screenshot export.
        7. Add spaced repetition review for confusing notes.
        """
    )
