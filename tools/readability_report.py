#!/usr/bin/env python3
"""Readability report for a Markdown or LaTeX manuscript (prose only).

Usage:
    python tools/readability_report.py paper/manuscript.tex
    python tools/readability_report.py manuscript.md --section "3."
    python tools/readability_report.py paper/manuscript.tex --labels "posterior,hazard,OOD"

Reports per section: words, mean and longest sentence, share of sentences over
35 words, numbers per 100 words, technical labels per 100 words and bracketed
pairs of numbers such as [0.2, 0.4]. Figures, tables, captions, displayed
equations, citations and list markers are skipped. An inline formula counts as
one word, and files loaded with \\input are not followed. The last lines name
the sections that exceed the limits of the writing skill (Section 8).
"""
import argparse, re, statistics

# The paper's own terms, as regular expressions. Edit the list or pass --labels.
LABELS = []

MAX_MEAN_SENTENCE = 20  # words, in any section
MAX_SENTENCE = 40       # words
MAX_NUMBERS = 5         # per 100 words, in any section

INTERVAL = r"\[\s*[-+−–]?\d[\d.]*%?\s*,\s*[-+−–]?\d[\d.]*%?\s*\]"
FLOATS = "figure|wrapfigure|table|tabular|algorithm|proof"
DISPLAYED = "equation|align|gather|multline|eqnarray"


def markdown_parts(text):
    """Text blocks with the number (or first word) of their top-level section."""
    body = text.split("## 1. Introduction", 1)[-1]
    body = re.split(r"\n## Acknowledg|\n---\n", body)[0]
    sec = "Introduction"
    for blk in body.split("\n\n"):
        b = blk.strip()
        if not b:
            continue
        if b.startswith("#"):
            sec = b.lstrip("# ").splitlines()[0]
            continue
        if b.startswith(("|", "**Figure", "**Table", "$$")):
            continue
        b = re.sub(r"\[@[^\]]+\]", "", b)
        yield sec, b, re.sub(r"^\s*(\d+\.|-)\s+", "", re.sub(r"\$[^$]*\$", "X", b), flags=re.M)


def in_braces(text, start):
    """The text between the brace at `start` and its partner."""
    depth, i = 0, start
    while i < len(text):
        if text[i] == "\\":
            i += 2
            continue
        depth += (text[i] == "{") - (text[i] == "}")
        if depth == 0:
            return text[start + 1:i]
        i += 1
    return text[start + 1:]


def formula(match):
    """An inline formula as one word that keeps the numbers a reader sees."""
    s = re.sub(r"[_^](\{[^{}]*\}|\\?\w)", "", match[1])
    s = re.sub(r"\\[a-zA-Z]+|[\\{}]", " ", s)
    pair = re.search(INTERVAL, s)
    return pair[0] if pair else "|".join(re.findall(r"[-+]?\s?\d[\d.]*%?", s)).replace(" ", "") or "X"


def latex_to_prose(t):
    t = re.sub(rf"\\begin\{{({FLOATS})(\*?)\}}.*?\\end\{{\1\2\}}", " ", t, flags=re.S)
    t = re.sub(rf"\\begin\{{({DISPLAYED})(\*?)\}}.*?\\end\{{\1\2\}}|\\\[.*?\\\]|\$\$.*?\$\$", "\n\n", t, flags=re.S)
    t = re.sub(r"[~ ]?\\[a-zA-Z]*cite[a-zA-Z]*\*?(\[[^\]]*\])*\{[^}]*\}", "", t)
    t = re.sub(r"\\(label|includegraphics|url|vspace|hspace)\*?(\[[^\]]*\])?\{[^}]*\}", "", t)
    t = re.sub(r"((Figs?|Eqs?|Secs?|Tabs?)\.|Figures?|Tables?|Sections?|Appendix|Equations?|Algorithms?)[~ ]?"
               r"\\[a-zA-Z]*ref\{[^}]*\}[a-z]?|\\[a-zA-Z]*ref\{[^}]*\}", "REF", t)
    t = t.replace("{,}", "").replace("\\,", " ").replace("\\%", "%").replace("~", " ")
    t = re.sub(r"\$([^$]*)\$", formula, t)
    for _ in range(3):
        t = re.sub(r"\\(text[a-z]*|emph|underline)\{([^{}]*)\}", r"\2", t)
    t = re.sub(r"\\(begin|end)\{[^}]*\}(\[[^\]]*\])?", "\n\n", t)
    t = re.sub(r"\\item\b(\[[^\]]*\])?", "\n\n", t)
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?", " ", t)
    return re.sub(r"[ \t]+", " ", t.replace("{", "").replace("}", ""))


