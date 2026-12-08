"""Write the teacher's guide – docs/guide/ – from the teacher itself.

    python tools/make_guide.py            # the Markdown
    python tools/make_guide.py --pdf      # and the PDF (needs Chrome or Chromium, and pip install markdown)

Every topic with its questions, the right answer and the "why" the teacher
says, the code on the board, the worksheets, the curriculum map and the
answers to "what is …?" are taken from the engines, the curriculum and the
English dialogs, so the guide says what the teacher really does. The chapters
told in words – what it is, how a lesson goes, Emkay Blocks and Emkay Code,
lesson plans, privacy – are the hand-written files in docs/guide/ (00-…, 01-…);
this script leaves those alone and writes the rest. CHROME=<path> picks the
browser for the PDF.
"""
import argparse
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
from os.path import dirname, join

ROOT = dirname(dirname(os.path.abspath(__file__)))
GUIDE = join(ROOT, "docs", "guide")
LANG = "en-US"
sys.path.insert(0, dirname(ROOT))

from ovos_teacher_core import curriculum as cur                 # noqa: E402
from ovos_teacher_core.speech import Renderer                   # noqa: E402

import ovos_skill_code_teacher as skill                         # noqa: E402
from ovos_skill_code_teacher.engines import ORDER, YesNoEngine, all_engines  # noqa: E402

LOCALE = join(ROOT, "locale")
ENGINES = all_engines()
BY_ID = {e.id: e for e in ENGINES}
CURRICULUM = cur.load(join(ROOT, "curriculum"), ENGINES)
_SHIM = skill.CodeTeacherSkill.__new__(skill.CodeTeacherSkill)
_SHIM._renderers = {}
WORDS = Renderer(LANG, [LOCALE], say_value=lambda v, f, lang: skill.CodeTeacherSkill.say_value(_SHIM, v, f, lang),
                 rng=random.Random(1))
GRADES = Renderer(LANG, [join(dirname(cur.__file__), "locale")])
#: the levels of this guide: the ideas, then variables, functions and lists, then reading Python
LEVELS = {1: "The ideas (about 6–9)", 2: "Remembering and reusing (about 8–12)", 3: "Reading Python (about 10–16)"}


def line(key, data=None):
    return WORDS.line(key, data or {})


def has(key):
    return WORDS.has(key)


def word(wid):
    return skill.CodeTeacherSkill.word(_SHIM, wid, LANG)


def grade(g):
    return GRADES.line(f"grade_{g}") if GRADES.has(f"grade_{g}") else g


def age_band(e):
    return f"{grade(e.grade_from)} to {grade(e.grade_to)}" if e.grade_from != e.grade_to else grade(e.grade_from)


def level_of(e):
    """1 to 3: where the topic sits in the plan, by the grade it starts in."""
    idx = {"k": 0, "g1": 1, "g2": 2, "g3": 3, "g4": 4}
    start = idx.get(e.grade_from, 9)
    return 1 if start < 2 else 2 if start < 4 else 3


def cap(s):
    return s[:1].upper() + s[1:]


def answer_word(a):
    return cap(skill.CodeTeacherSkill.say_value(_SHIM, a, "answer", LANG) or str(a))


def title_of(eid):
    return cap(line(f"topic_{eid}")) if has(f"topic_{eid}") else eid.replace("_", " ")


def phrase(eid):
    """What a child says to start the topic: the first line of topic_<id>.voc."""
    path = join(LOCALE, LANG, f"topic_{eid}.voc")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            first = next((x.strip() for x in f if x.strip() and not x.startswith("#")), "")
        if first:
            return first
    return eid.replace("_", " ")


def statements(e):
    """[(question, answer, why, basic)] of a yes-or-no topic."""
    out = []
    for sid, (right, basic) in sorted(e.BANK.items(), key=lambda kv: (not kv[1][1], kv[0])):
        key = f"{e.id}_{sid}"
        out.append((line(f"q_{key}"), answer_word(right), line(f"step_why_{key}"), basic))
    return out


def code_block(kind, data):
    return ["```python", *skill.code_lines(kind, data, word), "```"]


