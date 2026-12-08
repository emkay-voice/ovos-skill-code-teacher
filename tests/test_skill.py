"""The skill on a fake bus: a lesson, and answers asked of the whole assistant."""
import pytest
from ovos_bus_client.message import Message
from ovos_utils.fakebus import FakeBus

from ovos_skill_code_teacher import CodeTeacherSkill


@pytest.fixture
def skill(tmp_path):
    CodeTeacherSkill.__del__ = lambda self: None
    bus = FakeBus()
    s = CodeTeacherSkill(bus=bus, skill_id="ovos-skill-code-teacher.test")
    s.settings["learners_file"] = str(tmp_path / "learners.json")
    s.initialize()
    s.said, s.answers, s.boards = [], [], []
    s.speak = lambda text, *a, **k: s.said.append(text)
    s.say = lambda text, *a, **k: s.said.append(text)

    def get_response(dialog=None, *a, **k):
        s.said.append(dialog)
        return s.answers.pop(0) if s.answers else None
    s.get_response = get_response
    s.ask_yesno = lambda prompt, *a, **k: (s.said.append(prompt), s.answers.pop(0) if s.answers else None)[1]
    s.wait_for_answer = lambda: s.answers.pop(0) if s.answers else None
    s.show_board = lambda board: s.boards.append(board)
    yield s
    s.shutdown()


def lang(monkeypatch, value):
    monkeypatch.setattr(CodeTeacherSkill, "lang", property(lambda self: value))


def text(skill):
    return " ".join(t for t in skill.said if isinstance(t, str))


def test_what_is_a_loop(skill, monkeypatch):
    lang(monkeypatch, "en-US")
    qa = skill.quick_answer("what is a loop")
    assert qa and "again" in qa["answer"] and qa["lesson"] == "repeat"


def test_a_word_alone_is_not_a_question(skill, monkeypatch):
    lang(monkeypatch, "en-US")
    assert skill.quick_answer("play some music with a loop pedal") is None
    assert skill.quick_answer("what is the weather") is None


def test_how_in_python_shows_the_code_and_offers_blocks(skill, monkeypatch):
    lang(monkeypatch, "da-DK")
    qa = skill.quick_answer("hvordan laver man en løkke i python")
    assert qa and "range" in qa["answer"] and qa["code"]["code"] == "loop"
    skill.answers = ["yes"]
    skill.handle_question_action(Message("question:action", {"skill_id": skill.skill_id,
                                                              "callback_data": {**qa, "kind": "own"}}))
    assert skill.boards[0]["drawing"]["code"] == "loop"           # the code while it's said
    assert "Nedtælling" in text(skill)                            # the offer names the lesson
    assert "learn=repeat" in skill.boards[-1]["drawing"]["qr"]     # and the way there


def test_a_danish_lesson(skill, monkeypatch):
    lang(monkeypatch, "da-DK")
    skill.answers = ["jeg hedder Ida", "hun er syv år"] + ["ja"] * 12
    skill.handle_lesson(Message("x", {}))
    t = text(skill)
    assert "Ida" in t
    assert any(skill.progress.tried(skill.progress.learner(), "code", e) > 0 for e in skill.engines)