def latex_parts(text):
    """Text blocks with the title of their section or subsection."""
    text = re.sub(r"(?<!\\)%.*", "", text.replace("\r\n", "\n"))
    abstract = re.search(r"\\abstract\s*\{", text)
    environment = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", text, re.S)
    parts = []
    if abstract:
        parts.append(("Abstract", in_braces(text, abstract.end() - 1)))
    elif environment:
        parts.append(("Abstract", environment[1]))
    heads = list(re.finditer(r"\\(?:sub)*section\*?\s*(?:\[[^\]]*\])?\{", text))
    end = re.search(r"\\(backmatter|appendix\b|begin\{appendices\}|bibliography\{|begin\{thebibliography\}|printbibliography|end\{document\})", text)
    end = end.start() if end else len(text)
    heads = [h for h in heads if h.start() < end]
    for head, following in zip(heads, heads[1:] + [None]):
        title = in_braces(text, head.end() - 1)
        start = head.end() + len(title) + 1
        parts.append((title, text[start:following.start() if following else end]))
    for title, body in parts:
        for block in latex_to_prose(body).split("\n\n"):
            if block.strip():
                yield latex_to_prose(title).strip(), block, block


def sentences(b):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z(])", b.strip())
    return [p for p in parts if len(p.split()) > 2]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("manuscript")
    parser.add_argument("--section", help="report only the sections whose title starts with this text")
    parser.add_argument("--labels", help="the paper's own technical terms, separated by commas")
    args = parser.parse_args()
    labels = LABELS
    if args.labels:
        labels = [rf"(?i)\b{re.escape(term.strip())}\b" for term in args.labels.split(",") if term.strip()]
    latex = args.manuscript.lower().endswith(".tex")
    with open(args.manuscript, encoding="utf-8") as handle:
        text = handle.read()
    rows = {}
    for sec, shown, prose in (latex_parts if latex else markdown_parts)(text):
        if args.section and not sec.startswith(args.section):
            continue
        key = sec if latex else sec.split(" ")[0].rstrip(".").split(".")[0]
        r = rows.setdefault(key, {"w": 0, "L": [], "n": 0, "lab": 0, "int": 0})
        r["L"] += [len(s.split()) for s in sentences(prose)]
        r["w"] += len(shown.split())
        r["n"] += len(re.findall(r"(?<![\w.])\d[\d,]*\.?\d*(?![A-Za-z\d])", shown))
        r["lab"] += sum(len(re.findall(p, shown)) for p in labels)
        r["int"] += len(re.findall(INTERVAL, shown.replace("$", "")))
    rows = {k: r for k, r in rows.items() if r["L"]}
    if not rows:
        raise SystemExit("no prose found")

    def line(name, w, L, n, lab, pairs):
        return (f"{name[:44]:44s} {w:6d} {statistics.mean(L):7.1f} {max(L):6d} {sum(x > 35 for x in L) / len(L):6.0%} "
                f"{100 * n / w:9.1f} {100 * lab / w:12.1f} {pairs:6d}")

    print(f"{'Section':44s} {'words':>6s} {'meanSL':>7s} {'maxSL':>6s} {'>35w':>6s} {'num/100w':>9s} {'labels/100w':>12s} {'pairs':>6s}")
    for k, r in rows.items():
        print(line(k, r["w"], r["L"], r["n"], r["lab"], r["int"]))
    total = [sum(r[key] for r in rows.values()) for key in ("w", "n", "lab", "int")]
    print(line("ALL", total[0], [x for r in rows.values() for x in r["L"]], *total[1:]))

    found = []
    for k, r in rows.items():
        mean, numbers = statistics.mean(r["L"]), 100 * r["n"] / r["w"]
        if mean > MAX_MEAN_SENTENCE:
            found.append(f"{k}: {mean:.1f} words per sentence (limit {MAX_MEAN_SENTENCE})")
        if max(r["L"]) > MAX_SENTENCE:
            found.append(f"{k}: a sentence of {max(r['L'])} words (limit {MAX_SENTENCE})")
        if numbers > MAX_NUMBERS:
            found.append(f"{k}: {numbers:.1f} numbers per 100 words (limit {MAX_NUMBERS})")
        if r["int"]:
            found.append(f"{k}: {r['int']} bracketed pairs of numbers (limit 0)")
    print("\nOver the limits:" if found else "\nWithin the limits. Now let someone retell the argument.")
    for item in found:
        print(" -", item)


if __name__ == "__main__":
    main()
