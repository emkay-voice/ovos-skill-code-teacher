# Emkay Blocks and Emkay Code

The teacher on Emkay explains the ideas. Children *learn* to program by building – and in Emkay Blocks and Emkay Code every lesson is something to build, which Emkay then tries.

## A lesson in Emkay Blocks

Open [blocks.emkay.ai](https://blocks.emkay.ai) and press **Learn to code**, or scan the QR code the teacher shows ([blocks.emkay.ai/?learn=repeat](https://blocks.emkay.ai/?learn=repeat) opens a lesson directly).

1. **The task.** Emkay says it and shows it: *"Make a real die: when someone says roll my die, Emkay should say a number from 1 to 6 – and not the same every time."*
2. **The blocks.** The toolbox has only the blocks the lesson needs, so it doesn't get overwhelming. Some lessons start empty, some with something to fix.
3. **Check my solution.** Emkay says the sentences to the child's skill itself and listens. It asks several times when the answer should be random, has a conversation when the skill should ask something, and moves the clock for *every day at* and *on a date*. It also looks at the blocks: is there a *repeat*? A variable?
4. **Feedback.** What happened, not the solution: *"When I said “roll my die”, you said “You rolled 7.” Can a die roll that?"* Known mistakes get their own message: *"You have a say for each name. Put the names in a list instead – then you write say only once."*
5. **Hints.** Three of them, from a small nudge to almost the answer – and *Show me how*, where Emkay builds it block by block.

## The lessons

| | Lesson | What it teaches |
|---|---|---|
| 1 | Say something | A skill listens for a sentence and answers. |
| 2 | Roll a die | *say one of* picks at random – so Emkay doesn't answer the same every time. |
| 3 | Ask and remember | A variable remembers something, so Emkay can use it later. |
| 4 | Guess my colour | *if … else* chooses between two ways. |
| 5 | A quiz with points | A variable can count points – one more for each right answer. |
| 6 | Countdown | *repeat* does the same thing several times. |
| 7 | The seven times table | A loop and a variable that counts – and Emkay works out the whole table. |
| 8 | Who lives here? | A list holds many things – and *for each item* does something with each of them. |
| 9 | Good morning every day | *Every day at* does something by itself. |
| 10 | Egg timer | *In … minutes* does something later. |
| 11 | Merry Christmas | *On a date* does something one day a year. |
| 12 | Your own block | A block you make yourself does the same in many places. |
| 13 | Questions and pizza | Answering questions together with Emkay's other answers, and catching what nobody understood. |

**Two projects** come after them, where the child decides what Emkay says and Emkay only checks what the task asks for:

- **My morning** – "start my morning": at least three things, and not the same five mornings in a row.
- **My own quiz** – "start my big quiz": three questions of your own, points, and the score at the end. Emkay tries it by answering *don't know* three times – that must give 0 points.

## My progress

**📊 My progress** in Emkay Blocks shows each lesson with the date it was passed, the tries and the hints used – to print or save as a PDF for a parent or teacher. It is kept only in the browser.

## The same in Python: Emkay Code

[Emkay Code](https://code.emkay.ai) is a code editor for Emkay skills, in the browser. Say **Learn to code…** in it, and the same lessons come back in Python: *"let's do the same in code."*

- **Read** – the lesson opens as the skill the blocks make, in Python, and the child finds their blocks in it.
- **Change** – fix a dialog, add a sentence to an intent.
- **Write** – the handler, the loop, the if.

The Python is in the child's language: a German child's *Guess my colour* says `if self.antwort == 'blau':`. Python's own words stay English, like in every program.

Four lessons are only in Emkay Code, for about 12 and up:

| Lesson | What it teaches |
|---|---|
| A function that gives a number | A function works something out and gives it back with *return*. |
| Your own test sentences | *Golden utterances*: sentences that must always work, tested every time. |
| Test your die | A *pytest* checks the code does the right thing – also when you change it. |
| How old is …? | A *dictionary* looks things up: a name → an age. |

Here Emkay also runs the child's own Python: a hidden check calls their function sixty times, their own tests must pass – and must fail on a die that rolls 7.
