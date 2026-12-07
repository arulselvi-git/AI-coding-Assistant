from datetime import datetime
import textwrap


PAGE_WIDTH = 612
PAGE_HEIGHT = 792
MARGIN = 48
BOTTOM_MARGIN = 48


def create_code_report_pdf(
    prompt,
    language,
    difficulty,
    prompt_analysis,
    code_payload,
    explanation_payload,
):
    """Builds a complete CodePilot report PDF as bytes."""
    builder = _SimplePdf("CodePilot AI Report")
    report = _build_report_model(
        prompt=prompt,
        language=language,
        difficulty=difficulty,
        prompt_analysis=prompt_analysis or {},
        code_payload=code_payload or {},
        explanation_payload=explanation_payload or {},
    )

    builder.heading("CodePilot AI Code Report", level=1)
    builder.paragraph(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    builder.paragraph(f"Language: {report['language']} | Difficulty: {report['difficulty']}")

    builder.heading("Original Request", level=2)
    builder.paragraph(report["prompt"])

    builder.heading("Prompt Understanding", level=2)
    for label, value in report["prompt_summary"]:
        builder.key_value(label, value)

    builder.heading("Generated Code", level=2)
    builder.code(report["generated_code"])

    builder.heading("Optimized Code", level=2)
    if report["optimization_note"]:
        builder.paragraph(report["optimization_note"])
    builder.code(report["optimized_code"])

    builder.heading("Explanation", level=2)
    builder.paragraph(report["algorithm_overview"])
    for line in report["line_by_line_explanation"]:
        builder.bullet(line)

    builder.heading("Test Cases", level=2)
    for case in report["test_cases"]:
        builder.bullet(_format_test_case(case))

    builder.heading("Edge Cases", level=2)
    for edge_case in report["edge_cases"]:
        builder.bullet(edge_case)

    builder.heading("Complexity", level=2)
    builder.key_value("Time Complexity", report["time_complexity"])
    builder.paragraph(report["time_complexity_explanation"])
    builder.key_value("Space Complexity", report["space_complexity"])
    builder.paragraph(report["space_complexity_explanation"])

    builder.heading("Dry Run", level=2)
    for step in report["dry_run_steps"]:
        builder.bullet(_format_dry_run_step(step))

    builder.heading("Documentation", level=2)
    builder.paragraph(report["documentation"])

    builder.heading("Sample I/O", level=2)
    builder.key_value("Sample Input", report["sample_input"])
    builder.key_value("Sample Output", report["sample_output"])

    return builder.render()


def _build_report_model(
    prompt,
    language,
    difficulty,
    prompt_analysis,
    code_payload,
    explanation_payload,
):
    generated_code = _safe_text(code_payload.get("generated_code", "Code unavailable."))
    optimized_code = _safe_text(code_payload.get("optimized_code") or generated_code)
    optimization_note = ""
    if optimized_code == generated_code:
        optimization_note = (
            "The generated solution is already presented as the optimized implementation."
        )

    sample_input = _safe_text(code_payload.get("sample_input", "N/A"))
    sample_output = _safe_text(code_payload.get("sample_output", "N/A"))

    return {
        "prompt": _safe_text(prompt or "N/A"),
        "language": _safe_text(language or prompt_analysis.get("language", "N/A")),
        "difficulty": _safe_text(difficulty or prompt_analysis.get("difficulty", "N/A")),
        "prompt_summary": [
            ("Intent", prompt_analysis.get("intent", "Generate Code")),
            ("Topic", prompt_analysis.get("topic", "General Algorithm")),
            ("Next Agent", prompt_analysis.get("next_agent", "Code Generation Agent")),
        ],
        "generated_code": generated_code,
        "optimized_code": optimized_code,
        "optimization_note": optimization_note,
        "algorithm_overview": _safe_text(
            explanation_payload.get(
                "algorithm_overview",
                "Detailed explanation was not provided by the explanation agent.",
            )
        ),
        "line_by_line_explanation": _as_text_list(
            explanation_payload.get("line_by_line_explanation", [])
        ),
        "test_cases": _ensure_test_cases(
            code_payload.get("test_cases"),
            sample_input,
            sample_output,
        ),
        "edge_cases": _ensure_edge_cases(code_payload.get("edge_cases")),
        "time_complexity": _safe_text(code_payload.get("time_complexity", "N/A")),
        "space_complexity": _safe_text(code_payload.get("space_complexity", "N/A")),
        "time_complexity_explanation": _safe_text(
            explanation_payload.get("time_complexity_explanation", "N/A")
        ),
        "space_complexity_explanation": _safe_text(
            explanation_payload.get("space_complexity_explanation", "N/A")
        ),
        "dry_run_steps": _as_list(explanation_payload.get("dry_run_steps", [])),
        "documentation": _safe_text(
            code_payload.get("documentation")
            or "Use the generated solution as the main implementation. Validate inputs before calling the entry point, run the listed test cases, and review the edge cases before production use."
        ),
        "sample_input": sample_input,
        "sample_output": sample_output,
    }


def _ensure_test_cases(test_cases, sample_input, sample_output):
    cases = _as_list(test_cases)
    if cases:
        return cases
    return [
        {
            "name": "Sample case",
            "input": sample_input,
            "expected_output": sample_output,
            "purpose": "Confirms the normal happy-path behavior.",
        },
        {
            "name": "Empty or minimum input",
            "input": "Empty collection, zero, or minimum allowed value",
            "expected_output": "Graceful empty/default response",
            "purpose": "Validates boundary handling.",
        },
        {
            "name": "Large input",
            "input": "High-volume valid input",
            "expected_output": "Correct output within expected complexity limits",
            "purpose": "Checks performance and scalability.",
        },
        {
            "name": "Invalid input",
            "input": "Null, negative, malformed, or unsupported values",
            "expected_output": "Clear validation behavior without crashes",
            "purpose": "Confirms defensive programming behavior.",
        },
    ]


def _ensure_edge_cases(edge_cases):
    values = _as_text_list(edge_cases)
    if values:
        return values
    return [
        "Empty input or zero-length collections.",
        "Single item input.",
        "Negative, null, or malformed values where the language allows them.",
        "Duplicate values or repeated records.",
        "Large input sizes near memory or runtime limits.",
    ]


def _format_test_case(case):
    if isinstance(case, dict):
        name = _safe_text(case.get("name", "Test case"))
        input_value = _safe_text(case.get("input", "N/A"))
        expected = _safe_text(case.get("expected_output", case.get("expected", "N/A")))
        purpose = _safe_text(case.get("purpose", ""))
        suffix = f" - {purpose}" if purpose else ""
        return f"{name}: input={input_value}; expected={expected}{suffix}"
    return _safe_text(case)


def _format_dry_run_step(step):
    if isinstance(step, dict):
        number = _safe_text(step.get("step", ""))
        action = _safe_text(step.get("action", ""))
        state = _safe_text(step.get("state", ""))
        prefix = f"Step {number}: " if number else ""
        return f"{prefix}{action} | State: {state}"
    return _safe_text(step)


def _as_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def _as_text_list(value):
    return [_safe_text(item) for item in _as_list(value) if _safe_text(item)]


def _safe_text(value):
    text = str(value if value is not None else "")
    replacements = {
        "\u2013": "-",
        "\u2014": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2022": "-",
        "\u00a0": " ",
    }
    for source, target in replacements.items():
        text = text.replace(source, target)
    return "".join(ch if ch in "\n\t" or ord(ch) >= 32 else " " for ch in text)


class _SimplePdf:
    def __init__(self, title):
        self.title = title
        self.pages = []
        self.current_ops = []
        self.y = PAGE_HEIGHT - MARGIN
        self._new_page()

    def heading(self, text, level=2):
        size = 18 if level == 1 else 14
        self._blank(4 if level == 1 else 8)
        self._wrapped(text, font="F2", size=size, width=78)
        self._blank(4)

    def paragraph(self, text):
        for block in _safe_text(text).splitlines() or [""]:
            if not block.strip():
                self._blank(6)
                continue
            self._wrapped(block, font="F1", size=10.5, width=92)
        self._blank(4)

    def bullet(self, text):
        self._wrapped(f"- {_safe_text(text)}", font="F1", size=10, width=88, indent=10)

    def key_value(self, label, value):
        self._wrapped(f"{_safe_text(label)}: {_safe_text(value)}", font="F1", size=10, width=90)

    def code(self, code_text):
        self._blank(2)
        for line in _safe_text(code_text).expandtabs(4).splitlines() or [""]:
            wrapped = _wrap_code_line(line, width=86)
            for code_line in wrapped:
                self._line(code_line, font="F3", size=8.5, indent=10)
        self._blank(6)

    def render(self):
        for page_number, page_ops in enumerate(self.pages, start=1):
            footer = (
                f"BT /F1 8 Tf {MARGIN:.2f} 28.00 Td "
                f"({_escape_pdf_text(self.title)} - Page {page_number}) Tj ET"
            )
            page_ops.append(footer)
        return _render_pdf(self.pages)

    def _new_page(self):
        self.current_ops = []
        self.pages.append(self.current_ops)
        self.y = PAGE_HEIGHT - MARGIN

    def _blank(self, points):
        self.y -= points
        if self.y < BOTTOM_MARGIN:
            self._new_page()

    def _wrapped(self, text, font, size, width, indent=0):
        wrapped = textwrap.wrap(
            _safe_text(text),
            width=width,
            break_long_words=True,
            break_on_hyphens=False,
        ) or [""]
        for line in wrapped:
            self._line(line, font=font, size=size, indent=indent)

    def _line(self, text, font, size, indent=0):
        leading = size * 1.35
        if self.y - leading < BOTTOM_MARGIN:
            self._new_page()
        x = MARGIN + indent
        self.current_ops.append(
            f"BT /{font} {size:.2f} Tf {x:.2f} {self.y:.2f} Td ({_escape_pdf_text(text)}) Tj ET"
        )
        self.y -= leading


def _wrap_code_line(line, width):
    if not line:
        return [""]

    indent_length = len(line) - len(line.lstrip(" "))
    subsequent_indent = " " * min(indent_length, 16) + "  "
    wrapped = textwrap.wrap(
        line,
        width=width,
        subsequent_indent=subsequent_indent,
        break_long_words=True,
        break_on_hyphens=False,
        replace_whitespace=False,
        drop_whitespace=False,
    )
    return wrapped or [line]


def _escape_pdf_text(text):
    encoded = _safe_text(text).encode("cp1252", errors="replace").decode("cp1252")
    return encoded.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def _render_pdf(pages):
    objects = {
        1: b"<< /Type /Catalog /Pages 2 0 R >>",
        3: b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
        4: b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>",
        5: b"<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>",
    }

    page_object_ids = []
    next_object_id = 6
    for page_ops in pages:
        content = ("q\n" + "\n".join(page_ops) + "\nQ").encode("cp1252", errors="replace")
        content_id = next_object_id
        page_id = next_object_id + 1
        next_object_id += 2
        objects[content_id] = (
            b"<< /Length "
            + str(len(content)).encode("ascii")
            + b" >>\nstream\n"
            + content
            + b"\nendstream"
        )
        objects[page_id] = (
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
            b"/Resources << /Font << /F1 3 0 R /F2 4 0 R /F3 5 0 R >> >> "
            + b"/Contents "
            + str(content_id).encode("ascii")
            + b" 0 R >>"
        )
        page_object_ids.append(page_id)

    kids = b" ".join(f"{page_id} 0 R".encode("ascii") for page_id in page_object_ids)
    objects[2] = (
        b"<< /Type /Pages /Kids ["
        + kids
        + b"] /Count "
        + str(len(page_object_ids)).encode("ascii")
        + b" >>"
    )

    pdf = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = {0: 0}
    for object_id in sorted(objects):
        offsets[object_id] = len(pdf)
        pdf.extend(f"{object_id} 0 obj\n".encode("ascii"))
        pdf.extend(objects[object_id])
        pdf.extend(b"\nendobj\n")

    xref_start = len(pdf)
    max_object_id = max(objects)
    pdf.extend(f"xref\n0 {max_object_id + 1}\n".encode("ascii"))
    pdf.extend(b"0000000000 65535 f \n")
    for object_id in range(1, max_object_id + 1):
        pdf.extend(f"{offsets[object_id]:010d} 00000 n \n".encode("ascii"))
    pdf.extend(
        b"trailer\n<< /Size "
        + str(max_object_id + 1).encode("ascii")
        + b" /Root 1 0 R >>\nstartxref\n"
        + str(xref_start).encode("ascii")
        + b"\n%%EOF\n"
    )
    return bytes(pdf)