def read_examples(e):
    """One problem of each kind of program, by level: the code, the question, the answer and the why."""
    out = []
    for lv in e.levels:
        seen = set()
        for seed in range(200):
            p = e.generate(lv.id, seed)
            kind = p.drawing["code"]
            if kind in seen:
                continue
            seen.add(kind)
            said = [line("step_" + s.key, s.data) for s in p.steps if has("step_" + s.key)]
            out.append((lv, kind, p, said))
            if len(seen) == 2:
                break
    return out


def write_svg(name, svg):
    os.makedirs(join(GUIDE, "images"), exist_ok=True)
    with open(join(GUIDE, "images", name), "w", encoding="utf-8") as f:
        f.write(svg)


def topic_page(e, number):
    md = [f"# {number}. {title_of(e.id)}", "",
          f"*Level {level_of(e)} · {age_band(e)} · say \"let's practise {phrase(e.id)}\"*", ""]
    if has(f"intro_{e.id}"):
        md += [f"> {line(f'intro_{e.id}')}", ""]
    if e.levels:
        md += ["**Levels:** " + ", ".join(f"*{lv.id}* from {grade(lv.grade)}" for lv in e.levels), ""]
    if isinstance(e, YesNoEngine):
        md += ["## The questions", "",
               "The child answers yes or no; then the teacher explains – the *why* is the lesson. "
               "The first questions (●) come at the first level, all of them at the next.", "",
               "| | Question | Answer | What the teacher says then |", "|---|---|---|---|"]
        for q, a, why, basic in statements(e):
            md.append(f"| {'●' if basic else ''} | {q} | **{a}** | {why} |")
        md.append("")
    else:
        md += ["## The programs", "",
               "A few lines of Python on the screen, and one question: what does Emkay say? The numbers and "
               "words change every time; here is one of each kind, as the teacher says it. On the screen it "
               "looks like this:", "", "![The code on the board](../images/read-loop.svg)", ""]
        for lv, kind, p, said in read_examples(e):
            md += [f"### {cap(lv.id)} – from {grade(lv.grade)}", "", *code_block(kind, p.drawing), "",
                   f"> **Teacher:** {line(f'q_{p.question}', p.data)}  ",
                   f"> **Right answer:** {answer_word(p.answer)}  ",
                   f"> **Then:** {' '.join(said)}", ""]
        mistakes = [k for k in ("mistake_read_one_more", "mistake_read_added") if has(k)]
        if mistakes:
            md += ["**Known mistakes** – when the child gives one of these answers, the teacher says:", ""]
            md += [f"- {line(k)}" for k in mistakes]
            md.append("")
    return "\n".join(md)


def topics_index(pages):
    md = ["# The topics", "",
          "Every topic, in the order the teacher takes them. Each page has what the child says to start, the "
          "questions with their answers and what the teacher explains after each – the material for a lesson "
          "or a worksheet.", "", "| | Topic | Level | For |", "|---|---|---|---|"]
    for e, fname, n in pages:
        md.append(f"| {n} | [{title_of(e.id)}](topics/{fname}) | {level_of(e)} | {age_band(e)} |")
    md.append("")
    return "\n".join(md)


def curriculum_page():
    md = ["# The curriculum map", "",
          "What the teacher works towards, grade by grade – our own reading of *teknologiforståelse* in the "
          "Danish curricula from 2027/28. A *practise* goal is reached by the topics listed; a *practical* goal "
          "is something to do in Emkay Blocks or Emkay Code.", ""]
    for g in ["k", "g1", "g2", "g3", "g4", "g5", "g6", "g7", "g8", "g9", "g10"]:
        goals = CURRICULUM.goals.get(g) or []
        if not goals:
            continue
        md += [f"## {cap(grade(g))}", "", "| Goal | How |", "|---|---|"]
        for goal in goals:
            name = line(f"goal_{goal.id}") if has(f"goal_{goal.id}") else goal.id
            if goal.activity:
                how = "Practical: " + line(goal.activity)
            else:
                how = ", ".join(f"{title_of(p.split('/')[0])} (*{p.split('/')[1]}*)" for p in goal.practise)
            md.append(f"| {name} | {how} |")
        md.append("")
    return "\n".join(md)


