# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-code-teacher/main/icon.png' card_color='#1E2735' width='50' height='50' style='vertical-align:bottom'/> Code Teacher

> **Not reviewed by professionals** – none of the texts have been read through
> by teachers or other professionals yet. Corrections are very welcome as an issue.

A patient teacher of programming: what a program is, loops, if and else, variables, events,
functions and lists – and, from 4th grade, reading real Python on the screen. Asked "what is a
loop?", it explains with an example from the assistant's own world, and opens the matching lesson
in [Emkay Blocks](https://blocks.emkay.ai) to try it yourself. Made for [Emkay](https://emkay.ai),
works on any OpenVoiceOS.

## Examples

- "Teach me programming" – a lesson that fits the learner: I show you, we do one together, you practise
- "Let's practise loops" / "Let's practise reading code"
- "Programming quiz" – questions for several players, in turns
- "What is a loop?", "What is a variable?", "What is an algorithm?"
- "How do you make a loop in Python?" – the answer, with the code on the screen
- "How am I doing in programming?"

## How it fits together

Emkay Blocks has a Code Teacher of its own: lessons where you build a skill and Emkay checks
that it works (emkay-voice/blocks, `learn/`), and Emkay Code has the same lessons in Python.
This skill is the teacher on the assistant itself:

- **The ideas, by voice.** For the youngest, yes-or-no questions about what programming is –
  steps in order, a loop, choosing with if, a variable, an event, a bug – each with a short
  "why". From 4th grade, a few lines of Python on the screen: *how many times does Emkay say hi?*
  The tests check that the code on the board really gives the answer the teacher expects – they
  run it.
- **Answers in the pipeline.** "What is a loop?" is asked of the whole assistant (OVOS' common
  query); the teacher answers only questions about programming ("what is", "how do you make"),
  never a sentence that just has the word in it.
- **Try it.** After an answer: "Shall we try it in Emkay Blocks?" – the lesson's address and a QR
  code on the screen (`blocks.emkay.ai/?learn=<lesson>`), so a phone or tablet opens the lesson.

It is built on [ovos-teacher-core](https://github.com/emkay-voice/ovos-teacher-core), which does
the teaching: levels by grade, the lesson flow, adaptivity and review, learners and their
progress – shown, and downloadable as a PDF, in the control panel for teachers and parents.

The topics by year (`curriculum/map.yaml`) are our own reading of "teknologiforståelse" in the
Danish curricula from 2027/28: the youngest with the ideas, the middle years with variables,
functions and lists, and from 4th grade reading Python.

## A guide for teachers and parents

[The guide](https://github.com/emkay-voice/ovos-skill-code-teacher/blob/main/docs/guide/README.md) ([PDF](https://github.com/emkay-voice/ovos-skill-code-teacher/blob/main/docs/guide/emkay-code-teacher-guide.pdf)): how a lesson goes, the lessons in Emkay Blocks and Emkay Code, a lesson plan per level with discussion questions, every topic with its questions, answers and explanations, the programs on the screen, the curriculum map, a worksheet per level and the answers to "what is …?". Most of it is generated from the teacher itself (`tools/make_guide.py`).

## Safe and calm

Like every Emkay teacher, it is built on
[ovos-teacher-core](https://github.com/emkay-voice/ovos-teacher-core), and so
it has teacher-core's **safety layer**, which can't be turned off. If someone
tells something serious – someone hurts them, they are afraid at home, they
are being bullied, they want to hurt themselves – in the middle of a lesson
too, the teacher answers calmly and kindly, never asks about it and never
promises to keep it a secret, points to a grown-up they feel safe with,
gives the country's children's helpline and the emergency
number, and stops. Nothing about it is kept – not even where parents can see
the progress. The texts are not yet reviewed by people who work with
children. A grown-up who tells something gets the same answer for now; an
answer and a helpline for grown-ups is coming ([ovos-teacher-core#41](https://github.com/emkay-voice/ovos-teacher-core/issues/41)).
See [teacher-core's docs/safety.md](https://github.com/emkay-voice/ovos-teacher-core/blob/main/docs/safety.md).

A grown-up in the home can turn on **calm mode** per learner in the control panel – short
sentences, the same words each time, the plan said first, more time to answer
– and **"I need a break"** works for everyone. See
[teacher-core's docs/calm.md](https://github.com/emkay-voice/ovos-teacher-core/blob/main/docs/calm.md).

## Settings

In the control panel, under *Code teacher*: the learners and their progress (as PDF), problems per
lesson, whether to write on the screen, time to think, and whether to answer questions asked of
the assistant.

## Without the control panel

The settings are in `~/.config/mycroft/skills/ovos-skill-code-teacher.emkay-voice/settings.json`:

| Setting | Default | What it does |
|---|---|---|
| `practice_count` | `6` | Questions or problems per lesson, 3–20 |
| `explain` | `"normal"` | `"normal"`: a level the learner already knows starts with one done together. `"short"`: straight to practice |
| `answer_seconds` | `60` | How long the teacher waits for an answer before asking again, 20–300 seconds |
| `answer_questions` | `true` | Answer questions about the subject when they're asked of the assistant, before Wikipedia and others, and offer to show more |
| `show_board` | `true` | Write on the screen while the teacher talks |
| `demo_pause` | `2` | "Show me all the examples": the pause between them, in seconds |
| `learners_file` | not set | Another file for the learners and their progress than the one all the teachers share |

For example, shorter lessons, and more time to think:

```json
{
  "practice_count": 4,
  "answer_seconds": 120
}
```

OpenVoiceOS makes the file the first time the skill runs: add your lines inside its `{ }` and keep
the rest. Changes work from the next lesson; restart OpenVoiceOS after changing `learners_file`.

## Languages

All of Emkay's languages: English, Danish, German, Swedish, Norwegian, Dutch, French, Spanish, Catalan,
Galician, Basque, Italian and Portuguese (Portugal and Brazil). English and Danish are in `tools/make_locale.py`,
the others in `tools/lang/` – `python tools/make_locale.py` writes them all.

## Category
**Education**

## Tags
#education #programming #coding #python #teacher #family #emkay

## Questions and ideas

Ask, share an idea or show what you made in [Teachers](https://github.com/orgs/emkay-voice/discussions/categories/teachers) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-skill-code-teacher/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
