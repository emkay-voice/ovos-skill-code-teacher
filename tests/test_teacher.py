"""The engines, the texts and the curriculum, with teacher-core's own checks."""
import random
from pathlib import Path

import pytest

from ovos_teacher_core import curriculum
from ovos_teacher_core.testing import check_curriculum, check_dialogs, check_engine, check_locale

from ovos_skill_code_teacher import CONCEPTS, code_lines, code_svg, qr_svg
from ovos_skill_code_teacher.engines import ORDER, READ_KINDS, all_engines

ROOT = Path(__file__).resolve().parents[1]
LANGS = sorted(p.name for p in (ROOT / "locale").iterdir() if p.is_dir())
ENGINES = all_engines()
curriculum.load(str(ROOT / "curriculum"), ENGINES)   # the levels are in the YAML, as in the skill


@pytest.mark.parametrize("engine", ENGINES, ids=lambda e: e.id)
def test_engine(engine):
    assert check_engine(engine) == []


def test_texts():
    assert check_dialogs(ENGINES, str(ROOT / "locale"), LANGS) == []
    assert check_locale(str(ROOT / "locale"), LANGS) == []


def test_curriculum():
    assert check_curriculum(str(ROOT / "curriculum"), ENGINES) == []


def test_every_engine_is_taught():
    assert set(ORDER) == {e.id for e in ENGINES}


@pytest.mark.parametrize("lang", LANGS)
def test_the_same_files_in_every_language(lang):
    names = {p.name for p in (ROOT / "locale" / "en-US").iterdir()}
    assert {p.name for p in (ROOT / "locale" / lang).iterdir()} == names


@pytest.mark.parametrize("kind", sorted({k for ks in READ_KINDS.values() for k in ks}))
def test_the_code_on_the_board_says_what_the_answer_says(kind):
    """Run the very code the board shows (self.speak collects) – it must give the problem's answer."""
    engine = next(e for e in ENGINES if e.id == "read_code")
    level = next(lv for lv, kinds in READ_KINDS.items() if kind in kinds)
    for seed in range(40):
        p = engine.make({"level": level}, random.Random(seed))
        if p.drawing["code"] != kind:
            continue
        said = []

        class Me:
            def speak(self, text):
                said.append(text)
        lines = code_lines(kind, p.drawing, lambda w: w)
        exec("\n".join(lines), {"self": Me()})
        if kind in ("loop", "nested"):
            assert len(said) == p.answer
        elif kind == "list":
            assert len(said) == p.answer
        elif kind == "if":
            assert said == [p.answer]
        else:
            assert said == [str(p.answer)]


def test_every_concept_with_code_draws_it():
    for concept, (example, lesson) in CONCEPTS.items():
        assert lesson
        if example:
            kind, data = example
            lines = code_lines(kind, data, lambda w: w)
            assert lines, concept
            assert code_svg("x", lines).startswith("<svg")


def test_a_qr_code_is_drawn():
    svg = qr_svg("Countdown", "https://blocks.emkay.ai/?lang=en-us&learn=repeat")
    assert svg.startswith("<svg") and svg.count("<rect") > 50
