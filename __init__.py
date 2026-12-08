"""Code Teacher: what programming is – steps, loops, choosing, variables,
events, functions and lists – and, from 4th grade, reading real Python.

Built on ovos-teacher-core, which does the teaching – the lesson (I show you,
we do one together, you practise), quick practice, the quiz, levels, reviews
and learners. This skill brings the subject: the engines, the words, the code
on the board, and two things of its own:

* **Answers in the pipeline** ("what is a loop?", "how do you make a loop in
  Python?"), asked of the whole assistant through OVOS' common query: a short
  explanation with an example from Emkay's world, and for "how" the code on
  the screen.
* **Try it yourself**: after an answer, "shall we try it in Emkay Blocks?" –
  the matching lesson in Emkay Blocks' Code Teacher, as a link and a QR code
  on the screen (blocks.emkay.ai/?learn=<lesson>).
"""
from html import escape
from os.path import dirname, join

from ovos_teacher_core import board as _board
from ovos_teacher_core.skill import TeacherSkill
from ovos_teacher_core.speech import Renderer
from ovos_utils import classproperty
from ovos_utils.process_utils import RuntimeRequirements

from .engines import NAMES, NO, YES, all_engines

#: Emkay Blocks, where a lesson is tried (?learn=<lesson id> opens it)
BLOCKS = "https://blocks.emkay.ai/"
#: the words the teacher explains: concept -> (an example on the board, the lesson in Emkay Blocks)
CONCEPTS = {
    "loop": (("loop", {"word": "hi", "n": 3}), "repeat"),
    "condition": (("if", {"a": 7, "b": 3}), "ifelse"),
    "variable": (("count", {"a": 2, "b": 3}), "remember"),
    "list": (("list", {"names": NAMES[:3], "k": 3}), "lists"),
    "function": (("function", {"word": "hi"}), "myblock"),
    "event": (("event", {"word": "hi"}), "everyday"),
    "random": (("random", {}), "dice"),
    "bug": (None, "say"),
    "program": (None, "say"),
    "algorithm": (None, "say"),
    "python": (("loop", {"word": "hi", "n": 3}), "say"),
}
#: Python's own words, coloured on the board
KEYWORDS = ("for", "in", "if", "else", "def", "import", "return")


def code_lines(kind: str, data: dict, word) -> list:
    """The program on the board, line by line. ``word(id)`` says a word in the
    learner's language (the strings in the code are in it; Python is not)."""
    w = word(data.get("word", "hi"))
    if kind == "loop":
        return [f"for i in range({data['n']}):", f'    self.speak("{w}")']
    if kind == "count":
        return [f"x = {data['a']}", f"x = x + {data['b']}", "self.speak(str(x))"]
    if kind == "if":
        return [f"a = {data['a']}", f"b = {data['b']}", "if a > b:", f'    self.speak("{word(YES)}")',
                "else:", f'    self.speak("{word(NO)}")']
    if kind == "list":
        names = ", ".join(f'"{n}"' for n in data["names"])
        return [f"names = [{names}]", "for name in names:", "    self.speak(name)"]
    if kind == "sum":
        return ["total = 0", f"for i in range(1, {data['n'] + 1}):", "    total = total + i", "self.speak(str(total))"]
    if kind == "nested":
        return [f"for i in range({data['n']}):", f"    for j in range({data['m']}):", f'        self.speak("{w}")']
    if kind == "function":
        return ["def greet(self):", f'    self.speak("{w}")', "", "greet(self)", "greet(self)"]
    if kind == "event":
        return ['@intent_handler("hello.intent")', "def handle_hello(self, message):", f'    self.speak("{w}")']
    if kind == "random":
        return ["import random", "", "self.speak(str(random.randint(1, 6)))"]
    return []


