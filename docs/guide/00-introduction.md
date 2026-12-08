# Emkay's Code Teacher {.title}

*A guide for teachers, pedagogues and parents – what it does, how it teaches, and how to use it in class.*

Emkay is a voice assistant with a face – built on OpenVoiceOS, the open-source voice platform – that runs in a web browser on a tablet, a phone or a computer. Its Code Teacher teaches programming, and does it in a way a book can't: **the child programs the assistant that teaches them**, and hears the result at once. A skill the child builds is a real skill – Emkay answers with it.

The Code Teacher has three parts that work together:

- **The teacher on Emkay** (this skill): by voice, the ideas of programming for the youngest – steps, loops, choosing, variables, events, bugs, functions and lists – and, from 4th grade, reading real Python on the screen. It also answers "what is a loop?" or "how do you make a loop in Python?" when anyone asks the assistant.
- **Emkay Blocks** (blocks.emkay.ai): lessons where the child builds a skill with blocks – *"when someone says roll my die, Emkay should say a number from 1 to 6"* – and Emkay tries it and says what went wrong.
- **Emkay Code** (code.emkay.ai): the same lessons in Python, and a Python course of its own – functions, test sentences, tests and dictionaries.

Most of this guide – every topic, its questions, the right answers, what the teacher explains, the programs on the screen, the worksheets, the curriculum map and the teacher's answers to "what is …?" – is **generated from the teacher itself** by `tools/make_guide.py`. When the teacher changes, the guide is made again. What you read is what it does.

## What it is

- **From kindergarten to adults.** Level 1 (about 6–9) is the ideas, by voice and in Emkay Blocks. Level 2 (about 8–12) is remembering and reusing: variables, events, functions and lists. Level 3 (about 10–16) is reading Python, and Emkay Code. Teenagers and adults can go straight to Emkay Code's Python course.
- **Questions with a why.** For the ideas, the teacher asks short yes-or-no questions – and after each one explains *why*. The why is the lesson; the yes or no is the hook.
- **Real code, checked.** From 4th grade the teacher writes a few lines of Python on the screen and asks what Emkay says. Its tests run that code, so the answer the teacher expects is the answer Python gives.
- **Build it, and Emkay checks it.** In Emkay Blocks and Emkay Code, Emkay says the sentences to the child's skill itself and listens to the answer. The feedback says what happened ("when I said *roll my die*, you said *You rolled 7.* – can a die roll that?"), not the solution. Each lesson has three hints, from a nudge to almost the answer.
- **In 14 languages**: English and Danish written by hand, the others translated and open to correction. The Python a child gets in Emkay Code is in their language too – the variables and the sentences, not the Python words.
- **On the device.** Progress is kept on the device – in the teacher, and in the browser for Emkay Blocks – and nothing is sent anywhere.

## What it is not

- It is **not a replacement for a teacher.** It is a patient helper, and a way to show programming on something children already talk to.
- It is **not a full computer science course.** It covers the ideas of programming in the Danish *teknologiforståelse* and the first steps in Python; algorithms, data and networks are for other material (and Emkay's AI Teacher).
- It is **new** (alpha). Every lesson and every question is checked by automated tests in all 14 languages, but it has not been tried in a classroom study yet. We would be glad of teachers who try it and tell us what is wrong.

## How this guide is built

1. *How a lesson goes* – with the teacher on Emkay.
2. *Emkay Blocks and Emkay Code* – the lessons where children build, and how Emkay checks them.
3. *Lesson plans* – one per level, with discussion questions.
4. *The topics* – one page each, with every question, the answer and the teacher's explanation, and the programs on the screen.
5. *The curriculum map*, grade by grade.
6. *Worksheets*, one per level, with the key.
7. *The words explained* – the teacher's answers to "what is …?" and "how do you … in Python?".
8. *Privacy, languages, and how to try it.*