def worksheets_page():
    """One sheet per level: yes or no – and why? Reading code: what does Emkay say? The key at the end."""
    md = ["# Worksheets", "",
          "One sheet per level, made from the teacher's own questions. Levels 1 and 2: yes or no – and why? "
          "Level 3: read the program and write what Emkay says. The answers and the teacher's explanations "
          "are at the end of the chapter.", ""]
    keys = []
    for level in (1, 2):
        engs = [e for e in ENGINES if isinstance(e, YesNoEngine) and level_of(e) == level]
        md += [f"## Level {level}: {LEVELS[level]}", "", "*Name: ______________________*", ""]
        rows, n = [], 0
        for e in engs:
            for q, a, why, basic in statements(e):
                if basic:
                    n += 1
                    md.append(f"{n}. {q}  \n   ☐ Yes ☐ No  Why? ________________________________________")
                    rows.append((n, a, why))
        md.append("")
        keys.append((level, rows))
    md += [f"## Level 3: {LEVELS[3]}", "", "*Name: ______________________*", ""]
    rows = []
    for n, (lv, kind, p, said) in enumerate(read_examples(BY_ID["read_code"]), 1):
        md += [f"**{n}.** {line(f'q_{p.question}', p.data)}", "", *code_block(kind, p.drawing), "",
               "Emkay says: ________________________________", ""]
        rows.append((n, answer_word(p.answer), " ".join(said)))
    keys.append((3, rows))
    md += ["## The answers", ""]
    for level, rows in keys:
        md += [f"### Level {level}", ""]
        md += [f"{n}. **{a}** – {why}" for n, a, why in rows]
        md.append("")
    return "\n".join(md)


def words_page():
    """The answers to "what is …?" and "how do you … in Python?", with the code on the screen and the lesson."""
    md = ["# The words explained", "",
          "Asked of the whole assistant – \"what is a loop?\", \"how do you make a loop in Python?\" – the "
          "teacher answers with a short explanation and, where there is one, the code on the screen. Then it "
          "offers the matching lesson in Emkay Blocks and shows its QR code. These are its answers.", ""]
    for concept, (example, lesson) in skill.CONCEPTS.items():
        name = line(f"name_concept_{concept}")
        md += [f"## {name}", "", f"**What is …?** {line(f'what_{concept}')}", ""]
        if example and has(f"how_{concept}"):
            kind, data = example
            md += [f"**How do you … in Python?** {line(f'how_{concept}')}", "", *code_block(kind, data), ""]
            write_svg(f"concept-{concept}.svg", skill.code_svg(name, skill.code_lines(kind, data, word)))
        md += [f"**Try it:** the lesson *{line(f'lesson_{lesson}')}* in Emkay Blocks – "
               f"[blocks.emkay.ai/?learn={lesson}](https://blocks.emkay.ai/?learn={lesson})", ""]
    md += ["## On the screen", "",
           "The code while the answer is said, and the lesson's QR code after \"yes\" to *shall we try it?*:", "",
           "![A loop on the screen](images/concept-loop.svg)", "",
           "![The QR code to the lesson](images/qr-repeat.svg)", ""]
    write_svg("qr-repeat.svg", skill.qr_svg(line("lesson_repeat"), "https://blocks.emkay.ai/?lang=en-us&learn=repeat",
                                            line("blocks_shown", {"lesson": line("lesson_repeat")})))
    return "\n".join(md)


def write(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.rstrip() + "\n")


