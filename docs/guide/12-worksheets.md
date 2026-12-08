# Worksheets

One sheet per level, made from the teacher's own questions. Levels 1 and 2: yes or no – and why? Level 3: read the program and write what Emkay says. The answers and the teacher's explanations are at the end of the chapter.

## Level 1: The ideas (about 6–9)

*Name: ______________________*

1. When a step is wrong, does the computer guess what you meant?  
   ☐ Yes ☐ No  Why? ________________________________________
2. Does it matter which order the steps come in?  
   ☐ Yes ☐ No  Why? ________________________________________
3. Is a program a list of steps for the computer?  
   ☐ Yes ☐ No  Why? ________________________________________
4. Does a loop do the same thing again and again?  
   ☐ Yes ☐ No  Why? ________________________________________
5. To say hi five times, do you have to write say hi five times?  
   ☐ Yes ☐ No  Why? ________________________________________
6. Does the program do both what's under if and what's under else?  
   ☐ Yes ☐ No  Why? ________________________________________
7. Can an if choose between two ways?  
   ☐ Yes ☐ No  Why? ________________________________________

## Level 2: Remembering and reusing (about 8–12)

*Name: ______________________*

1. Does a variable have a name?  
   ☐ Yes ☐ No  Why? ________________________________________
2. Does a variable remember something for later?  
   ☐ Yes ☐ No  Why? ________________________________________
3. Can a sentence someone says start a program?  
   ☐ Yes ☐ No  Why? ________________________________________
4. Does a skill wait until its sentence is said?  
   ☐ Yes ☐ No  Why? ________________________________________
5. Is a bug a mistake in a program?  
   ☐ Yes ☐ No  Why? ________________________________________
6. Do real programmers make bugs too?  
   ☐ Yes ☐ No  Why? ________________________________________
7. Is a function a block you make yourself?  
   ☐ Yes ☐ No  Why? ________________________________________
8. Can you use a function in many places?  
   ☐ Yes ☐ No  Why? ________________________________________
9. Can a loop go through every thing in a list?  
   ☐ Yes ☐ No  Why? ________________________________________
10. Can a list hold many things?  
   ☐ Yes ☐ No  Why? ________________________________________

## Level 3: Reading Python (about 10–16)

*Name: ______________________*

**1.** What number does Emkay say?

```python
x = 1
x = x + 5
self.speak(str(x))
```

Emkay says: ________________________________

**2.** How many times does Emkay say Hi?

```python
for i in range(4):
    self.speak("Hi")
```

Emkay says: ________________________________

**3.** How many names does Emkay say?

```python
names = ["Anna", "Bo"]
for name in names:
    self.speak(name)
```

Emkay says: ________________________________

**4.** Does Emkay say yes or no?

```python
a = 9
b = 4
if a > b:
    self.speak("yes")
else:
    self.speak("no")
```

Emkay says: ________________________________

**5.** How many times does Emkay say Hooray?

```python
for i in range(2):
    for j in range(3):
        self.speak("Hooray")
```

Emkay says: ________________________________

**6.** What number does Emkay say at the end?

```python
total = 0
for i in range(1, 5):
    total = total + i
self.speak(str(total))
```

Emkay says: ________________________________

## The answers

### Level 1

1. **No** – No. A computer doesn't guess – it does exactly what the step says, even when it's a mistake. That's why we test our programs.
2. **Yes** – Yes. Put on your shoes, then your socks – it goes wrong. A computer does the steps in exactly the order you wrote them.
3. **Yes** – Yes. A program is steps: do this, then that. The computer goes through them one by one.
4. **Yes** – Yes. That's what a loop is: the same steps again – maybe with a new number each time.
5. **No** – No. You write say hi once and put it in a repeat five times. The loop does the rest.
6. **No** – No – only one of them. If it's true, the if part; otherwise the else part. Never both.
7. **Yes** – Yes. If something is true, do this – else do that. The program chooses.

### Level 2

1. **Yes** – Yes. You give it a name, like name or points – and you use that name to get what's in it.
2. **Yes** – Yes. Emkay asks your name and keeps it in a variable – and can say it later, when you ask.
3. **Yes** – Yes. When someone says give me a high five, the skill that listens for it starts. The sentence is the event.
4. **Yes** – Yes. It does nothing until its event happens – then it runs its steps.
5. **Yes** – Yes. Long ago a real moth got stuck in a computer – since then, mistakes in programs are called bugs.
6. **Yes** – Yes – all the time. The trick isn't to never make them, but to find them and fix them.
7. **Yes** – Yes. You put some steps together and give them a name – then you have your own block.
8. **Yes** – Yes. Write the greeting once in a function called greet – and use greet in good morning and in good evening.
9. **Yes** – Yes. For each name in the list, say the name – and Emkay says them all, one at a time.
10. **Yes** – Yes. One list can hold everyone who lives in the house: Anna, Bo, Carl and Dora.

### Level 3

1. **6** – x starts as 1. Then 5 is added to it – and that's what Emkay says.
2. **4** – range(4) counts 4 times – so the line inside the loop is done 4 times.
3. **2** – The list has 2 names, and the loop says each of them once.
4. **Yes** – Is 9 bigger than 4? If it is, Emkay says the line under if – if not, the line under else.
5. **6** – The inner loop says Hooray 3 times – and the outer loop does that 2 times. 2 times 3.
6. **10** – The loop goes from 1 up to 4, and each number is added to total – 1 plus 2 plus … up to 4.
