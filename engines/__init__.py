"""The code teacher's engines. They know no language: ids in, ids out – the
teacher's dialogs say them, and the skill writes the code on the board.

Yes-or-no questions about what programming is (the youngest, with Emkay
Blocks in mind): steps, loops, choosing (if), variables, events, bugs,
functions and lists. From 4th grade, reading code: a few lines of Python on
the board – "how many times does Emkay say hi?"
"""
from ovos_teacher_core.engine import CHOICE, NUMBER, VOICE, Engine, Param, Problem, Step

YES, NO = "yes", "no"
#: the words a program says (word_<id> in the teacher's dialogs)
WORDS = ["hi", "beep", "woof", "hooray"]
#: names in a list – the same in every language
NAMES = ["Anna", "Bo", "Carl", "Dora", "Emil"]


class YesNoEngine(Engine):
    voice_fit = VOICE
    grade_from, grade_to = "k", "g3"
    #: id -> (right answer, in the basic set)
    BANK = {}

    params = [Param("set", "choice", "basic", choices=["basic", "more"])]
    levels = []   # curriculum/levels/<engine>.yaml

    def make(self, params, rng):
        pool = [k for k, (_, basic) in self.BANK.items() if basic or params["set"] == "more"]
        sid = rng.choice(sorted(pool))
        right = self.BANK[sid][0]
        key = f"{self.id}_{sid}"
        return Problem(question=key, data={}, answer=right, kind=CHOICE, choices=[YES, NO],
                       display="?", steps=[Step("why_" + key)])


class Steps(YesNoEngine):
    """A program is steps, done in order – exactly as written."""
    id = "steps"
    grade_from, grade_to = "k", "g2"
    BANK = {
        "program_is_steps": (YES, True),   # a program is steps for the computer
        "order_matters": (YES, True),      # the order of the steps matters
        "computer_guesses": (NO, True),    # the computer guesses what you meant when a step is wrong
        "exactly": (YES, False),           # the computer does exactly what the program says
        "blocks_are_code": (YES, False),   # blocks in Emkay Blocks are a program too
    }


class Loops(YesNoEngine):
    """A loop does the same again – instead of writing it again."""
    id = "loops"
    grade_from, grade_to = "g1", "g3"
    BANK = {
        "same_again": (YES, True),         # a loop does the same thing again and again
        "write_again": (NO, True),         # to do it five times you must write it five times
        "stops": (YES, False),             # a loop can stop after a number of times
        "forever": (NO, False),            # every loop goes on forever
    }


class Conditions(YesNoEngine):
    """If … else: the program chooses."""
    id = "conditions"
    grade_from, grade_to = "g1", "g3"
    BANK = {
        "choose": (YES, True),             # an if chooses between two ways
        "both": (NO, True),                # the program does both the if and the else
        "answer_decides": (YES, False),    # what someone answers can decide what Emkay says
    }


class Variables(YesNoEngine):
    """A variable remembers something under a name."""
    id = "variables"
    grade_from, grade_to = "g2", "g4"
    BANK = {
        "remembers": (YES, True),          # a variable remembers something for later
        "has_name": (YES, True),           # a variable has a name
        "never_changes": (NO, False),      # a variable always keeps the same value
        "counts": (YES, False),            # a variable can count points
    }


class Events(YesNoEngine):
    """Something happens, and the program starts."""
    id = "events"
    grade_from, grade_to = "g2", "g4"
    BANK = {
        "sentence_starts": (YES, True),    # a sentence someone says can start a program
        "waits": (YES, True),              # a skill waits until its sentence is said
        "time_starts": (YES, False),       # a time of day can start a program
    }


class Bugs(YesNoEngine):
    """Mistakes in programs – everybody makes them, and finds them."""
    id = "bugs"
    grade_from, grade_to = "g2", "g5"
    BANK = {
        "bug_is_mistake": (YES, True),     # a bug is a mistake in a program
        "pros_too": (YES, True),           # real programmers make bugs too
        "testing_finds": (YES, False),     # testing your program finds bugs
        "give_up": (NO, False),            # give up when there is a bug
    }


class Functions(YesNoEngine):
    """Your own block: written once, used in many places."""
    id = "functions"
    grade_from, grade_to = "g3", "g6"
    BANK = {
        "own_block": (YES, True),          # a function is a block you make yourself
        "reuse": (YES, True),              # a function can be used in many places
        "change_once": (YES, False),       # change it once, and it changes everywhere it's used
    }


class Lists(YesNoEngine):
    """A list holds many things, and a loop goes through it."""
    id = "lists"
    grade_from, grade_to = "g3", "g6"
    BANK = {
        "many_things": (YES, True),        # a list can hold many things
        "for_each": (YES, True),           # a loop can go through every thing in a list
        "only_numbers": (NO, False),       # a list can only hold numbers
    }


# ---- reading code (from 4th grade) ------------------------------------------

#: the kinds of program, by level
READ_KINDS = {"basic": ["loop", "count"], "more": ["if", "list"], "hard": ["sum", "nested"]}


class ReadCode(Engine):
    """A few lines of Python on the board: what does Emkay say?

    The skill writes the code from ``drawing`` (the kind and the problem's
    values); here only the values and the answer."""
    id = "read_code"
    voice_fit = VOICE
    grade_from, grade_to = "g4", "g10"
    params = [Param("level", "choice", "basic", choices=sorted(READ_KINDS))]
    levels = []

    def make(self, params, rng):
        kind = rng.choice(READ_KINDS[params["level"]])
        word = rng.choice(WORDS)
        if kind == "loop":
            n = rng.randint(2, 6)
            data, answer = {"word": word, "n": n}, n
        elif kind == "count":
            a, b = rng.randint(1, 9), rng.randint(1, 9)
            data, answer = {"a": a, "b": b}, a + b
        elif kind == "if":
            a, b = rng.sample(range(1, 20), 2)
            data, answer = {"a": a, "b": b}, YES if a > b else NO
        elif kind == "list":
            k = rng.randint(2, 5)
            data, answer = {"names": NAMES[:k], "k": k}, k
        elif kind == "sum":
            n = rng.randint(3, 5)
            data, answer = {"n": n}, n * (n + 1) // 2
        else:   # nested: a loop in a loop
            n, m = rng.randint(2, 3), rng.randint(2, 4)
            data, answer = {"word": word, "n": n, "m": m}, n * m
        choice = kind == "if"
        p = Problem(question=f"read_{kind}", data=data, answer=answer, kind=CHOICE if choice else NUMBER,
                    choices=[YES, NO] if choice else [], display="?",
                    drawing={"code": kind, **data},
                    steps=[Step(f"read_why_{kind}", {k: v for k, v in data.items() if k != "names"})])
        if kind == "loop":
            p.add_mistake(data["n"] + 1, "read_one_more")
        if kind == "nested":
            p.add_mistake(data["n"] + data["m"], "read_added")
        return p


#: the topics, in the order they are taught
ORDER = ["steps", "loops", "conditions", "variables", "events", "bugs", "functions", "lists", "read_code"]


def all_engines():
    return [Steps(), Loops(), Conditions(), Variables(), Events(), Bugs(), Functions(), Lists(), ReadCode()]