def code_svg(title: str, lines: list, said: str = "", width: int = 960, height: int = 600) -> str:
    """Code on the board: the topic at the top, the program in a box, what is said under it."""
    pad, size = 40, 34
    font = 'font-family="DejaVu Sans, Arial, sans-serif"'
    mono = 'font-family="DejaVu Sans Mono, Consolas, monospace"'
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">',
           f'<rect width="{width}" height="{height}" fill="{_board.BACKGROUND}"/>',
           f'<rect x="16" y="16" width="{width - 32}" height="{height - 32}" rx="28" fill="{_board.CARD}" '
           f'stroke="{_board.LINE}" stroke-width="3"/>']
    y = pad + 48
    if title:
        out.append(f'<text x="{width / 2}" y="{y}" {font} font-size="44" font-weight="bold" fill="{_board.TEXT}" '
                   f'text-anchor="middle">{escape(title)}</text>')
        y += 26
    longest = max([len(line) for line in lines] + [1])
    csize = min(size, int((width - 2 * pad - 60) / (longest * 0.61)))
    box_h = int(len(lines) * csize * 1.4 + 36)
    out.append(f'<rect x="{pad}" y="{y}" width="{width - 2 * pad}" height="{box_h}" rx="18" '
               f'fill="{_board.BACKGROUND}" stroke="{_board.LINE}" stroke-width="2"/>')
    cy = y + 18
    for line in lines:
        cy += int(csize * 1.4)
        out.append(f'<text x="{pad + 28}" y="{cy - 8}" {mono} font-size="{csize}" xml:space="preserve">'
                   + "".join(_coloured(line)) + "</text>")
    if said:
        y += box_h + 52
        out.append(f'<text x="{pad + 20}" y="{y}" {font} font-size="30" font-weight="bold" '
                   f'fill="{_board.ACCENT}">{escape(said[:58])}</text>')
    out.append("</svg>")
    return "".join(out)


def _coloured(line: str):
    """A line of Python as tspans: keywords, strings and the rest."""
    import re
    for part in re.split(r'("[^"]*"|\b(?:' + "|".join(KEYWORDS) + r')\b)', line):
        if not part:
            continue
        colour = (_board.AMBER if part.startswith('"') else
                  _board.ACCENT if part in KEYWORDS else _board.TEXT)
        yield f'<tspan fill="{colour}">{escape(part)}</tspan>'


def qr_svg(title: str, url: str, said: str = "", width: int = 960, height: int = 600) -> str:
    """A QR code to the lesson, and its address, on the board."""
    import segno
    matrix = [list(row) for row in segno.make(url, error="m").matrix]
    n = len(matrix)
    side = 380
    cell = side / (n + 8)
    x0, y0 = 70, (height - side) / 2 + 20
    font = 'font-family="DejaVu Sans, Arial, sans-serif"'
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">',
           f'<rect width="{width}" height="{height}" fill="{_board.BACKGROUND}"/>',
           f'<rect x="16" y="16" width="{width - 32}" height="{height - 32}" rx="28" fill="{_board.CARD}" '
           f'stroke="{_board.LINE}" stroke-width="3"/>',
           f'<rect x="{x0}" y="{y0}" width="{side}" height="{side}" rx="18" fill="#ffffff"/>']
    for r, row in enumerate(matrix):
        for c, dark in enumerate(row):
            if dark:
                out.append(f'<rect x="{x0 + (c + 4) * cell:.2f}" y="{y0 + (r + 4) * cell:.2f}" '
                           f'width="{cell + 0.3:.2f}" height="{cell + 0.3:.2f}" fill="#000"/>')
    tx = x0 + side + 50
    out.append(f'<text x="{tx}" y="{y0 + 60}" {font} font-size="40" font-weight="bold" '
               f'fill="{_board.TEXT}">{escape(title)}</text>')
    short = url.replace("https://", "")
    out.append(f'<text x="{tx}" y="{y0 + 120}" {font} font-size="24" fill="{_board.ACCENT}">'
               f'{escape(short[:30])}</text>')
    if len(short) > 30:
        out.append(f'<text x="{tx}" y="{y0 + 154}" {font} font-size="24" fill="{_board.ACCENT}">'
                   f'{escape(short[30:60])}</text>')
    if said:
        y = y0 + 230
        from textwrap import wrap
        for part in wrap(said, 24)[:4]:
            out.append(f'<text x="{tx}" y="{y}" {font} font-size="28" fill="{_board.DIM}">{escape(part)}</text>')
            y += 40
    out.append("</svg>")
    return "".join(out)


