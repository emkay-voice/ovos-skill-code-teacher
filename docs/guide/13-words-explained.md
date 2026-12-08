# The words explained

Asked of the whole assistant – "what is a loop?", "how do you make a loop in Python?" – the teacher answers with a short explanation and, where there is one, the code on the screen. Then it offers the matching lesson in Emkay Blocks and shows its QR code. These are its answers.

## A loop

**What is …?** A loop does the same thing again and again – instead of writing it again. Count down from five, or say every name on a list: one line in a loop.

**How do you … in Python?** In Python you write for, a name, and range with the number of times – and the lines to repeat indented under it. Here it says hi three times.

```python
for i in range(3):
    self.speak("Hi")
```

**Try it:** the lesson *Countdown* in Emkay Blocks – [blocks.emkay.ai/?learn=repeat](https://blocks.emkay.ai/?learn=repeat)

## If and else

**What is …?** An if lets a program choose. If the answer is blue, say right – else say wrong. Only one of the two ways happens.

**How do you … in Python?** In Python: if, what must be true, and a colon – the lines under it indented. Then else, a colon, and what to do otherwise.

```python
a = 7
b = 3
if a > b:
    self.speak("yes")
else:
    self.speak("no")
```

**Try it:** the lesson *Guess my colour* in Emkay Blocks – [blocks.emkay.ai/?learn=ifelse](https://blocks.emkay.ai/?learn=ifelse)

## A variable

**What is …?** A variable is a place in the program that remembers something under a name – your name, or the points in a quiz – so it can be used later.

**How do you … in Python?** In Python you give it a name and an equals sign: x equals 2. Later x equals x plus 3 – now x is 5.

```python
x = 2
x = x + 3
self.speak(str(x))
```

**Try it:** the lesson *Ask and remember* in Emkay Blocks – [blocks.emkay.ai/?learn=remember](https://blocks.emkay.ai/?learn=remember)

## A list

**What is …?** A list holds many things in one place – like everyone who lives in the house. A loop can go through it and do something with each of them.

**How do you … in Python?** In Python a list is written in square brackets, with commas between the things. And for name in names goes through it.

```python
names = ["Anna", "Bo", "Carl"]
for name in names:
    self.speak(name)
```

**Try it:** the lesson *Who lives here?* in Emkay Blocks – [blocks.emkay.ai/?learn=lists](https://blocks.emkay.ai/?learn=lists)

## A function

**What is …?** A function is steps with a name – your own block. Write it once, and use the name wherever you need those steps.

**How do you … in Python?** In Python: def, the name and a colon, and the steps indented under it. Then you use it by its name – here twice.

```python
def greet(self):
    self.speak("Hi")

greet(self)
greet(self)
```

**Try it:** the lesson *Your own block* in Emkay Blocks – [blocks.emkay.ai/?learn=myblock](https://blocks.emkay.ai/?learn=myblock)

## An event

**What is …?** An event is something that happens – someone says a sentence, or the clock reaches seven – and makes a program start.

**How do you … in Python?** In an OpenVoiceOS skill, an intent handler is an event: when the sentence in hello.intent is said, the function under it runs.

```python
@intent_handler("hello.intent")
def handle_hello(self, message):
    self.speak("Hi")
```

**Try it:** the lesson *Good morning every day* in Emkay Blocks – [blocks.emkay.ai/?learn=everyday](https://blocks.emkay.ai/?learn=everyday)

## Random

**What is …?** Random means the computer picks, like rolling a die – so the program doesn't do the same every time.

**How do you … in Python?** In Python you import random, and random.randint(1, 6) picks a number from 1 to 6 – a die.

```python
import random

self.speak(str(random.randint(1, 6)))
```

**Try it:** the lesson *Roll a die* in Emkay Blocks – [blocks.emkay.ai/?learn=dice](https://blocks.emkay.ai/?learn=dice)

## A bug

**What is …?** A bug is a mistake in a program. Everybody makes them. You find them by testing: try it, and see if it does what you wanted.

**Try it:** the lesson *Say something* in Emkay Blocks – [blocks.emkay.ai/?learn=say](https://blocks.emkay.ai/?learn=say)

## A program

**What is …?** A program is steps for a computer, in the order they should be done. My skills are programs – and you can make one too.

**Try it:** the lesson *Say something* in Emkay Blocks – [blocks.emkay.ai/?learn=say](https://blocks.emkay.ai/?learn=say)

## An algorithm

**What is …?** An algorithm is a recipe: the steps that solve a problem, in the right order. A program is an algorithm written so a computer can do it.

**Try it:** the lesson *Say something* in Emkay Blocks – [blocks.emkay.ai/?learn=say](https://blocks.emkay.ai/?learn=say)

## Python

**What is …?** Python is a programming language – the one my skills are written in. It reads almost like English: for name in names, say the name.

**Try it:** the lesson *Say something* in Emkay Blocks – [blocks.emkay.ai/?learn=say](https://blocks.emkay.ai/?learn=say)

## On the screen

The code while the answer is said, and the lesson's QR code after "yes" to *shall we try it?*:

![A loop on the screen](images/concept-loop.svg)

![The QR code to the lesson](images/qr-repeat.svg)