def build_markdown():
    shutil.rmtree(join(GUIDE, "topics"), ignore_errors=True)
    shutil.rmtree(join(GUIDE, "images"), ignore_errors=True)
    os.makedirs(join(GUIDE, "topics"), exist_ok=True)
    pages = []
    for n, eid in enumerate(ORDER, 1):
        e = BY_ID[eid]
        fname = f"{n:02d}-{eid.replace('_', '-')}.md"
        write(join(GUIDE, "topics", fname), topic_page(e, n))
        pages.append((e, fname, n))
    write_svg("read-loop.svg", skill.code_svg(line("board_read"), skill.code_lines("loop", {"word": "hi", "n": 3}, word)))
    write(join(GUIDE, "10-topics.md"), topics_index(pages))
    write(join(GUIDE, "11-curriculum-map.md"), curriculum_page())
    write(join(GUIDE, "12-worksheets.md"), worksheets_page())
    write(join(GUIDE, "13-words-explained.md"), words_page())
    return pages


CSS = """
@page { size: A4; margin: 18mm 16mm 20mm 16mm; }
body { font-family: "DejaVu Sans", "Helvetica Neue", Arial, sans-serif; font-size: 10.5pt; line-height: 1.5; color: #1b2430; }
h1 { font-size: 22pt; color: #0b5c8f; page-break-before: always; margin-top: 0; }
h1.title, h1:first-of-type { page-break-before: avoid; }
h1.title { font-size: 30pt; margin-top: 50mm; }
h2 { font-size: 14pt; color: #0b5c8f; margin-top: 18pt; }
h3 { font-size: 11.5pt; color: #0b5c8f; }
table { border-collapse: collapse; width: 100%; font-size: 9pt; margin: 6pt 0 12pt; }
th, td { border: 1px solid #d5dbe3; padding: 4pt 6pt; vertical-align: top; text-align: left; }
th { background: #eef3f8; }
blockquote { margin: 6pt 0; padding: 2pt 10pt; border-left: 3px solid #22a7f0; background: #f5f9fc; }
blockquote p { margin: 2pt 0; }
h2, h3 { page-break-after: avoid; }
blockquote, tr, li, pre { page-break-inside: avoid; }
code { background: #eef3f8; padding: 0 3pt; border-radius: 3px; }
pre { background: #1e2735; color: #eef3f8; padding: 8pt 10pt; border-radius: 6px; font-size: 9.5pt; }
pre code { background: none; color: inherit; padding: 0; }
img { max-width: 70%; display: block; margin: 8pt auto; }
"""


def build_pdf(pages):
    import markdown
    chrome = os.environ.get("CHROME") or next(
        (shutil.which(c) for c in ("google-chrome", "chromium", "chromium-browser", "chrome") if shutil.which(c)), None)
    if not chrome:
        sys.exit("The PDF needs Chrome or Chromium (or CHROME=<path>).")
    order = sorted(f for f in os.listdir(GUIDE) if re.match(r"\d\d-.*\.md$", f))
    parts = []
    for f in order:
        parts.append(join(GUIDE, f))
        if f == "10-topics.md":
            parts += [join(GUIDE, "topics", fname) for _, fname, _ in pages]
    body = []
    for path in parts:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        text = re.sub(r"\]\((topics/)?[^)]+\.md\)", "]()", text)
        text = text.replace("](../images/", "](images/").replace(" {.title}", "")
        body.append(markdown.markdown(text, extensions=["tables", "fenced_code"]))
    html = ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>Emkay's Code Teacher – a guide for teachers "
            f"and parents</title><style>{CSS}</style></head><body>" + "\n".join(body) + "</body></html>")
    html = html.replace("<h1>Emkay's Code Teacher</h1>", "<h1 class='title'>Emkay's Code Teacher</h1>", 1)
    tmp = tempfile.mkdtemp()
    page = join(GUIDE, ".guide.html")   # next to images/, so they load
    with open(page, "w", encoding="utf-8") as fh:
        fh.write(html)
    out = join(GUIDE, "emkay-code-teacher-guide.pdf")
    try:
        subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={tmp}/profile", f"--print-to-pdf={out}", "file://" + page], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        os.remove(page)
        shutil.rmtree(tmp, ignore_errors=True)
    print("wrote", out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--pdf", action="store_true", help="also write the PDF (needs Chrome or Chromium, and markdown)")
    args = ap.parse_args()
    pages = build_markdown()
    print("wrote", GUIDE)
    if args.pdf:
        build_pdf(pages)