class CodeTeacherSkill(TeacherSkill):
    teacher_id = "code"

    @classproperty
    def runtime_requirements(self):
        # everything happens on the device: no network needed at any time
        return RuntimeRequirements(
            internet_before_load=False, network_before_load=False,
            requires_internet=False, requires_network=False,
            no_internet_fallback=True, no_network_fallback=True)

    @property
    def curriculum_dir(self):
        return join(dirname(__file__), "curriculum")

    @property
    def locale_root(self):
        return join(dirname(__file__), "locale")

    def make_engines(self):
        return all_engines()

    # ---- how values are said ---------------------------------------------------
    def _words(self, lang) -> Renderer:
        if not hasattr(self, "_renderers"):
            self._renderers = {}
        if lang not in self._renderers:
            self._renderers[lang] = Renderer(lang, [self.locale_root])
        return self._renderers[lang]

    def word(self, wid, lang=None) -> str:
        """A word a program says (hi, beep …), or yes/no – in the learner's language."""
        words = self._words(lang or self.lang)
        for key in (f"word_{wid}", f"name_answer_{wid}"):
            if words.has(key):
                return words.line(key)
        return str(wid)

    def say_value(self, value, field, lang):
        if field == "word" and isinstance(value, str):
            return self.word(value, lang)
        if field == "answer" and value in (YES, NO):
            return self.word(value, lang)
        if field == "names" and isinstance(value, list):
            return self._words(lang).join(value)
        return None

    def parse_answer(self, utterance, problem, lang):
        """Yes and no (also "true", "right"); numbers as teacher-core hears them."""
        if problem is None or problem.kind != "choice":
            return super().parse_answer(utterance, problem, lang)
        said = f" {(utterance or '').lower().strip(' .!?')} "
        found = []
        for choice in problem.choices or []:
            for phrase in self.voc_list(f"choice_{choice}") or []:
                at = said.rfind(f" {phrase.lower()} ")
                if at >= 0:
                    found.append((at, choice))
        return max(found)[1] if found else None

    # ---- the board: code, and the way to Emkay Blocks -------------------------
    def draw_board(self, board):
        drawing = board.get("drawing") or {}
        said = board.get("current") or ((board.get("lines") or [""])[-1])
        if drawing.get("qr"):
            return qr_svg(drawing.get("title", ""), drawing["qr"], said)
        if drawing.get("code"):
            lines = code_lines(drawing["code"], drawing, lambda w: self.word(w))
            title = drawing.get("title") or self._teacher().renderer.line("board_read")
            return code_svg(title, lines, said)
        return super().draw_board(board)

    # ---- questions asked of the whole assistant (common query) ---------------
    def _has(self, utterance: str, voc: str) -> bool:
        said = f" {(utterance or '').lower().strip(' .!?')} "
        return any(f" {p.lower()} " in said for p in self.voc_list(voc) or [])

    def concept_of(self, utterance: str):
        """The programming word a question is about – "what is a loop?" – or None.
        Only a question about it counts ("what is", "how do you make"), never a
        sentence that just has the word in it."""
        if not (self._has(utterance, "question_what") or self._has(utterance, "question_how")):
            return None
        for concept in CONCEPTS:
            if self._has(utterance, f"concept_{concept}"):
                return concept
        return None

    def answer_question(self, utterance):
        concept = self.concept_of(utterance)
        if not concept:
            return None
        example, lesson = CONCEPTS[concept]
        r = self._teacher().renderer
        how = self._has(utterance, "question_how") and example is not None
        answer = r.line(f"how_{concept}" if how and r.has(f"how_{concept}") else f"what_{concept}")
        out = {"answer": answer, "conf": 0.9, "concept": concept, "lesson": lesson,
               "offer": "offer_blocks", "offer_data": {"lesson": r.line(f"lesson_{lesson}")}}
        if example:
            kind, data = example
            out["code"] = {"code": kind, **data, "title": r.line(f"name_concept_{concept}")}
        return out

    def handle_question_action(self, message):
        # the example on the board while the answer is said
        data = message.data.get("callback_data") or {}
        if message.data.get("skill_id") == self.skill_id and data.get("code"):
            self.show_board({"title": "", "lines": [data.get("answer", "")], "drawing": data["code"]})
        super().handle_question_action(message)

    def lesson_url(self, lesson: str, lang=None) -> str:
        return f"{BLOCKS}?lang={(lang or self.lang).lower()}&learn={lesson}"

    def after_answer(self, data):
        """Yes to "shall we try it in Emkay Blocks?": the lesson's address and a
        QR code on the screen, and how to get there by saying it."""
        lesson = data.get("lesson")
        if not lesson:
            return super().after_answer(data)
        r = self._teacher().renderer
        name = r.line(f"lesson_{lesson}")
        line = r.line("blocks_shown", {"lesson": name})
        self.show_board({"title": "", "lines": [line],
                         "drawing": {"qr": self.lesson_url(lesson), "title": name}})
        self.say(line)
